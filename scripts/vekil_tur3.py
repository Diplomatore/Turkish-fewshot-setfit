#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
vekil_tur3.py — tur-3 (H05a, H06a) için EĞİTİM-ÖNCESİ geometri vekili ön-kaydı (deney-tahlilci; şef kararı, tahlil-tur2 §6 madde 2).
Vekil tanımı `scripts/analiz_tur2.py` → `geometri()` ile BİREBİR aynı: k-shot örneklerinin (kolun kendi gövdesinin ön-eğitimli,
L2-normalize gömme uzayında) sınıf merkezleri alınır, normalize edilir; train havuzu önbelleğindeki TÜM metinler (OffE 5 seed × k=32 havuz
birleşimi, 2,981 metin) en yakın merkeze atanır; vekil = havuzda OFF'a atanan pay (`havuz_tahmin_1`).
Yalnız train metni. runs/ altında hiçbir H05a/H06a koşumu OKUNMAZ; yalnız H04 referans değerleri `sonuclar/tur2_offe_kucukk.csv`'den.

  H06a: k-shot = varyantlar/H06a_emrecan_emsec/kshot/*.json, uzay = emrecan@7e10e2fb (mevcut önbellek, varyantlar/H06a_emrecan_emsec/cache).
  H05a: k-shot = varyantlar/H02_kmeans/kshot/*.json (= H04), uzay = intfloat/multilingual-e5-base@d1287505, "query: " öneki, modules.json
        zinciri (Transformer → mean Pooling → Normalize), max_seq_length 256 (kart). Gömme CPU'da (CUDA gizli, 2 thread), yerel anlık görüntü.

Kullanım: CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/vekil_tur3.py --e5-cache <npz>
Çıktı: sonuclar/onkayit-vekil-tur3.csv (koşum başına vekil) + stdout özet.
"""
import argparse, csv, glob, json, os, sys
from pathlib import Path

os.environ["CUDA_VISIBLE_DEVICES"] = ""
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analiz_tur1 as A  # noqa: E402

WS = A.WS
KS, SEEDS = A.KS, list(A.SEEDS)
DN = "offenseval_tr"
E5_SNAP = "intfloat/multilingual-e5-base"; E5_SHA = "d128750597153bb5987e10b1c3493a34e5a4502a"


def yukle_npz(p):
    z = np.load(p, allow_pickle=False)
    return [str(i) for i in z["ids"]], z["emb"].astype(np.float64)


def vekil(ids_all, E, ks_ids, tr):
    idx = {i: n for n, i in enumerate(ids_all)}
    if not all(i in idx for i in ks_ids):
        return None
    X = E[[idx[i] for i in ks_ids]]; y = np.array([tr[i]["label"] for i in ks_ids])
    C = np.stack([X[y == c].mean(0) for c in range(2)]); C /= np.linalg.norm(C, axis=1, keepdims=True)
    ph = (E @ C.T).argmax(1)
    return float(np.mean(ph == 1))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--e5-cache", required=True); a = ap.parse_args()
    tr = {r["id"]: r for r in A.jl(WS / "data" / DN / "train.jsonl")}
    ids_em, E_em = yukle_npz(WS / f"varyantlar/H06a_emrecan_emsec/cache/{DN}_emrecan7e10e2fb_L256.npz")
    ids_mm, _ = yukle_npz(WS / f"varyantlar/H02_kmeans/cache/{DN}_mmpnet4328cf26_L256.npz")
    assert ids_em == ids_mm, "havuz id listeleri farklı"
    cp = Path(a.e5_cache)
    if cp.exists():
        ids_e5, E_e5 = yukle_npz(cp); assert ids_e5 == ids_em
    else:
        import torch
        torch.set_num_threads(2)
        from huggingface_hub import snapshot_download
        from sentence_transformers import SentenceTransformer
        yol = snapshot_download(E5_SNAP, revision=E5_SHA, local_files_only=True, cache_dir=str(WS / "data" / "hf_cache" / "hub"))
        m = SentenceTransformer(yol, device="cpu"); m.max_seq_length = 256
        print("e5 modülleri:", [type(x).__name__ for x in m], file=sys.stderr)
        E_e5 = m.encode(["query: " + tr[i]["text"] for i in ids_em], batch_size=32, normalize_embeddings=True,
                        convert_to_numpy=True, show_progress_bar=False).astype(np.float64)
        np.savez(cp, ids=np.array(ids_em), emb=E_e5.astype(np.float32)); ids_e5 = ids_em
    # H04 referansı (tur-2, izinli)
    ref = {(int(r["k"]), int(r["seed"])): r for r in csv.DictReader(open(WS / "sonuclar/tur2_offe_kucukk.csv", encoding="utf-8")) if r["set"] == "offe"}
    rows = []
    for k in KS:
        for sd in SEEDS:
            h02 = json.loads((WS / f"varyantlar/H02_kmeans/kshot/{DN}_k{k}_s{sd}.json").read_text(encoding="utf-8"))["ids"]
            h06 = json.loads((WS / f"varyantlar/H06a_emrecan_emsec/kshot/{DN}_k{k}_s{sd}.json").read_text(encoding="utf-8"))["ids"]
            r = dict(k=k, seed=sd,
                     H04_vekil=vekil(ids_em, E_em, h02, tr),
                     H05a_vekil=vekil(ids_e5, E_e5, h02, tr),
                     H06a_vekil=vekil(ids_em, E_em, h06, tr),
                     H04_valfs_tahminOFF=float(ref[(k, sd)]["H04_valfs_tahminOFF"]), H04_cokme=int(ref[(k, sd)]["H04_cokme"]),
                     H04_vekil_tur2=float(ref[(k, sd)]["geo_kmeans_emrecan_havuz_tahmin_1"]),
                     H06a_H02_ortak_id=len(set(h06) & set(h02)))
            rows.append(r)
    # tutarlılık: H04 vekili tur-2 değerini aynen üretmeli (tanım birebir)
    fark = max(abs(r["H04_vekil"] - r["H04_vekil_tur2"]) for r in rows)
    print("H04 vekil tur-2 ile en büyük fark:", fark)
    assert fark < 1e-4
    with open(WS / "sonuclar/onkayit-vekil-tur3.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader()
        for r in rows:
            w.writerow({k_: (round(v, 4) if isinstance(v, float) else v) for k_, v in r.items()})
    for r in rows:
        print(r["k"], r["seed"], *[f"{r[c]:.3f}" for c in ("H04_vekil", "H05a_vekil", "H06a_vekil", "H04_valfs_tahminOFF")], r["H04_cokme"], r["H06a_H02_ortak_id"])


if __name__ == "__main__":
    main()
