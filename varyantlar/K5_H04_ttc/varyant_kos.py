#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
K5 TTC val doğrulaması — aday (a) H04 (`H04_setfit_emrecan_h02sec`): H02 k-means seçimi (mmpnet@4328cf26 uzayında) + gövde emrecan@7e10e2fb.
konu.md ÖN-KAYIT madde 3: TTC `val` (= val_fewshot, 340) üzerinde k∈{2,4,8,16,32} × 5 seed, BİR KEZ; karşılaştırma baseline_setfit_mmpnet_ttc_k*.

`varyantlar/H04_emrecan_h02sec/varyant_kos.py`'nin TÜREVİDİR (H04 dosyası değiştirilmez/içe aktarılmaz). Konfigürasyon H04 ile BİREBİR:
gövde pini, köprü argümanları (num_iterations 20, gövde lr 2e-5, batch 16, max_len 256, LR başlık, donuk sözcük gömmesi, grad ckpt — hepsi
`scripts/rakip_kos.py` varsayılanı, kuyruk satırında aynı bayraklar), seçici yaması (`create_samples_yamala` satır satır aynı), seed kullanımı.
H04'ten farklar YALNIZ şunlar (konfigürasyon değil, set ve mekanik denetim):
  (1) set: yalnız `ttc3600` kabul edilir (H04 yalnız offe/tsat kabul ediyordu; K4 ön-kayıt madde 2).
  (2) seçim dosyaları: bu klasörün `kshot/ttc3600_k<k>_s<seed>.json` (sec_ttc.py: H02 sec.py'nin AYNI fonksiyonları, TTC train).
  (3) eğitimden önceki sha denetimi: TTC'de H02 koşumu yok → dosya sha256 = `kshot/_ozet.json` kaydı ve dosyanın gömme alanı mmpnet@4328cf26.
  (4) referans koşum: kök baseline `baseline_setfit_mmpnet_ttc_k<k>` (aynı seed) — EĞİTİMDEN ÖNCE bulunur (yoksa koşum başlamaz).
      K5'te koşulduğunda aday dondurulmuştur; bu okuma ön-kayıt madde 3'ün karşılaştırmasıdır.
  (5) kontrol kipi `--secim ilk_k`: H04'te gövde emrecan + ilk k → H01 koşumu; TTC'de H01 koşumu olmadığından kontrol kipi gövde mmpnet +
      ilk k (= create_samples(df,k,seed)) ile koşar ve kök baseline'ın aynı hücresini bit-bit üretmelidir (metrik_ayni_EB = 1).
  (6) test kilidi koruması: köprünün okuyucusu sarılır; `test.jsonl` okunmaya kalkılırsa koşum düşer (köprü TTC'de testi zaten okumaz).

Ek metrics alanları: kart, k5, secim, secim_dosyasi, secim_sha256, secim_sha_ozet_ayni, secim_gomme, secim_gomme_mmpnet, havuz_boyutu_sinif,
kshot_gecerli, kshot_ayni_ebeveyn, kshot_ebeveynden_farkli_id, kshot_ebeveyn_run, kshot_ort_uzunluk_kar, secim_bos_kume_doldurma,
n_train_tutarli, eb_run; kmeans: plasebo_metrik_ayni_EB (tanı); ilk_k: metrik_ayni_EB, kshot_ayni_EB; govde_* (H04 ile aynı alanlar).

Kullanım (kuyruk satırı; H04 satırından yalnız betik yolu ve --set farklı):
  env/.venv/Scripts/python.exe varyantlar/K5_H04_ttc/varyant_kos.py --secim kmeans --yontem setfit \
      --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set ttc3600 --k 2 --max-len 256 --seed 0 --out {RUN_DIR}/metrics.json
"""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
import ortak  # noqa: E402  (HF ortamı setfit içe aktarılmadan ÖNCE)
import varyant_kosum as vkos  # noqa: E402

KART = "H04"
GOVDE = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
GOVDE_SHA = "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"   # H04 ile aynı pin
HAVUZ_CARPAN = 10                                         # H04/H02 ile aynı
SECIM_GOMME = ("sentence-transformers/paraphrase-multilingual-mpnet-base-v2", "4328cf26390c98c5e3c738b4460a05b95f4911f5")
KSHOT_DIZIN = HERE / "kshot"
K5_SET = "ttc3600"
KISA = "ttc"
EB_KALIP = "baseline_setfit_mmpnet_ttc_k{k}"


def parser():
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)  # kısaltma YOK: "--k" "--kshot-dizin"e yutulmasın
    p.add_argument("--secim", choices=["kmeans", "ilk_k"], default="kmeans")
    p.add_argument("--kshot-dizin", default=str(KSHOT_DIZIN))
    return p


def k5_set_denetle(set_adi):
    if set_adi != K5_SET:
        raise SystemExit(f"HATA: K5 TTC sarmalayıcısı yalnız '{K5_SET}' kabul eder (verilen '{set_adi}')")


def main():
    ozel, kalan = ortak.argv_ayir(parser(), sys.argv[1:])
    model = ortak.kopru_arg(kalan, "--model")
    if ozel.secim == "kmeans" and model != GOVDE:
        raise SystemExit(f"HATA: {KART} gövdesi {GOVDE} olmalı")
    if ozel.secim == "ilk_k" and model != ortak.M_MMPNET:
        raise SystemExit(f"HATA: kontrol kipi (ilk_k) kök baseline gövdesiyle ({ortak.M_MMPNET}) koşar")
    if ortak.kopru_arg(kalan, "--yontem") != "setfit":
        raise SystemExit(f"HATA: {KART} yalnız SetFit")
    set_adi = ortak.kopru_arg(kalan, "--set")
    k5_set_denetle(set_adi)
    k, seed = int(ortak.kopru_arg(kalan, "--k")), int(ortak.kopru_arg(kalan, "--seed"))
    out = Path(ortak.kopru_arg(kalan, "--out")).resolve()

    # ── seçim dosyası + referans koşum (EĞİTİMDEN ÖNCE) ──
    dizin = Path(ozel.kshot_dizin)
    if not dizin.is_absolute():
        dizin = ortak.WS / dizin
    dosya = dizin / f"{set_adi}_k{k}_s{seed}.json"
    if ozel.secim == "kmeans":
        ham = dosya.read_bytes()                         # salt-okunur; sha ve içerik AYNI baytlardan
        sha = hashlib.sha256(ham).hexdigest()
        secim_kaydi = json.loads(ham.decode("utf-8"))
        ozet = {(r["set"], int(r["k"]), int(r["seed"])): r["sha256"]
                for r in json.loads((dizin / "_ozet.json").read_text(encoding="utf-8"))}
        if ozet.get((KISA, k, seed)) != sha:
            raise SystemExit(f"HATA: seçim dosyası sha256 {sha[:12]}… ≠ _ozet.json kaydı {str(ozet.get((KISA, k, seed)))[:12]}… — başlatılmadı")
        g = secim_kaydi.get("gomme", {})
        if (g.get("govde"), g.get("sha")) != SECIM_GOMME or secim_kaydi.get("set") != set_adi or secim_kaydi.get("k") != k \
                or secim_kaydi.get("seed") != seed:
            raise SystemExit("HATA: seçim dosyasının gömme kaynağı mmpnet@4328cf26 değil ya da (set,k,seed) uyuşmuyor — başlatılmadı")
    else:
        secim_kaydi, sha = None, ""
    eb = vkos.kosum_bul(EB_KALIP.format(k=k), seed)                     # kök baseline (aynı k, seed) — yoksa başlamaz

    durum = create_samples_yamala(set_adi, k, seed, secim_kaydi)        # H04 = H02 yolu (aynen)
    rk = ortak.rakip_kos_yukle()
    rk.MODEL_SHA[GOVDE] = GOVDE_SHA                                      # H04 yolu (aynen)
    test_kilidi_kur(rk)
    yak = model_yakalayici_kur()
    sys.argv = [str(ortak.WS / "scripts" / "rakip_kos.py")] + kalan
    rc = rk.main()
    if rc != 0:
        return rc
    ek = sonrasi(out, durum, set_adi, k, seed, ozel.secim, dosya, secim_kaydi, sha, eb, yak["model"])
    print(f"[K5 {KART}] " + json.dumps(ek, ensure_ascii=False), flush=True)
    return 0


def test_kilidi_kur(rk):
    """Köprünün jsonl okuyucusunu sarar: test.jsonl okunmaya kalkılırsa koşum düşer (değer değiştirmez)."""
    asil = rk.oku_jsonl

    def sarili(yol):
        if Path(yol).name == "test.jsonl":
            raise SystemExit("HATA: test bölmesi okunamaz (K5 TTC val doğrulaması; test kilidi)")
        return asil(yol)

    rk.oku_jsonl = sarili


def create_samples_yamala(set_adi, k, seed, secim_kaydi):
    """varyantlar/H04_emrecan_h02sec/varyant_kos.py::create_samples_yamala ile AYNI (satır satır; = H02 seçicisi)."""
    import pandas as pd
    import setfit.data as sd
    asil = getattr(sd, "_asil_create_samples", sd.create_samples)   # aynı süreçte ikinci yamada zincirlenmesin
    sd._asil_create_samples = asil
    durum = {}

    def secici(df, sample_size, seed_):
        if sample_size != k or seed_ != seed:
            raise SystemExit(f"HATA: beklenmeyen create_samples çağrısı ({sample_size}, {seed_})")
        havuz = asil(df, HAVUZ_CARPAN * k, seed)
        siniflar = list(df["label"].unique())
        if secim_kaydi is not None:
            if [int(c) for c in siniflar] != secim_kaydi["sinif_sirasi"] or secim_kaydi["k"] != k:
                raise SystemExit("HATA: seçim dosyası bu (set,k) ile uyuşmuyor")
            hedef = {str(int(c)): set(secim_kaydi["ids_sinif"][str(int(c))]) for c in siniflar}
        else:
            hedef = {str(int(c)): set(havuz[havuz.label == c]["id"].iloc[:k]) for c in siniflar}
        parcalar = []
        for c in siniflar:
            hv = havuz[havuz.label == c]
            parcalar.append(hv[hv["id"].isin(hedef[str(int(c))])])   # havuz (= ebeveyn örnekleyicisi) sırası korunur
        sec = pd.concat(parcalar)
        ids = list(sec["id"])
        tr_ids = set(df["id"])
        gecerli = (len(ids) == len(set(ids)) == k * len(siniflar)
                   and all((sec["label"] == c).sum() == k for c in siniflar)
                   and set(ids) <= set(havuz["id"]) and set(ids) <= tr_ids)
        if not gecerli:
            raise SystemExit(f"HATA: seçim mekanik denetimi geçmedi ({set_adi} k={k} s={seed})")
        durum.update(ids=ids, n_sinif=len(siniflar), gecerli=gecerli,
                     ort_uz=float(sec["text"].str.len().mean()))
        return sec

    sd.create_samples = secici
    return durum


def model_yakalayici_kur():
    """H04/H01 ile AYNI: from_pretrained'i SARAR (aynı nesneyi döndürür)."""
    import setfit
    asil = setfit.SetFitModel.from_pretrained
    yak = {}

    def sarili(*a, **k):
        m = asil(*a, **k)
        yak["model"] = m
        return m

    setfit.SetFitModel.from_pretrained = staticmethod(sarili)
    return yak


def govde_ozellikleri(model):
    """H04 ile AYNI alanlar (yüklenen modülden okunur, argüman yankısı değil)."""
    body = model.model_body
    tr = body[0]
    am = tr.auto_model
    pool = body[1].get_config_dict() if len(body) > 1 else {}
    return {"govde_max_seq_length": int(body.max_seq_length), "govde_mimari": type(am).__name__,
            "govde_tokenizer": type(tr.tokenizer).__name__, "govde_sozluk": int(am.get_input_embeddings().weight.shape[0]),
            "govde_havuzlama": pool.get("pooling_mode", "?"), "govde_modul_sayisi": len(body),
            "govde_gomme_donuk": int(not am.get_input_embeddings().weight.requires_grad),
            "govde_grad_ckpt": int(bool(getattr(am, "is_gradient_checkpointing", False)))}


def sonrasi(out, durum, set_adi, k, seed, secim, dosya, secim_kaydi, sha, eb, model):
    """Koşum sonrası (rc=0): köprünün kshot_ids.json'ı seçimle aynı mı; kök baseline karşılaştırması; metrics'e ek."""
    kosum_ids = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    if kosum_ids != durum["ids"]:
        raise SystemExit("HATA: köprünün yazdığı kshot_ids.json seçimle aynı değil")
    eb_ids, eb_m = vkos.kshot_ids(eb), vkos.metrics(eb)
    m = json.loads(out.read_text(encoding="utf-8"))
    g = (secim_kaydi or {}).get("gomme", {})
    ayni_metrik = int(eb_m.get("valfs_macro_f1") == m.get("valfs_macro_f1") and eb_m.get("val_macro_f1") == m.get("val_macro_f1"))
    ek = {"kart": KART, "k5": "ttc_val_dogrulama", "secim": secim,
          "secim_dosyasi": os.path.relpath(dosya.resolve(), ortak.WS).replace("\\", "/") if secim_kaydi else "",
          "secim_sha256": sha, "secim_sha_ozet_ayni": int(bool(secim_kaydi)),
          "secim_gomme": (f"mmpnet@{g.get('sha', '')[:8]}" if secim_kaydi else ""),
          "secim_gomme_mmpnet": int((g.get("govde"), g.get("sha")) == SECIM_GOMME),
          "havuz_boyutu_sinif": HAVUZ_CARPAN * k, "kshot_gecerli": int(durum["gecerli"]),
          "kshot_ayni_ebeveyn": int(kosum_ids == eb_ids), "kshot_ebeveynden_farkli_id": len(set(kosum_ids) - set(eb_ids)),
          "kshot_ebeveyn_run": eb.name, "kshot_ort_uzunluk_kar": round(durum["ort_uz"], 2),
          "secim_bos_kume_doldurma": int(secim_kaydi["bos_kume_doldurma"]) if secim_kaydi else 0,
          "n_train_tutarli": int(int(m.get("n_train", -1)) == k * durum["n_sinif"] == len(kosum_ids)),
          "eb_run": eb.name}
    if secim == "kmeans":
        ek["plasebo_metrik_ayni_EB"] = ayni_metrik
    else:
        ek.update({"metrik_ayni_EB": ayni_metrik, "kshot_ayni_EB": int(kosum_ids == eb_ids)})
    ek.update(govde_ozellikleri(model))
    ortak.metrics_guncelle(out, ek)
    return ek


if __name__ == "__main__":
    sys.exit(main())
