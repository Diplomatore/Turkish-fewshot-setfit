#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H07 — A0 mekanik denetimleri (kart hipotezler/H07.md §Öldürme M1–M3, D3 son madde). CPU; GPU'ya DOKUNMAZ; runs/ altına YAZMAZ.

  M1  etiket-körlük: train etiketleri (a) rastgele permüte, (b) tümü sabit (0) yapılmış geçici veri kökleriyle `sec_etiketsiz.py sec`
      AYRI SÜREÇTE yeniden koşulur → 75 h07 + 75 r seçim dosyası kshot/ ile BAYT düzeyinde aynı olmalı.
  M2  bağımsız ikinci kod yolu (scripts/teshis_h06a_secim.py yöntemi; sec_etiketsiz/H02 kmeans_sec ÇAĞRILMAZ):
      havuz = pandas sample (doğrudan), seçim = sklearn KMeans + merkeze en yakın üye (kendi kodu), R = sample(n=k·C),
      P1 sırası ve H07T tamamlaması kendi kodu → 75/75 birebir. Önbellek doğruluğu: her setten 24 havuz metni
      transformers AutoModel + elle mean pooling + L2 ile CPU'da yeniden gömülür → önbellekle kosinüs.
  M3  bütünlük: id ⊂ havuz ⊂ train, yinelenen yok, val/val_fewshot/test ile kesişim 0 (test'ten YALNIZ id okunur), sayı = k·C
      (h07t: k·C + e); dosya sha = _ozet.json.
  Ö   SetFit 1.2 tek-örnekli sınıf ön-denetimi: ContrastiveDataset (R=20) çift üretimi tek-örnekli sınıfla (hata yok mu, n_cift
      sınıf başına) + tek sınıflı küme (P0'ın SetFit'i neden çağırmadığı) + LR başlığı eksik sınıf sütunları + sarmalayıcının
      P0 genişletmesi + uçtan uca CPU Trainer (2 adım) tek-örnekli sınıfla.
Çıktı: kshot/_kontrol.json (sarmalayıcı M1–M3 geçmeden koşum başlatmaz) — yalnız train bilgisi + geçti/kaldı.
Kullanım (WS kökü): env/.venv/Scripts/python.exe varyantlar/H07_etiketsiz/kontrol_cpu.py <geçici_klasör> [--atla-m1]
"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "4")
HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(WS / "data" / "hf_cache"))
os.environ["HF_HUB_OFFLINE"] = "1"; os.environ["TRANSFORMERS_OFFLINE"] = "1"; os.environ["TOKENIZERS_PARALLELISM"] = "false"
sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)

import numpy as np  # noqa: E402
import torch  # noqa: E402
torch.cuda.is_available = lambda: False
torch.cuda.device_count = lambda: 0

SETLER = {"offenseval_tr": 2, "tsatweets": 3, "ttc3600": 6}
KLAR, SEEDLER = [2, 4, 8, 16, 32], [0, 1, 2, 3, 4]
KSHOT = HERE / "kshot"
EMRECAN, EM_SHA = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr", "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"
PY = sys.executable


def jl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


