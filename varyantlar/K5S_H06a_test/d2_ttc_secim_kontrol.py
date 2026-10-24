#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
(D2) TTC seçim dosyalarının koşumdan ÖNCE bağımsız yeniden seçimi — kart hipotezler/H06a-K5S.md, öldürme kuralı D2:
"TTC'de sha `K5_H06a_ttc/kshot/_ozet.json`'a eşit olmalı ve `scripts/teshis_h06a_secim.py` yöntemiyle bağımsız yeniden seçim
25/25 birebir tutmalı. Uyuşmazlık → koşumdan önce DUR."

Yöntem = teshis_h06a_secim.py (T2) AYNEN, yalnız set TTC ve klasör K5_H06a_ttc (o betik OffE/TSAT'a sabit olduğundan değiştirilmeden
çağrılamaz): havuz setfit.data.create_samples(df_train, 10·k, seed); seçim önbellek gömmeleri + sklearn KMeans(k, n_init=10,
random_state=seed) + merkeze en yakın üye ((x−m)²).sum(1) argmin; sınıf bazında id ve sıra karşılaştırması. Varyantın sec_ttc.py /
sec_emrecan.py / H02 sec.py fonksiyonlarını ÇAĞIRMAZ. Ek: dosya sha256 = _ozet.json; seçim ⊂ havuz ⊂ train; ∩ val = ∩ val_fewshot = ∅;
sınıf başına tam k; etiket doğru; gömme alanı emrecan@7e10e2fb.
CPU, 2 iş parçacığı; GPU'ya DOKUNMAZ; runs/ okumaz/yazmaz; test.jsonl AÇILMAZ.
Çıktı: varyantlar/K5S_H06a_test/d2_ttc_secim.json (varyant_kos_ttc.py eğitimden önce bunu ve _ozet.json sha'sını denetler).
Kullanım (WS kökü): env/.venv/Scripts/python.exe varyantlar/K5S_H06a_test/d2_ttc_secim_kontrol.py
"""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

os.environ["CUDA_VISIBLE_DEVICES"] = ""
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")
HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(WS / "data" / "hf_cache"))
os.environ["HF_HUB_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import numpy as np  # noqa: E402

V = WS / "varyantlar" / "K5_H06a_ttc"
SET = "ttc3600"
KLAR, SEEDLER = [2, 4, 8, 16, 32], [0, 1, 2, 3, 4]
GOMME = "emrecan@7e10e2fb"


def jl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def main():
    import pandas as pd
    from setfit.data import create_samples
    from sklearn.cluster import KMeans
    ozet_yol = V / "kshot" / "_ozet.json"
    ozet = {r["dosya"]: r for r in json.loads(ozet_yol.read_text(encoding="utf-8"))}
    tr = jl(WS / "data" / SET / "train.jsonl")
    val_ids = {r["id"] for r in jl(WS / "data" / SET / "val.jsonl")}
    vfs_ids = {r["id"] for r in jl(WS / "data" / SET / "val_fewshot.jsonl")}
    df = pd.DataFrame(tr)
    tr_ids, lab = set(df["id"]), dict(zip(df["id"], df["label"]))
    z = np.load(V / "cache" / f"{SET}_emrecan7e10e2fb_L256.npz", allow_pickle=False)
    E = dict(zip([str(x) for x in z["ids"]], z["emb"]))
    siniflar = list(df["label"].unique())
    T = []
    for seed in SEEDLER:
        for k in KLAR:
            hv = create_samples(df, 10 * k, seed)
            f = V / "kshot" / f"{SET}_k{k}_s{seed}.json"
            ham = f.read_bytes()
            kay = json.loads(ham.decode("utf-8"))
            yeni = {}
            for c in siniflar:
                pid = list(hv[hv.label == c]["id"])
                X = np.stack([E[i] for i in pid]).astype(np.float64)
                km = KMeans(n_clusters=k, n_init=10, random_state=seed).fit(X)
                s_ = []
                for j in range(k):
                    uye = np.where(km.labels_ == j)[0]
                    d = ((X[uye] - km.cluster_centers_[j]) ** 2).sum(1)
                    s_.append(int(uye[np.argmin(d)]))
                yeni[str(int(c))] = [pid[i] for i in sorted(s_)]
            ids = kay["ids"]
            T.append(dict(k=k, seed=seed,
                          birebir=int(all(yeni[c] == kay["ids_sinif"][c] for c in yeni) and set(sum(yeni.values(), [])) == set(ids)),
                          alt_havuz=int(set(ids) <= set(hv["id"])), alt_train=int(set(ids) <= tr_ids),
                          kesisim_val=len(set(ids) & val_ids), kesisim_valfs=len(set(ids) & vfs_ids),
                          yinelenen=len(ids) - len(set(ids)),
                          sinif_basi_k=int(all(len(kay["ids_sinif"][str(int(c))]) == k for c in siniflar)),
                          etiket_dogru=int(all(lab[i] == int(c) for c in kay["ids_sinif"] for i in kay["ids_sinif"][c])),
                          sha_ozet=int(hashlib.sha256(ham).hexdigest() == ozet[f.name]["sha256"]),
                          gomme=kay.get("secim_gomme"), set_k_seed=int((kay.get("set"), kay.get("k"), kay.get("seed")) == (SET, k, seed))))
    say = {kk: int(sum(r[kk] for r in T)) for kk in ("birebir", "alt_havuz", "alt_train", "kesisim_val", "kesisim_valfs",
                                                   "yinelenen", "sinif_basi_k", "etiket_dogru", "sha_ozet", "set_k_seed")}
    gecti = (say["birebir"] == say["alt_havuz"] == say["alt_train"] == say["sinif_basi_k"] == say["etiket_dogru"]
             == say["sha_ozet"] == say["set_k_seed"] == len(T) == 25 and say["kesisim_val"] == say["kesisim_valfs"] == say["yinelenen"] == 0
             and {r["gomme"] for r in T} == {GOMME} and len(ozet) == 25)
    out = {"kart": "H06a-K5S", "kural": "D2 (TTC)", "zaman": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "yontem": "scripts/teshis_h06a_secim.py T2 (create_samples 10k havuz + KMeans(k,n_init=10,rs=seed) + merkeze en yakın üye), TTC",
           "teshis_betik_sha256": hashlib.sha256((WS / "scripts" / "teshis_h06a_secim.py").read_bytes()).hexdigest(),
           "ozet_sha256": hashlib.sha256(ozet_yol.read_bytes()).hexdigest(),
           "onbellek_sha256": hashlib.sha256((V / "cache" / f"{SET}_emrecan7e10e2fb_L256.npz").read_bytes()).hexdigest(),
           "n": len(T), **say, "uyumsuz": [r for r in T if not r["birebir"]], "SONUC": "GEÇTİ" if gecti else "DUR"}
    (HERE / "d2_ttc_secim.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({kk: v for kk, v in out.items()}, ensure_ascii=False))
    return 0 if gecti else 2


if __name__ == "__main__":
    sys.exit(main())
