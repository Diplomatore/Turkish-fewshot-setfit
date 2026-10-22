#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
k5_ttc_secim_dogrula.py — K5 TTC seçim dosyalarının BAĞIMSIZ kod yoluyla yeniden üretimi ve kapsam denetimi. CPU, 2 iş parçacığı;
GPU'ya DOKUNMAZ; runs/ okunmaz/yazılmaz; TTC test dosyası AÇILMAZ (yalnız data/splits/ttc3600_seed42.json'daki id listesi).

Yol A (üretim): varyantlar/K5_<ADAY>_ttc/sec_ttc.py → H02 sec.py / H06a sec_emrecan.py fonksiyonları (havuzlar, kmeans_sec, cmd_sec).
Yol B (bu betik; A'nın hiçbir fonksiyonunu ÇAĞIRMAZ):
  (B1) havuz: setfit.data.create_samples(df_train, 10·k, seed) doğrudan (paket fonksiyonu), train.jsonl düz json ile okunur
  (B2) seçim: önbellek gömmeleri + sklearn KMeans(n_clusters=k, n_init=10, random_state=seed) + merkeze en yakın üye, iki biçimde:
       B2_birebir = belgelenen kural ((x−m)²).sum(1) + argmin (eşitlikte ilk) yeniden yazılarak; B2_esitlik_modulo_birebir = uzaklık
       bağımsız (einsum) + toleranslı eşitlik: dosyadaki her seçim, kendi kümesinin merkeze eşit-en-yakın üyelerinden biri mi
       (2 üyeli kümelerde iki üye matematiksel olarak eşit uzaklıktadır; B2_esitlik_kumesi / B2_esitlikte_ilk_olmayan sayılır)
       → dosyaların ids_sinif / ids alanlarıyla id ve sıra düzeyinde karşılaştırma (aday başına 25)
  (B3) önbellek doğruluğu: örneklem metinleri sentence-transformers KULLANILMADAN transformers AutoModel + dikkat maskeli ortalama
       havuzlama + L2 ile (max_length 256, kesme) yeniden gömülür → önbellek vektörüyle kosinüs; öteki adayın önbelleğine karşı da (karışma testi)
  (B4) dosya alanları: gömme pini, kmeans parametreleri, havuz boyutu, sınıf sırası, sınıf başına tam k, yinelenen yok, etiket doğru,
       seçim ⊂ havuz ⊂ train; dosya sha256 = _ozet.json
  (B5) kapsam: seçim ve önbellek id'leri ∩ val = ∩ val_fewshot = ∩ test = ∅ (test id'leri yalnız split dosyasından)