# ───────────────────────── M1 ─────────────────────────
def m1(gecici: Path):
    sonuc = {}
    for kip in ("permute", "sabit"):
        kok = gecici / f"veri_{kip}"
        cik = gecici / f"kshot_{kip}"
        degisen = {}
        for s in SETLER:
            rows = jl(WS / "data" / s / "train.jsonl")
            lab = [r["label"] for r in rows]
            if kip == "permute":
                yeni = list(np.random.default_rng(0).permutation(lab))
            else:
                yeni = [0] * len(lab)
            (kok / s).mkdir(parents=True, exist_ok=True)
            with open(kok / s / "train.jsonl", "w", encoding="utf-8") as f:
                for r, y in zip(rows, yeni):
                    r2 = dict(r, label=int(y), label_text=f"sahte_{int(y)}")
                    f.write(json.dumps(r2, ensure_ascii=False) + "\n")
            degisen[s] = int(sum(int(a) != int(b) for a, b in zip(lab, yeni)))
        t0 = time.time()
        r = subprocess.run([PY, str(HERE / "sec_etiketsiz.py"), "sec", "--veri-kok", str(kok), "--cikti", str(cik)],
                           cwd=str(WS), capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            raise SystemExit(f"M1 {kip}: sec başarısız\n{r.stdout}\n{r.stderr}")
        ayni, toplam, fark = 0, 0, []
        for p in sorted(KSHOT.glob("*_h07.json")) + sorted(KSHOT.glob("*_r.json")):
            toplam += 1
            if (cik / p.name).read_bytes() == p.read_bytes():
                ayni += 1
            else:
                fark.append(p.name)
        sonuc[kip] = {"degisen_etiket_sayisi": degisen, "dosya": toplam, "bayt_ayni": ayni, "farkli": fark[:10],
                      "h07_ayni": sum(1 for p in KSHOT.glob("*_h07.json") if (cik / p.name).read_bytes() == p.read_bytes()),
                      "sure_sn": round(time.time() - t0, 1)}
        print(f"[M1] {kip}: {ayni}/{toplam} bayt düzeyinde aynı (h07 {sonuc[kip]['h07_ayni']}/75); değişen etiket {degisen}", flush=True)
    gecti = all(v["bayt_ayni"] == v["dosya"] == 150 for v in sonuc.values())
    return gecti, sonuc


# ───────────────────────── M2 + M3 ─────────────────────────
def m2_m3():
    import pandas as pd
    from sklearn.cluster import KMeans
    ozet = {r["dosya"]: r for r in json.loads((KSHOT / "_ozet.json").read_text(encoding="utf-8"))}
    M2 = {"h07_ayni": 0, "r_ayni": 0, "p1_ayni": 0, "h07t_ayni": 0, "n": 0, "uyumsuz": [],
          "iki_uyeli_kume": 0, "iki_uyeli_havuz_sirasi_disi": 0, "iki_uyeli_norm_formulu_farkli": 0,
          "not": "ilk deneme (2026-10-22 16:5x) mesafeyi np.linalg.norm(...)**2 ile hesapladı → 72/75; 3 fark 2 üyeli kümelerde "
                 "(geometrik eşitlik, fark ≤ 5.6e-17). Kartın M2 yöntemi (teshis_h06a_secim.py) kmeans_sec ile aynı formülü kullanır."}
    M3 = {"n_dosya": 0, "alt_havuz": 0, "alt_train": 0, "yinelenen": 0, "kesisim_val": 0, "kesisim_valfs": 0, "kesisim_test": 0,
          "sayi_dogru": 0, "sha_ozet": 0, "hata": []}
    for s, C in SETLER.items():
        rows = jl(WS / "data" / s / "train.jsonl")
        df = pd.DataFrame({"id": [r["id"] for r in rows], "text": [r["text"] for r in rows]})
        lab = {r["id"]: int(r["label"]) for r in rows}
        tr_ids = set(df["id"])
        val_ids = {r["id"] for r in jl(WS / "data" / s / "val.jsonl")}
        vfs_ids = {r["id"] for r in jl(WS / "data" / s / "val_fewshot.jsonl")}
        test_ids = set()
        with open(WS / "data" / s / "test.jsonl", encoding="utf-8") as f:   # YALNIZ id (kesişim denetimi; metin/etiket kullanılmaz)
            for l in f:
                if l.strip():
                    test_ids.add(json.loads(l)["id"])
        z = np.load(HERE / "cache" / f"{s}_emrecan7e10e2fb_L256.npz", allow_pickle=False)
        E = dict(zip([str(x) for x in z["ids"]], z["emb"]))
        for seed in SEEDLER:
            for k in KLAR:
                B = k * C
                hv = list(df.sample(n=10 * B, random_state=seed)["id"])
                X = np.stack([E[i] for i in hv]).astype(np.float64)
                km = KMeans(n_clusters=B, n_init=10, random_state=seed).fit(X)
                uye = {}
                for j in range(B):
                    u = np.where(km.labels_ == j)[0]
                    # teshis_h06a_secim.py formülü (kart M2): kare farkların toplamı + argmin (eşitlikte ilk = havuz sırası)
                    d = ((X[u] - km.cluster_centers_[j]) ** 2).sum(1)
                    uye[j] = [int(u[t]) for t in sorted(range(len(u)), key=lambda t: (d[t], u[t]))]
                    assert uye[j][0] == int(u[np.argmin(d)])
                    if len(u) == 2:   # geometrik eşitlik: merkez = iki üyenin orta noktası → seçim yuvarlamayla belirlenir
                        M2["iki_uyeli_kume"] += 1
                        dn = np.linalg.norm(X[u] - km.cluster_centers_[j], axis=1) ** 2
                        M2["iki_uyeli_havuz_sirasi_disi"] += int(uye[j][0] != int(u[0]))
                        M2["iki_uyeli_norm_formulu_farkli"] += int(int(u[np.argmin(dn)]) != uye[j][0])
                sec = sorted(v[0] for v in uye.values())
                h07_ids = [hv[i] for i in sec]
                r_ids = list(df.sample(n=B, random_state=seed)["id"])
                ks = sorted(uye, key=lambda j: (-len(uye[j]), j))
                p1 = []
                for rr in range(1, max(len(v) for v in uye.values())):
                    p1 += [hv[uye[j][rr]] for j in ks if len(uye[j]) > rr]
                say = [0] * C
                for i in h07_ids:
                    say[lab[i]] += 1
                t_ids, e = list(h07_ids), 0
                if min(say) < 2:
                    for i in p1:
                        t_ids.append(i); e += 1; say[lab[i]] += 1
                        if min(say) >= 2:
                            break
                    t_ids = [i for i in hv if i in set(t_ids)]
                F = {kol: json.loads((KSHOT / f"{s}_k{k}_s{seed}_{kol}.json").read_text(encoding="utf-8")) for kol in ("h07", "r", "h07t")}
                M2["n"] += 1
                a1, a2, a3 = F["h07"]["ids"] == h07_ids, F["r"]["ids"] == r_ids, F["h07"]["p1_sira"] == p1
                a4 = F["h07t"]["ids"] == t_ids and F["h07t"]["ek_etiket"] == e
                M2["h07_ayni"] += a1; M2["r_ayni"] += a2; M2["p1_ayni"] += a3; M2["h07t_ayni"] += a4
                if not (a1 and a2 and a3 and a4):
                    M2["uyumsuz"].append([s, k, seed, int(a1), int(a2), int(a3), int(a4)])
                for kol, kay in F.items():
                    ids = kay["ids"]
                    p = KSHOT / f"{s}_k{k}_s{seed}_{kol}.json"
                    M3["n_dosya"] += 1
                    beklenen = B + (kay.get("ek_etiket", 0) if kol == "h07t" else 0)
                    kosullar = {"alt_havuz": set(ids) <= set(hv), "alt_train": set(ids) <= tr_ids,
                                "yinelenen": len(ids) != len(set(ids)), "kesisim_val": bool(set(ids) & val_ids),
                                "kesisim_valfs": bool(set(ids) & vfs_ids), "kesisim_test": bool(set(ids) & test_ids),
                                "sayi_dogru": len(ids) == beklenen,
                                "sha_ozet": hashlib.sha256(p.read_bytes()).hexdigest() == ozet[p.name]["sha256"]}
                    for kk, v in kosullar.items():
                        M3[kk] += int(v)
                    if not (kosullar["alt_havuz"] and kosullar["alt_train"] and not kosullar["yinelenen"] and not kosullar["kesisim_val"]
                            and not kosullar["kesisim_valfs"] and not kosullar["kesisim_test"] and kosullar["sayi_dogru"] and kosullar["sha_ozet"]):
                        M3["hata"].append(p.name)
        print(f"[M2/M3] {s} tamam", flush=True)
    m2_gecti = M2["h07_ayni"] == M2["r_ayni"] == M2["p1_ayni"] == M2["h07t_ayni"] == M2["n"] == 75
    m3_gecti = (M3["n_dosya"] == 225 and M3["alt_havuz"] == M3["alt_train"] == M3["sayi_dogru"] == M3["sha_ozet"] == 225
                and M3["yinelenen"] == M3["kesisim_val"] == M3["kesisim_valfs"] == M3["kesisim_test"] == 0)
    return m2_gecti, M2, m3_gecti, M3


def onbellek_dogrulugu():
    """24 havuz metni/set: transformers AutoModel + elle mean pooling + L2 (sentence-transformers'tan bağımsız) → kosinüs."""
    from huggingface_hub import snapshot_download
    from transformers import AutoModel, AutoTokenizer
    torch.set_num_threads(4)
    yol = snapshot_download(EMRECAN, revision=EM_SHA, local_files_only=True, allow_patterns=["*.json", "*.txt", "*.safetensors"])
    tok = AutoTokenizer.from_pretrained(yol); mdl = AutoModel.from_pretrained(yol).eval()
    out = {}
    for s in SETLER:
        z = np.load(HERE / "cache" / f"{s}_emrecan7e10e2fb_L256.npz", allow_pickle=False)
        E = dict(zip([str(x) for x in z["ids"]], z["emb"]))
        kaynak = json.loads((HERE / "cache" / f"{s}_emrecan7e10e2fb_L256.kaynak.json").read_text(encoding="utf-8"))
        eski = np.load(WS / kaynak["eski_onbellek"], allow_pickle=False)
        Eo = dict(zip([str(x) for x in eski["ids"]], eski["emb"]))
        ortak = [i for i in E if i in Eo]
        metin = {r["id"]: r["text"] for r in jl(WS / "data" / s / "train.jsonl")}
        rng = np.random.default_rng(7)
        yeni = sorted(set(E) - set(Eo))
        ornek = list(rng.choice(sorted(ortak), 12, replace=False)) + (list(rng.choice(yeni, min(12, len(yeni)), replace=False)) if yeni else [])
        ornek = [str(x) for x in ornek]
        with torch.no_grad():
            b = tok([metin[i] for i in ornek], padding=True, truncation=True, max_length=256, return_tensors="pt")
            h = mdl(**b).last_hidden_state
            m = b["attention_mask"].unsqueeze(-1).float()
            v = (h * m).sum(1) / m.sum(1)
            v = torch.nn.functional.normalize(v, dim=1).numpy()
        kos = [float(np.dot(v[j], E[i])) for j, i in enumerate(ornek)]
        out[s] = {"n": len(ornek), "eski_onbellekten": 12, "yeni_hesaplanan": len(ornek) - 12, "kos_min": min(kos),
                  "kos_ort": float(np.mean(kos)), "eski_kopya_bitbit": int(all(np.array_equal(E[i], Eo[i]) for i in ortak)),
                  "n_eski_kopya": len(ortak), "onbellek_n": len(E)}
        print(f"[önbellek] {s}: kosinüs min {min(kos):.6f}; eski kopyalar bit-bit {out[s]['eski_kopya_bitbit']} ({len(ortak)})", flush=True)
    return all(v["kos_min"] > 0.9999 and v["eski_kopya_bitbit"] for v in out.values()), out


# ───────────────────────── Ö: SetFit 1.2 tek-örnekli sınıf ─────────────────────────
def on_denetim():
    import setfit
    from setfit.sampler import ContrastiveDataset
    from sklearn.linear_model import LogisticRegression
    sonuc = {"setfit_surum": setfit.__version__}
    # (a) gerçek bir tetik üçlüsü: OffE k=2 s1 H07 [3 NOT, 1 OFF]
    kay = json.loads((KSHOT / "offenseval_tr_k2_s1_h07.json").read_text(encoding="utf-8"))
    rows = {r["id"]: r for r in jl(WS / "data" / "offenseval_tr" / "train.jsonl")}
    tx = [rows[i]["text"] for i in kay["ids"]]; y = [int(rows[i]["label"]) for i in kay["ids"]]
    ds = ContrastiveDataset(tx, y, multilabel=False, num_iterations=20)
    lab = dict(zip(tx, y)); poz = [0, 0]; neg = 0; oz_cift = 0
    for c in ds:
        if c["label"] == 1.0:
            poz[lab[c["sentence_1"]]] += 1; oz_cift += int(c["sentence_1"] == c["sentence_2"])
        else:
            neg += 1
    sonuc["a_tek_ornekli_sinif"] = {"uclu": "offe k2 s1 h07", "sinif_sayim": [y.count(0), y.count(1)], "n_cift": len(ds),
                                    "beklenen_2RN": 2 * 20 * len(tx), "poz_sinif": poz, "neg": neg, "oz_cift_poz": oz_cift,
                                    "benzersiz_poz": len(ds.pos_pairs), "benzersiz_neg": len(ds.neg_pairs), "hata": None}
    # (b) TSAT 3 sınıflı, bir sınıf eksik + bir sınıf tek örnekli (sentetik etiket dizisi, gerçek metinler)
    kay = json.loads((KSHOT / "tsatweets_k4_s3_h07.json").read_text(encoding="utf-8"))
    rows_t = {r["id"]: r for r in jl(WS / "data" / "tsatweets" / "train.jsonl")}
    tx_t = [rows_t[i]["text"] for i in kay["ids"]]; y_t = [int(rows_t[i]["label"]) for i in kay["ids"]]
    ds_t = ContrastiveDataset(tx_t, y_t, multilabel=False, num_iterations=20)
    sonuc["b_tsat_k4_s3"] = {"sinif_sayim": [y_t.count(c) for c in range(3)], "n_cift": len(ds_t), "beklenen_2RN": 2 * 20 * len(tx_t)}
    # (c) tek sınıf: negatif çift yok → SetFit çift üretimi düşer mi? (P0: SetFit çağrılmaz)
    try:
        ds1 = ContrastiveDataset(tx[:3], [0, 0, 0], multilabel=False, num_iterations=20)
        list(ds1)
        sonuc["c_tek_sinif"] = {"hata": None, "not": "hata vermedi"}
    except Exception as e:  # noqa: BLE001
        sonuc["c_tek_sinif"] = {"hata": f"{type(e).__name__}: {e}"}
    try:
        LogisticRegression().fit(np.random.default_rng(0).normal(size=(4, 8)), [0, 0, 0, 0])
        sonuc["c_tek_sinif"]["lr"] = "hata vermedi"
    except Exception as e:  # noqa: BLE001
        sonuc["c_tek_sinif"]["lr"] = f"{type(e).__name__}: {str(e)[:120]}"
    # (d) LR eksik sınıf sütunları + sarmalayıcı genişletmesi
    Xd = np.random.default_rng(1).normal(size=(6, 8)); yd = [0, 0, 2, 2, 2, 0]
    lr = LogisticRegression().fit(Xd, yd)
    pr = lr.predict_proba(Xd)
    sys.path.insert(0, str(HERE.parent / "_ortak"))
    tam = np.zeros((6, 3)); tam[:, [int(c) for c in lr.classes_]] = pr
    sonuc["d_lr_eksik_sinif"] = {"classes_": [int(c) for c in lr.classes_], "predict_proba_sekil": list(pr.shape),
                                 "argmax_kopru_hatali_olurdu": int(any(pr.argmax(1) != tam.argmax(1))),
                                 "genisletilmis_argmax_sinif_kumesi": sorted(set(int(x) for x in tam.argmax(1)))}
    # (e) uçtan uca CPU: SetFit Trainer 2 adım, tek-örnekli sınıf (OffE k2 s1 h07), emrecan
    from datasets import Dataset
    from huggingface_hub import snapshot_download
    from setfit import SetFitModel, Trainer, TrainingArguments
    yol = snapshot_download(EMRECAN, revision=EM_SHA, local_files_only=True, allow_patterns=["*.json", "*.txt", "*.safetensors"])
    t0 = time.time()
    try:
        model = SetFitModel.from_pretrained(yol, device="cpu")
        model.model_body.max_seq_length = 64
        args = TrainingArguments(output_dir=str(Path(os.environ.get("H07_GECICI", ".")) / "ckpt_ondenetim"), batch_size=4,
                                 num_epochs=1, num_iterations=20, max_steps=2, report_to="none", show_progress_bar=False,
                                 save_strategy="no", eval_strategy="no")
        tr = Trainer(model=model, args=args, train_dataset=Dataset.from_dict({"text": tx, "label": y}))
        tr.train()
        p = model.predict_proba(tx[:2], as_numpy=True)
        sonuc["e_uctan_uca_cpu"] = {"hata": None, "adim": int(tr.st_trainer.state.global_step), "classes_": [int(c) for c in model.model_head.classes_],
                                    "predict_proba_sekil": list(np.asarray(p).shape), "sure_sn": round(time.time() - t0, 1)}
    except Exception as e:  # noqa: BLE001
        sonuc["e_uctan_uca_cpu"] = {"hata": f"{type(e).__name__}: {e}"}
    gecti = (sonuc["a_tek_ornekli_sinif"]["n_cift"] == sonuc["a_tek_ornekli_sinif"]["beklenen_2RN"]
             and sonuc["e_uctan_uca_cpu"].get("hata") is None)
    return gecti, sonuc


def main():
    gecici = Path(sys.argv[1]).resolve()
    gecici.mkdir(parents=True, exist_ok=True)
    os.environ["H07_GECICI"] = str(gecici)
    K = {"zaman": time.strftime("%Y-%m-%dT%H:%M:%S"), "kart_sha256": hashlib.sha256((WS / "hipotezler" / "H07.md").read_bytes()).hexdigest()}
    onceki = json.loads((KSHOT / "_kontrol.json").read_text(encoding="utf-8")) if (KSHOT / "_kontrol.json").exists() else {}
    if "--atla-m1" in sys.argv and onceki.get("M1_gecti"):
        K["M1_gecti"], K["M1"] = onceki["M1_gecti"], onceki["M1"]
    else:
        K["M1_gecti"], K["M1"] = m1(gecici)
    K["M2_gecti"], K["M2"], K["M3_gecti"], K["M3"] = m2_m3()
    K["onbellek_gecti"], K["onbellek"] = onbellek_dogrulugu()
    K["M2_gecti"] = bool(K["M2_gecti"] and K["onbellek_gecti"])
    K["on_denetim_gecti"], K["on_denetim"] = on_denetim()
    (KSHOT / "_kontrol.json").write_text(json.dumps(K, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in K.items() if k.endswith("gecti")}, ensure_ascii=False))
    print(json.dumps(K["on_denetim"], ensure_ascii=False, indent=1, default=str))
    return 0 if all(K[k] for k in ("M1_gecti", "M2_gecti", "M3_gecti", "on_denetim_gecti")) else 2


if __name__ == "__main__":
    sys.exit(main())
