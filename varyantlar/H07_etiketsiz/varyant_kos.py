#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H07 — etiketsiz soğuk başlangıç koşum sarmalayıcısı (kart: hipotezler/H07.md D3–D5).

Ebeveyn H01 (`H01_setfit_emrecan_*`): gövde emrecan@7e10e2fb, k-shot = create_samples(df,k,seed). Değişen tek şey: eğitim örnekleri
sınıf etiketi okunmadan seçilir (`sec_etiketsiz.py`; seçim dosyaları kshot/, sha'lar kshot/_ozet.json). Gövde, SetFit eğitimi
(R=20, 1 epoch, batch 16, lr 2e-5), LR başlığı, max_len 256, fp32, donuk sözcük gömmesi + grad ckpt, değerlendirme: H01 ile aynı
(scripts/rakip_kos.py DEĞİŞTİRİLMEDEN modül olarak çağrılır).

Kollar (--kol):  h07 = global KMeans(k·C) seçimi · r = havuz öneki (rastgele) · h07t = h07 + P1 tamamlama (yalnız tetiklenen üçlüler).
P0 politikası (D3):
  - ≥ 2 sınıf gözlendi → SetFit normal eğitilir. LR başlığı yalnız gözlenen sınıfları bilir; SetFitModel.predict_proba sütunları
    model_head.classes_ sırasındadır → bu sarmalayıcı sütunları C sınıfa GENİŞLETİR (gözlenmeyen sınıf olasılığı 0 → hiç tahmin
    edilmez). Tüm sınıflar gözlendiyse sarmalayıcı çıktıya dokunmaz (aynı nesne döner → bit-bit). Makro-F1 tüm C üzerinden
    (köprünün metrikler(labels=range(C), zero_division=0)'ı; eksik sınıf F1 = 0). `metrik_sinif_listesi` alanı.
  - 1 sınıf gözlendi → SetFit ÇAĞRILMAZ: sabit tahminci (her örnek = gözlenen sınıf), aynı değerlendirme kodu (rk.metrikler),
    `egitilemedi=1`. Model yalnız `param_sayisi`/gövde alanları için yüklenir, eğitilmez.
Kontrol kipi (--secim tabakali): seçim yaması YOK (create_samples(df,k,seed) = H01/kök) → --ref-val koşumunun val/valfs makro-F1,
  doğruluk ve tahmin vektörünü bit-bit üretmeli (M4). --model mmpnet yalnız bu kipte (TTC kök kontrolü).
Test kipi (--test-kipi; sonuclar/test-kilidi.json acik=true şart): köprü val kipinde koşar (test.jsonl bu sırada OKUNAMAZ), sonra
  OffE/TSAT'ta val/valfs metrikleri + tahmin vektörü --val-referans koşumuyla `==` karşılaştırılır (auto = aynı kol/hücre/seed'in
  A2 val koşumu, kosum_bul tam eşleşme); fark → k5_test_RED.json + rc=98, test DEĞERLENDİRİLMEZ. Eşitse aynı model nesnesiyle
  test.jsonl tahmin edilir → metrics_test.json + preds_test.jsonl (köprünün --k5-test biçimiyle aynı alanlar). TTC'de val referansı
  yoktur (kart D5-A4: val aynı koşumdan) → val_bitbit = null.

Kullanım (kuyruk satırı):
  env/.venv/Scripts/python.exe varyantlar/H07_etiketsiz/varyant_kos.py --kol h07 --yontem setfit \
      --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set tsatweets --k 2 --max-len 256 --seed 0 --out {RUN_DIR}/metrics.json
  test kipi: ... --test-kipi --val-referans auto        (TTC: --test-kipi, --val-referans verilmez)
  kontrol  : ... --secim tabakali --ref-val runs/<H01 koşumu>   [--test-kipi --ref-test runs/<test koşumu>]
"""
import argparse
import hashlib
import json
import math
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
import ortak  # noqa: E402  (HF ortamı setfit içe aktarılmadan ÖNCE)
import t3_ortak as t3  # noqa: E402
import varyant_kosum as vkos  # noqa: E402

KART = "H07"
EMRECAN = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
EMRECAN_SHA = "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"      # H01/H04/H06a ile aynı pin
MMPNET = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
SECIM_GOMME = f"emrecan@{EMRECAN_SHA[:8]}"
SET_KISA = {"offenseval_tr": "offe", "tsatweets": "tsat", "ttc3600": "ttc"}
SINIF = {"offenseval_tr": 2, "tsatweets": 3, "ttc3600": 6}
KOL_AD = {"h07": "H07_setfit_emrecan_etksiz", "r": "H07R_setfit_emrecan_etkrast", "h07t": "H07T_setfit_emrecan_etksiz_tamam"}
KSHOT = HERE / "kshot"
WS = ortak.WS
ANAHTARLAR = ("val_macro_f1", "valfs_macro_f1", "val_accuracy", "valfs_accuracy")


def parser():
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)   # kısaltma YOK ("--k" yutulmasın)
    p.add_argument("--kol", choices=sorted(KOL_AD), default="h07")
    p.add_argument("--secim", choices=["etiketsiz", "tabakali"], default="etiketsiz")
    p.add_argument("--test-kipi", action="store_true")
    p.add_argument("--val-referans", default=None, help="auto | <val koşum klasörü veya metrics.json>")
    p.add_argument("--ref-val", default=None, help="(tabakali) bit-bit referans val koşumu")
    p.add_argument("--ref-test", default=None, help="(tabakali + test) bit-bit referans test koşumu (preds_test.jsonl)")
    p.add_argument("--kshot-dizin", default=str(KSHOT))
    return p


def run_dir_coz(x):
    p = Path(x)
    if not p.is_absolute():
        p = WS / p
    return p.parent if p.name == "metrics.json" else p


def jsonl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def tahmin_vektoru(run_dir, dosya="preds_val.jsonl"):
    return [(r["bolme"], r["id"], int(r["tahmin"])) for r in jsonl(run_dir / dosya)]


def ece15(rows):
    """15 kutulu ECE (en yüksek olasılık, doğruluk) — ikincil metrik (kart 'Diğer')."""
    if not rows:
        return None
    kut = [[0, 0.0, 0.0] for _ in range(15)]
    for r in rows:
        g = max(r["olasilik"]); dog = float(int(r["tahmin"]) == int(r["y"]))
        b = min(14, int(g * 15))
        kut[b][0] += 1; kut[b][1] += g; kut[b][2] += dog
    n = len(rows)
    return round(sum(abs(c[1] / c[0] - c[2] / c[0]) * c[0] / n for c in kut if c[0]), 6)


# ───────────────────────── yamalar ─────────────────────────
def secim_yamala(ids, k, seed):
    """setfit.data.create_samples → seçim dosyasının id'leri, dosya sırasıyla (= havuz sırası). Etiket burada okunur
    (etiketleme benzetimi: yalnız seçilen satırlar)."""
    import setfit.data as sd

    def secici(df, sample_size, seed_):
        if sample_size != k or seed_ != seed:
            raise SystemExit(f"HATA: beklenmeyen create_samples çağrısı ({sample_size}, {seed_})")
        pos = {i: n for n, i in enumerate(df["id"])}
        return df.iloc[[pos[i] for i in ids]]

    sd.create_samples = secici


def genislet_kur(C):
    """P0: predict_proba sütunlarını model_head.classes_ → 0..C-1'e genişletir (gözlenmeyen sınıf = 0). Tam sınıf kümesinde dokunmaz."""
    import numpy as np
    import setfit
    import torch
    asil = setfit.SetFitModel.predict_proba
    durum = {"genisletme": 0, "siniflar": None}

    def sarili(self, inputs, *a, **kw):
        out = asil(self, inputs, *a, **kw)
        cl = getattr(self.model_head, "classes_", None)
        if cl is None:
            return out
        cl = [int(c) for c in cl]
        durum["siniflar"] = cl
        if cl == list(range(C)):
            return out
        arr = out if isinstance(out, np.ndarray) else out.detach().cpu().numpy()
        tek = arr.ndim == 1
        arr2 = arr[None, :] if tek else arr
        tam = np.zeros((arr2.shape[0], C), dtype=arr2.dtype)
        tam[:, cl] = arr2
        durum["genisletme"] += 1
        tam = tam[0] if tek else tam
        return tam if isinstance(out, np.ndarray) else torch.from_numpy(tam)

    setfit.SetFitModel.predict_proba = sarili
    return durum


def test_okuma_engeli(rk):
    """Köprü koşarken test.jsonl okunursa düş (test yalnız sarmalayıcı tarafından, val doğrulamasından SONRA okunur)."""
    asil = rk.oku_jsonl

    def sarili(yol):
        if Path(yol).name == "test.jsonl":
            raise SystemExit("HATA: köprü test bölmesini okumaya çalıştı (H07 test kipi testi yalnız val doğrulamasından sonra okur)")
        return asil(yol)

    rk.oku_jsonl = sarili
    return asil


# ───────────────────────── sabit tahminci (P0, tek sınıf) ─────────────────────────
def sabit_kos(rk, kalan, set_adi, k_str, seed, out, tr_rows, sabit, C, yak):
    """rakip_kos.main()'in SetFit dalıyla aynı çıktı şeması; eğitim yok; tahmin = sabit sınıf."""
    import numpy as np
    import torch
    run_dir = out.parent
    run_dir.mkdir(parents=True, exist_ok=True)
    il = rk.Ilerleme(run_dir)
    il.yaz(adim=0, faz="baslangic")
    if not torch.cuda.is_available():
        print("[H07] HATA: CUDA yok — GPU konusu, CPU'ya sessiz düşüş yapılmaz.", flush=True)
        return 97, None
    cihaz = f"cuda:0 / {torch.cuda.get_device_name(0)}"
    GPU_TOPLAM = torch.cuda.get_device_properties(0).total_memory
    S = rk.SETLER[set_adi]
    max_len = int(ortak.kopru_arg(kalan, "--max-len", False) or 256)
    eval_limit = ortak.kopru_arg(kalan, "--eval-limit", False)
    eval_limit = int(eval_limit) if eval_limit else None
    kisaltilmis = int(any(x in kalan for x in ("--max-steps", "--eval-limit", "--train-limit")) or
                      (ortak.kopru_arg(kalan, "--num-iterations", False) not in (None, "20")) or
                      ("--epochs" in kalan))
    rk.seed_bagla(seed)
    dd = WS / "data" / set_adi
    train = rk.oku_jsonl(dd / "train.jsonl")
    etiket_adi = {int(r["label"]): r["label_text"] for r in train}
    rk.atomik_yaz(run_dir / "kshot_ids.json", {"set": set_adi, "k": k_str, "seed": seed, "n": len(tr_rows),
                                               "ids": [r["id"] for r in tr_rows]})

    def bolme_oku(ad):
        if ad is None:
            return None
        rows = rk.oku_jsonl(dd / f"{ad}.jsonl")
        return rows[:eval_limit] if eval_limit else rows

    deg = {"val": bolme_oku(S["val"]), "valfs": bolme_oku(S["valfs"])}
    torch.cuda.reset_peak_memory_stats()
    t0 = time.time()
    from huggingface_hub import snapshot_download
    from setfit import SetFitModel
    yol = snapshot_download(EMRECAN, revision=EMRECAN_SHA, local_files_only=True,
                            allow_patterns=["*.json", "*.txt", "*.model", "*.safetensors"])
    model = SetFitModel.from_pretrained(yol)          # yalnız param sayısı / gövde alanları; EĞİTİLMEZ
    model.model_body.max_seq_length = max_len
    am = model.model_body[0].auto_model
    am.get_input_embeddings().weight.requires_grad_(False)
    am.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    param = sum(p.numel() for p in model.model_body.parameters())
    egitim_tepe = torch.cuda.max_memory_reserved()
    print(f"[H07] SABİT TAHMİNCİ (P0, tek sınıf {sabit}={etiket_adi[sabit]}): SetFit çağrılmaz; set={set_adi} k={k_str} seed={seed} "
          f"n_train={len(tr_rows)}", flush=True)

    def tahmin(rows):
        p = np.full(len(rows), sabit, dtype=np.int64)
        pr = np.zeros((len(rows), C), dtype=np.float64); pr[:, sabit] = 1.0
        return p, pr

    il.yaz(faz="degerlendirme")
    M, alt, preds = {}, {}, []
    karis = {"etiketler": [etiket_adi[i] for i in range(C)]}
    for onek, rows in (("val", deg["val"]), ("valfs", deg["valfs"])):
        if not rows:
            continue
        p, pr = tahmin(rows)
        y = [int(r["label"]) for r in rows]
        m = rk.metrikler(y, p.tolist(), C)
        M[f"{onek}_accuracy"] = m["accuracy"]; M[f"{onek}_macro_f1"] = m["macro_f1"]
        for i, f in enumerate(m["sinif_f1"]):
            alt[f"{onek}_f1_{etiket_adi[i]}"] = f
        karis[onek] = m["karisiklik"]
        bolme_adi = S["val"] if onek == "val" else S["valfs"]
        for r, pi, pri in zip(rows, p.tolist(), pr.tolist()):
            preds.append({"bolme": bolme_adi, "id": r["id"], "y": int(r["label"]), "tahmin": int(pi),
                          "olasilik": [round(x, 6) for x in pri], "uzunluk_kar": len(r["text"])})
    with open(run_dir / "preds_val.jsonl", "w", encoding="utf-8") as f:
        for s in preds:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
    rk.atomik_yaz(run_dir / "karisiklik.json", karis)
    metrics = {**M, "egitim_sure_sn": 0.0, "toplam_sure_sn": round(time.time() - t0, 2), "n_train": len(tr_rows),
               "k": int(k_str), "set": set_adi, "yontem": "setfit", "model": EMRECAN, "model_sha": EMRECAN_SHA, "seed": seed,
               "max_len": max_len, "n_adim": 0, "param_sayisi": int(param), "egitilen_param": 0,
               "gpu_bellek_tepe_mb": round(torch.cuda.max_memory_allocated() / 2**20, 1),
               "gpu_bellek_rezerv_tepe_mb": round(torch.cuda.max_memory_reserved() / 2**20, 1),
               "gpu_toplam_mb": round(GPU_TOPLAM / 2**20, 1), "gpu_egitim_rezerv_tepe_mb": round(egitim_tepe / 2**20, 1),
               "gpu_tasma": int(torch.cuda.max_memory_reserved() > GPU_TOPLAM - 64 * 2**20), "cihaz": cihaz, "amp": 0,
               "optim": "adamw_torch", "grad_ckpt": 1, "dondur_gomme": 1, "kisaltilmis": kisaltilmis,
               "num_iterations": 20, "lr": 2e-5, "batch_size": 16, "grad_birikim": 1, "n_cift": 0, "alt_grup": alt}
    rk.atomik_yaz(out, metrics)
    il.yaz(faz="bitti", **{kk: v for kk, v in M.items() if kk in ("val_macro_f1", "val_accuracy")})
    print("[H07] METRICS " + json.dumps({kk: v for kk, v in metrics.items() if kk != "alt_grup"}, ensure_ascii=False), flush=True)
    return 0, tahmin


# ───────────────────────── test değerlendirmesi ─────────────────────────
def test_degerlendir(rk, oku_asil, set_adi, C, run_dir, tahmin, val_ref, kilit_sha):
    """rakip_kos --k5-test bloğunun aynısı (alanlar ve dosya biçimleri), yalnız val doğrulaması sarmalayıcıda yapılmıştır."""
    S = rk.SETLER[set_adi]
    dd = WS / "data" / set_adi
    train = oku_asil(dd / "train.jsonl")
    etiket_adi = {int(r["label"]): r["label_text"] for r in train}
    M = json.loads((run_dir / "metrics.json").read_text(encoding="utf-8"))
    test = oku_asil(dd / "test.jsonl")
    p, pr = tahmin(test)
    y = [int(r["label"]) for r in test]
    m = rk.metrikler(y, list(p), C)
    mt = {"test_accuracy": m["accuracy"], "test_macro_f1": m["macro_f1"],
          **{f"test_f1_{etiket_adi[i]}": f for i, f in enumerate(m["sinif_f1"])},
          "test_karisiklik": m["karisiklik"], "n_test": len(test),
          "val_bitbit": 1 if val_ref else None, "val_referans": str(val_ref / "metrics.json") if val_ref else None,
          "test_kilidi_sha256": kilit_sha, **{kk: M[kk] for kk in ANAHTARLAR if kk in M}}
    rk.atomik_yaz(run_dir / "metrics_test.json", mt)
    with open(run_dir / "preds_test.jsonl", "w", encoding="utf-8") as f:
        for r, pi, pri in zip(test, list(p), pr.tolist()):
            f.write(json.dumps({"bolme": "test", "id": r["id"], "y": int(r["label"]), "tahmin": int(pi),
                                "olasilik": [round(x, 6) for x in pri]}, ensure_ascii=False) + "\n")
    _ = S
    return len(test)


def n_cift_sinif(texts, labels, C):
    """SetFit 1.2 ContrastiveDataset (R=20) çift üretimini CPU'da yeniden kurar (eğitimden SONRA; global RNG'ye dokunmaz):
    sınıf başına pozitif çift sayısı + negatif çift sayısı (ikincil metrik `n_cift`)."""
    from setfit.sampler import ContrastiveDataset
    ds = ContrastiveDataset(texts, labels, multilabel=False, num_iterations=20)
    lab = dict(zip(texts, labels))
    poz = [0] * C
    neg = 0
    for c in ds:
        if c["label"] == 1.0:
            poz[lab[c["sentence_1"]]] += 1
        else:
            neg += 1
    return ",".join(map(str, poz)), neg


# ───────────────────────── ana akış ─────────────────────────
def main():
    t3.stdout_utf8()
    ozel, kalan = ortak.argv_ayir(parser(), sys.argv[1:])
    model_ad = ortak.kopru_arg(kalan, "--model")
    if ortak.kopru_arg(kalan, "--yontem") != "setfit":
        raise SystemExit("HATA: H07 yalnız SetFit")
    set_adi = ortak.kopru_arg(kalan, "--set")
    if set_adi not in SET_KISA:
        raise SystemExit(f"HATA: set {set_adi} H07 kapsamında değil")
    kisa, C = SET_KISA[set_adi], SINIF[set_adi]
    k_str = ortak.kopru_arg(kalan, "--k")
    k, seed = int(k_str), int(ortak.kopru_arg(kalan, "--seed"))
    out = Path(ortak.kopru_arg(kalan, "--out")).resolve()
    kisaltilmis = any(x in kalan for x in ("--max-steps", "--eval-limit", "--train-limit", "--num-iterations", "--epochs"))
    tabakali = ozel.secim == "tabakali"
    if not tabakali and model_ad != EMRECAN:
        raise SystemExit(f"HATA: H07 gövdesi {EMRECAN} olmalı")
    if tabakali and model_ad not in (EMRECAN, MMPNET):
        raise SystemExit("HATA: kontrol kipi yalnız emrecan (H01) veya mmpnet (kök) gövdesiyle")
    if set_adi == "ttc3600" and not ozel.test_kipi:
        raise SystemExit("HATA: TTC'de H07 yalnız test kipinde koşulur (kart D5-A4)")

    # ── test kilidi + val referansı (EĞİTİMDEN ÖNCE) ──
    kilit_sha, val_ref = None, None
    if ozel.test_kipi:
        if kisaltilmis:
            raise SystemExit("HATA: test kipi yalnız kısaltılmamış koşumlarda")
        kp = WS / "sonuclar" / "test-kilidi.json"
        if not kp.exists() or not json.loads(kp.read_text(encoding="utf-8")).get("acik"):
            raise SystemExit("HATA: test kilidi kapalı (sonuclar/test-kilidi.json yok ya da acik≠true)")
        kilit_sha = hashlib.sha256(kp.read_bytes()).hexdigest()
        if set_adi != "ttc3600" and not tabakali:
            if not ozel.val_referans:
                raise SystemExit("HATA: OffE/TSAT test kipinde --val-referans (auto | yol) zorunlu (kart M5)")
            if ozel.val_referans == "auto":
                val_ref = vkos.kosum_bul(f"{KOL_AD[ozel.kol]}_{kisa}_k{k}", seed)
            else:
                val_ref = run_dir_coz(ozel.val_referans)
            r = json.loads((val_ref / "metrics.json").read_text(encoding="utf-8"))
            if (r.get("set"), str(r.get("k")), int(r.get("seed"))) != (set_adi, str(k), seed):
                raise SystemExit("HATA: --val-referans (set, k, seed) bu koşumla uyuşmuyor")
        elif set_adi == "ttc3600" and ozel.val_referans:
            raise SystemExit("HATA: TTC'de val referansı yok (kart D5-A4: val aynı koşumdan)")
    elif ozel.val_referans:
        raise SystemExit("HATA: --val-referans yalnız --test-kipi ile")

    # ── seçim (EĞİTİMDEN ÖNCE) ──
    train = jsonl(WS / "data" / set_adi / "train.jsonl")
    lab = {r["id"]: int(r["label"]) for r in train}
    ek = {"kart": KART, "secim": ozel.secim, "kip_test": int(bool(ozel.test_kipi)), "metrik_sinif_listesi": ",".join(map(str, range(C))),
          "metrik_sinif_tam": 1}
    ids = None
    if not tabakali:
        sys.path.insert(0, str(HERE))
        import sec_etiketsiz as se
        kontrol = json.loads((KSHOT / "_kontrol.json").read_text(encoding="utf-8")) if (KSHOT / "_kontrol.json").exists() else {}
        if not (kontrol.get("M1_gecti") and kontrol.get("M2_gecti") and kontrol.get("M3_gecti")):
            raise SystemExit("HATA: A0 mekanik denetimleri (M1 etiket-körlük, M2 bağımsız yol, M3 bütünlük) geçmemiş — koşum BAŞLAMAZ")
        dizin = Path(ozel.kshot_dizin)
        dizin = dizin if dizin.is_absolute() else WS / dizin
        dosya = dizin / f"{set_adi}_k{k}_s{seed}_{ozel.kol}.json"
        sha, kayit = t3.secim_dosyasi_oku(dosya)
        oz = {r["dosya"]: r for r in json.loads((dizin / "_ozet.json").read_text(encoding="utf-8"))}
        if oz.get(dosya.name, {}).get("sha256") != sha:
            raise SystemExit(f"HATA: seçim dosyası sha256 {sha[:12]}… ≠ _ozet.json kaydı — başlatılmadı")
        if ozel.kol in ("h07", "h07t") and kayit.get("secim_gomme") != SECIM_GOMME:
            raise SystemExit("HATA: seçim dosyasının gömme alanı emrecan@7e10e2fb değil — başlatılmadı")
        if ozel.kol == "h07t" and kayit.get("t_ayni"):
            raise SystemExit("HATA: bu üçlüde H07T = H07 (t_ayni=1; kart D3-P1: koşum tekrarlanmaz)")
        ids = list(kayit["ids"])
        hv = se.havuz(se.train_etiketsiz(set_adi), set_adi, k, seed)
        beklenen_n = k * C + (int(kayit.get("ek_etiket", 0)) if ozel.kol == "h07t" else 0)
        gecerli = int(len(ids) == len(set(ids)) == beklenen_n and set(ids) <= set(hv) and set(ids) <= set(lab)
                      and (ozel.kol != "r" or ids == hv[: k * C]))
        if not gecerli:
            raise SystemExit("HATA: seçim mekanik denetimi geçmedi (sayı/tekillik/havuz/train)")
        sayim = [0] * C
        for i in ids:
            sayim[lab[i]] += 1
        gozlenen = [c for c in range(C) if sayim[c] > 0]
        ek.update({"kol": ozel.kol, "secim_dosyasi": f"varyantlar/H07_etiketsiz/kshot/{dosya.name}", "secim_sha256": sha,
                   "secim_sha_ozet_ayni": 1, "secim_gomme": SECIM_GOMME if ozel.kol != "r" else "yok (rastgele)",
                   "secim_gomme_emrecan": int(ozel.kol != "r"),
                   "secim_gomme_dogru": int(ozel.kol == "r" or kayit.get("secim_gomme") == SECIM_GOMME),
                   "kshot_gecerli_etiketsiz": gecerli,
                   "etiket_kor_test": int(bool(kontrol.get("M1_gecti"))), "sinif_sayim": ",".join(map(str, sayim)),
                   "n_sinif_gozlenen": len(gozlenen), "eksik_sinif_sayisi": C - len(gozlenen),
                   "egitilemedi": int(len(gozlenen) == 1), "sabit_sinif": gozlenen[0] if len(gozlenen) == 1 else -1,
                   "gercek_etiket_sayisi": len(ids), "ek_etiket": int(kayit.get("ek_etiket", 0)) if ozel.kol == "h07t" else 0,
                   "h07t_tetik": int(oz[dosya.name.replace(f"_{ozel.kol}.json", "_h07t.json")].get("tetik", 0)),
                   "havuz_boyutu": len(hv)})

    # ── köprü ──
    rk = ortak.rakip_kos_yukle()
    rk.MODEL_SHA[EMRECAN] = EMRECAN_SHA
    yak = t3.gozlemci_kur()
    gen = genislet_kur(C)
    oku_asil = test_okuma_engeli(rk)
    if ids is not None and ek["egitilemedi"]:
        rc, tahmin = sabit_kos(rk, kalan, set_adi, k_str, seed, out, [{"id": i} for i in ids], ek["sabit_sinif"], C, yak)
    else:
        if ids is not None:
            secim_yamala(ids, k, seed)
        sys.argv = [str(WS / "scripts" / "rakip_kos.py")] + kalan
        rc = rk.main()
        tahmin = None
        if rc == 0:
            import numpy as np
            model = yak["model"]

            def tahmin(rows):
                pr = np.asarray(model.predict_proba([r["text"] for r in rows], batch_size=32, as_numpy=True), dtype=np.float64)
                return pr.argmax(1), pr
    if rc != 0:
        return rc

    # ── koşum sonrası alanlar ──
    run_dir = out.parent
    m = json.loads(out.read_text(encoding="utf-8"))
    kosum_ids = json.loads((run_dir / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    if ids is not None and kosum_ids != ids:
        raise SystemExit("HATA: köprünün yazdığı kshot_ids.json seçimle aynı değil")
    ek["n_train_tutarli"] = int(int(m.get("n_train", -1)) == len(kosum_ids) == (len(ids) if ids is not None else k * C))
    ek["p0_sutun_genisletme"] = int(gen["genisletme"])
    preds = jsonl(run_dir / "preds_val.jsonl")
    vfs_ad = rk.SETLER[set_adi]["valfs"]
    vfs = [r for r in preds if r["bolme"] == vfs_ad]
    if set_adi == "ttc3600":   # val_fewshot = val → köprü tek kez tahmin eder; satırlar iki bölme adıyla yazılır
        vfs = vfs or [r for r in preds if r["bolme"] == rk.SETLER[set_adi]["val"]]
    ek["tahmin_dagilimi_valfs"] = ",".join(f"{sum(int(r['tahmin']) == c for r in vfs) / max(1, len(vfs)):.4f}" for c in range(C))
    ek["ece15_val"] = ece15([r for r in preds if r["bolme"] == rk.SETLER[set_adi]["val"]])
    ek["ece15_valfs"] = ece15(vfs)
    if ids is not None and not ek["egitilemedi"]:
        poz, neg = n_cift_sinif([t for t in yak["egitim_metin"]], [lab[i] for i in ids], C)
        ek.update({"n_cift_poz_sinif": poz, "n_cift_neg": neg})
    if tabakali:
        ref = run_dir_coz(ozel.ref_val) if ozel.ref_val else None
        if ref is not None:
            ek.update({"ref_run": ref.name, "metrik_ayni_ref": t3.metrik_ayni(m, ref),
                       "metrik4_ayni_ref": int(all(json.loads((ref / "metrics.json").read_text(encoding="utf-8")).get(a_) == m.get(a_)
                                                   for a_ in ANAHTARLAR)),
                       "tahmin_ayni_ref": int(tahmin_vektoru(run_dir) == tahmin_vektoru(ref)),
                       "kshot_ayni_ref": t3.kshot_karsilastir(kosum_ids, ref)[0]})
    elif set_adi != "ttc3600":
        h01 = vkos.kosum_bul(f"H01_setfit_emrecan_{kisa}_k{k}", seed)
        a_, f_ = t3.kshot_karsilastir(kosum_ids, h01)
        ek.update({"h01_run": h01.name, "kshot_ayni_H01": a_, "kshot_H01den_farkli_id": f_,
                   "plasebo_metrik_ayni_H01": t3.metrik_ayni(m, h01)})
    else:
        kok = vkos.kosum_bul(f"baseline_setfit_mmpnet_ttc_k{k}", seed)
        a_, f_ = t3.kshot_karsilastir(kosum_ids, kok)
        ek.update({"kok_run": kok.name, "kshot_ayni_kok": a_, "kshot_koktan_farkli_id": f_})
    ek.update(t3.govde_ozellikleri(yak["model"]))

    # ── test kipi: val bit-bit → test ──
    if ozel.test_kipi:
        if val_ref is not None:
            r = json.loads((val_ref / "metrics.json").read_text(encoding="utf-8"))
            fark = {kk: (m.get(kk), r.get(kk)) for kk in ANAHTARLAR if m.get(kk) != r.get(kk)}
            if tahmin_vektoru(run_dir) != tahmin_vektoru(val_ref):
                fark["tahmin_vektoru"] = "farklı"
            if fark:
                rk.atomik_yaz(run_dir / "k5_test_RED.json", {"neden": "val bit-bit eşleşmedi; test DEĞERLENDİRİLMEDİ",
                                                            "referans": str(val_ref), "fark": fark})
                ek.update({"val_bitbit": 0, "val_referans_run": val_ref.name})
                ortak.metrics_guncelle(out, ek)
                print(f"[H07] TEST RED: val bit-bit eşleşmedi {fark}", flush=True)
                return 98
            ek.update({"val_bitbit": 1, "val_referans_run": val_ref.name})
        n_test = test_degerlendir(rk, oku_asil, set_adi, C, run_dir, tahmin, val_ref, kilit_sha)
        ek["n_test_degerlendirilen"] = n_test
        if tabakali and ozel.ref_test:
            rt = run_dir_coz(ozel.ref_test)
            ek["tahmin_testte_ayni_ref"] = int(tahmin_vektoru(run_dir, "preds_test.jsonl") == tahmin_vektoru(rt, "preds_test.jsonl"))
            ek["ref_test_run"] = rt.name
    for kk, v in list(ek.items()):
        if isinstance(v, float) and not math.isfinite(v):
            ek[kk] = None
    ortak.metrics_guncelle(out, ek)
    print(f"[{KART}] " + json.dumps(ek, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