Çıktı: sonuclar/k5_ttc_secim_dogrulama.json
Kullanım (WS kökü): env/.venv/Scripts/python.exe scripts/k5_ttc_secim_dogrula.py [--ornek 30]
"""
import argparse
import hashlib
import json
import os
import random
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "2"
WS = Path(__file__).resolve().parents[1]
os.environ.setdefault("HF_HOME", str(WS / "data" / "hf_cache"))
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["TOKENIZERS_PARALLELISM"] = "false"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import numpy as np  # noqa: E402
import torch  # noqa: E402
torch.cuda.is_available = lambda: False
torch.cuda.device_count = lambda: 0
torch.set_num_threads(2)

KLAR, SEEDLER = [2, 4, 8, 16, 32], [0, 1, 2, 3, 4]
ADAY = {
    "H04": {"klasor": "K5_H04_ttc", "govde": "sentence-transformers/paraphrase-multilingual-mpnet-base-v2",
            "sha": "4328cf26390c98c5e3c738b4460a05b95f4911f5", "cache": "ttc3600_mmpnet4328cf26_L256.npz"},
    "H06a": {"klasor": "K5_H06a_ttc", "govde": "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr",
             "sha": "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe", "cache": "ttc3600_emrecan7e10e2fb_L256.npz"},
}


def jl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def npz(p):
    z = np.load(p, allow_pickle=False)
    return dict(zip([str(x) for x in z["ids"]], z["emb"]))


BAG_TOL = 1e-12


def kmeans_B(X, k, seed):
    """→ (kesin, esit_kumeler) ya da None (boş küme).
    kesin       : merkeze en yakın üye, uzaklık = ((x − merkez)²).sum(1), np.argmin (eşitlikte ilk) — H02 sec.py BELGESİNDEKİ kural, bu betikte
                  yeniden yazıldı (A'nın fonksiyonu çağrılmaz); sıralı satır indeksleri.
    esit_kumeler: her küme için 'merkeze eşit en yakın' üye kümesi; uzaklık bağımsız biçimde (einsum) hesaplanır ve eşitlik
                  |d − d_min| ≤ 1e-12·max(1, d_min) toleransıyla tanınır. 2 üyeli bir kümede iki üye merkeze matematiksel olarak eşit
                  uzaklıktadır → seçim yalnız kayan nokta yuvarlamasıyla belirlenir; bu kümeler ayrıca sayılır ve A'nın seçiminin
                  eşit-uzak üyelerden biri olduğu sınanır."""
    from sklearn.cluster import KMeans
    km = KMeans(n_clusters=k, n_init=10, random_state=seed).fit(X)
    kesin, esit_kumeler = [], []
    for j in range(k):
        uye = np.flatnonzero(km.labels_ == j)
        if uye.size == 0:
            return None                                   # boş küme: dosyada bos_kume_doldurma > 0 olmalı
        fark = X[uye] - km.cluster_centers_[j]
        kesin.append(int(uye[int(np.argmin((fark ** 2).sum(1)))]))
        d = np.einsum("ij,ij->i", fark, fark)
        esit_kumeler.append({int(uye[i]) for i in np.flatnonzero(d - d.min() <= BAG_TOL * max(1.0, float(d.min())))})
    return sorted(kesin), esit_kumeler


def yeniden_gom(govde, sha, metinler):
    from huggingface_hub import snapshot_download
    from transformers import AutoModel, AutoTokenizer
    yol = snapshot_download(govde, revision=sha, local_files_only=True, allow_patterns=["*.json", "*.txt", "*.model", "*.safetensors"])
    tok = AutoTokenizer.from_pretrained(yol)
    m = AutoModel.from_pretrained(yol).eval()
    E = []
    with torch.no_grad():
        for i in range(0, len(metinler), 8):
            b = tok(metinler[i:i + 8], padding=True, truncation=True, max_length=256, return_tensors="pt")
            h = m(**b).last_hidden_state
            msk = b["attention_mask"].unsqueeze(-1).float()
            v = (h * msk).sum(1) / msk.sum(1).clamp(min=1e-9)
            E.append(torch.nn.functional.normalize(v, dim=1).numpy())
    return np.concatenate(E).astype(np.float64)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ornek", type=int, default=30, help="B3 için aday başına yeniden gömülecek metin sayısı")
    a = ap.parse_args()
    import pandas as pd
    from setfit.data import create_samples
    train = jl(WS / "data" / "ttc3600" / "train.jsonl")
    df = pd.DataFrame(train)
    metin = dict(zip(df["id"], df["text"]))
    etiket = dict(zip(df["id"], df["label"]))
    siniflar = [int(c) for c in df["label"].unique()]
    split = json.loads((WS / "data" / "splits" / "ttc3600_seed42.json").read_text(encoding="utf-8"))["ids"]
    val_ids = {r["id"] for r in jl(WS / "data" / "ttc3600" / "val.jsonl")}
    vfs_ids = {r["id"] for r in jl(WS / "data" / "ttc3600" / "val_fewshot.jsonl")}
    test_ids = set(split["test"])                         # TEST DOSYASI AÇILMAZ — yalnız split id listesi
    R = {"kapsam_split": {"train_split_eq_train_jsonl": set(split["train"]) == set(df["id"]),
                          "val_split_eq_val_jsonl": set(split["val"]) == val_ids, "n_train": len(df), "n_val": len(val_ids),
                          "n_test_id": len(test_ids), "sinif_sirasi": siniflar,
                          "sinif_basina_train": {str(c): int((df.label == c).sum()) for c in siniflar}}}
    ok = all(v for kk, v in R["kapsam_split"].items() if kk.endswith("_jsonl"))
    havuz = {(k, s): create_samples(df, 10 * k, s) for s in SEEDLER for k in KLAR}
    secim = {}
    for ad, A in ADAY.items():
        d = WS / "varyantlar" / A["klasor"]
        oz = json.loads((d / "kshot" / "_ozet.json").read_text(encoding="utf-8"))
        ozsha = {(r["k"], r["seed"]): r["sha256"] for r in oz}
        E = npz(d / "cache" / A["cache"])
        meta = json.loads((d / "cache" / A["cache"]).with_suffix(".meta.json").read_text(encoding="utf-8"))
        r = {"n_dosya": 0, "B2_birebir": 0, "B2_uyusmayan": [], "B2_esitlik_modulo_birebir": 0, "B2_esitlik_kumesi": 0,
             "B2_esitlikte_ilk_olmayan": 0, "B4_alan_hatasi": [], "sha_ozet_uyusmayan": [], "bos_kume": 0,
             "ayni_create_samples_k": 0, "cache_n": len(E), "cache_meta": {kk: meta.get(kk) for kk in ("govde", "sha", "max_seq_length",
                                                                                                     "pooling", "l2_normalize", "cihaz", "thread")}}
        tum_sec = set()
        for s in SEEDLER:
            for k in KLAR:
                f = d / "kshot" / f"ttc3600_k{k}_s{s}.json"
                r["n_dosya"] += 1
                ham = f.read_bytes()
                if hashlib.sha256(ham).hexdigest() != ozsha.get((k, s)):
                    r["sha_ozet_uyusmayan"].append(f.name)
                K = json.loads(ham.decode("utf-8"))
                hv = havuz[(k, s)]
                ids_B, ids_sinif_B, modulo_ok = [], {}, True
                for c in siniflar:
                    pid = list(hv[hv.label == c]["id"])
                    X = np.stack([E[i] for i in pid]).astype(np.float64)
                    sb = kmeans_B(X, k, s)
                    if sb is None:
                        ids_sinif_B[str(c)], modulo_ok = None, False
                        continue
                    kesin, esit = sb
                    ids_sinif_B[str(c)] = [pid[i] for i in kesin]
                    ids_B += ids_sinif_B[str(c)]
                    # eşitlik-modülo: dosyadaki her id tam bir kümenin eşit-uzak kümesinde, her küme tam bir kez temsil ediliyor
                    dosya_idx = [pid.index(i) for i in K["ids_sinif"][str(c)]]
                    kapsanan = [sum(1 for e in esit if i in e) for i in dosya_idx]
                    temsil = [sum(1 for i in dosya_idx if i in e) for e in esit]
                    modulo_ok &= all(x == 1 for x in kapsanan) and all(x == 1 for x in temsil)
                    for e in esit:
                        if len(e) > 1:
                            r["B2_esitlik_kumesi"] += 1
                            secilen = [i for i in dosya_idx if i in e]
                            r["B2_esitlikte_ilk_olmayan"] += int(bool(secilen) and secilen[0] != min(e))
                if ids_sinif_B == K["ids_sinif"] and ids_B == K["ids"]:
                    r["B2_birebir"] += 1
                else:
                    r["B2_uyusmayan"].append(f.name)
                r["B2_esitlik_modulo_birebir"] += int(modulo_ok)
                g = K["gomme"]
                hv_ids = set(hv["id"])
                alan = [
                    ("set", K["set"] == "ttc3600"), ("k", K["k"] == k), ("seed", K["seed"] == s),
                    ("gomme", (g["govde"], g["sha"], g["max_seq_length"], g["pooling"], g["l2_normalize"]) == (A["govde"], A["sha"], 256, "mean", True)),
                    ("kmeans", K["kmeans"] == {"n_clusters": k, "n_init": 10, "random_state": s}),
                    ("havuz", K["havuz_boyutu_sinif"] == 10 * k), ("sinif_sirasi", K["sinif_sirasi"] == siniflar),
                    ("tam_k_yinelemesiz", len(K["ids"]) == len(set(K["ids"])) == 6 * k and all(len(K["ids_sinif"][str(c)]) == k for c in siniflar)),
                    ("etiket", all(etiket[i] == c for c in siniflar for i in K["ids_sinif"][str(c)])),
                    ("secim_havuzda", set(K["ids"]) <= hv_ids), ("havuz_trainde", hv_ids <= set(df["id"])),
                ]
                r["B4_alan_hatasi"] += [f"{f.name}:{n}" for n, v in alan if not v]
                r["bos_kume"] += int(K.get("bos_kume_doldurma", 0))
                eb = list(create_samples(df, k, s)["id"])
                r["ayni_create_samples_k"] += int(K["ids"] == eb)
                secim[(ad, k, s)] = K["ids"]
                tum_sec |= set(K["ids"])
        r["kapsam"] = {"secim_val": len(tum_sec & val_ids), "secim_valfs": len(tum_sec & vfs_ids), "secim_test": len(tum_sec & test_ids),
                       "cache_val": len(set(E) & val_ids), "cache_test": len(set(E) & test_ids), "cache_disi_train": len(set(E) - set(df["id"]))}
        R[ad] = r
        ok &= (r["n_dosya"] == 25 and r["B2_birebir"] == 25 and r["B2_esitlik_modulo_birebir"] == 25 and not r["B4_alan_hatasi"] and not r["sha_ozet_uyusmayan"]
               and all(v == 0 for v in r["kapsam"].values()))
    # B3: bağımsız yeniden gömme + karışma testi
    rng = random.Random(20261002)
    for ad, A in ADAY.items():
        d = WS / "varyantlar" / A["klasor"]
        E = npz(d / "cache" / A["cache"])
        oteki = [x for x in ADAY if x != ad][0]
        Eo = npz(WS / "varyantlar" / ADAY[oteki]["klasor"] / "cache" / ADAY[oteki]["cache"])
        ornek = list(dict.fromkeys(secim[(ad, 2, 0)] + rng.sample(sorted(E), a.ornek)))[: a.ornek + 12]
        V = yeniden_gom(A["govde"], A["sha"], [metin[i] for i in ornek])
        C = np.stack([E[i] for i in ornek]).astype(np.float64)
        cos = (V * C).sum(1) / np.linalg.norm(C, axis=1)
        Co = np.stack([Eo[i] for i in ornek]).astype(np.float64)
        R[ad]["B3"] = {"n": len(ornek), "kos_min": float(cos.min()), "kos_ort": float(cos.mean()),
                       "oteki_onbellekle_kos_max": float(((V * Co).sum(1) / np.linalg.norm(Co, axis=1)).max()) if V.shape[1] == Co.shape[1] else "boyut farklı"}
        ok &= cos.min() >= 0.99999
    # bilgi: iki adayın TTC seçim örtüşmesi
    top = sum(len(secim[("H04", k, s)]) for k in KLAR for s in SEEDLER)
    ort = sum(len(set(secim[("H04", k, s)]) & set(secim[("H06a", k, s)])) for k in KLAR for s in SEEDLER)
    R["H04_H06a_ortak_id"] = {"ortak": ort, "toplam": top, "oran": round(ort / top, 4),
                              "birebir_ayni_dosya": sum(secim[("H04", k, s)] == secim[("H06a", k, s)] for k in KLAR for s in SEEDLER)}
    R["cuda_baslatilmadi"] = not torch.cuda.is_initialized()
    ok &= R["cuda_baslatilmadi"]
    R["SONUC"] = "GEÇTİ" if ok else "BAŞARISIZ"
    out = WS / "sonuclar" / "k5_ttc_secim_dogrulama.json"
    out.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(R, ensure_ascii=False, indent=1))
    print(f"yazıldı: {out}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
