#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
teshis_h06a_secim.py — K4 tur-3 İNCELE teşhisi, kart H06a (seçim gömmesi mmpnet → emrecan). deney-tahlilci mod 1b/2.
CPU, 2 thread; GPU'ya DOKUNMAZ (torch.cuda saf Python düzeyinde kapatılır). runs/ altına YAZMAZ; varyant dosyalarını DEĞİŞTİRMEZ.

Bağımsız kod yolu (varyantın `sec_emrecan.py`'sini ve H02 `sec.kmeans_sec`'i ÇAĞIRMAZ):
  (T1) havuz yeniden üretimi: setfit.data.create_samples(df_train, 10·k, seed) (paket fonksiyonu, H02 kodu değil)
  (T2) seçim yeniden üretimi: önbellek gömmeleri + sklearn KMeans(k, n_init=10, random_state=seed) + merkeze en yakın üye
       → `varyantlar/H06a_emrecan_emsec/kshot/*.json` ile id düzeyinde karşılaştırma (50 dosya)
  (T3) önbellek doğruluğu ("yanlış önbellek" hipotezi): 48 havuz metni (seçilenler dahil) emrecan@7e10e2fb ile CPU'da yeniden
       gömülür → önbellek vektörüyle kosinüs; aynı id'ler mmpnet önbelleğiyle de karşılaştırılır (karışma testi)
  (T4) kapsam: önbellek id'leri ⊂ train, ∩ val = ∩ val_fewshot = ∅ (test dosyası OKUNMAZ; train∩test = 0 manifestte)
Çıktı: sonuclar/tur3_h06a_secim_teshis.json
Kullanım (WS kökü): CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 PYTHONIOENCODING=utf-8 \
    env/.venv/Scripts/python.exe scripts/teshis_h06a_secim.py
"""
import hashlib, json, os, sys, time
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
os.environ.setdefault("HF_HOME", str(WS / "data" / "hf_cache"))
os.environ["HF_HUB_OFFLINE"] = "1"; os.environ["TRANSFORMERS_OFFLINE"] = "1"; os.environ["TOKENIZERS_PARALLELISM"] = "false"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import numpy as np  # noqa: E402
import torch  # noqa: E402
torch.cuda.is_available = lambda: False
torch.cuda.device_count = lambda: 0
torch.set_num_threads(2)

SETLER = {"offenseval_tr": "offe", "tsatweets": "tsat"}
KLAR, SEEDLER = [2, 4, 8, 16, 32], [0, 1, 2, 3, 4]
V = WS / "varyantlar" / "H06a_emrecan_emsec"
EMRECAN, EM_SHA = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr", "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"


def jl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def npz(p):
    z = np.load(p, allow_pickle=False)
    return dict(zip([str(x) for x in z["ids"]], z["emb"]))


def main():
    import pandas as pd
    from setfit.data import create_samples
    from sklearn.cluster import KMeans
    out = {"zaman": time.strftime("%Y-%m-%dT%H:%M:%S")}
    ozet = {r["dosya"]: r for r in json.loads((V / "kshot" / "_ozet.json").read_text(encoding="utf-8"))}
    T2, T4, ornek = [], {}, {}
    for set_adi, kisa in SETLER.items():
        tr = jl(WS / "data" / set_adi / "train.jsonl")
        val_ids = {r["id"] for r in jl(WS / "data" / set_adi / "val.jsonl")}
        vfs_ids = {r["id"] for r in jl(WS / "data" / set_adi / "val_fewshot.jsonl")}
        df = pd.DataFrame(tr); tr_ids = set(df["id"]); lab = dict(zip(df["id"], df["label"]))
        E = npz(V / "cache" / f"{set_adi}_emrecan7e10e2fb_L256.npz")
        M = npz(WS / "varyantlar" / "H02_kmeans" / "cache" / f"{set_adi}_mmpnet4328cf26_L256.npz")
        T4[kisa] = dict(cache_n=len(E), cache_alt_train=int(set(E) <= tr_ids), cache_kesisim_val=len(set(E) & val_ids),
                        cache_kesisim_valfs=len(set(E) & vfs_ids), valfs_alt_val=int(vfs_ids <= val_ids),
                        cache_id_ayni_mmpnet_cache=int(set(E) == set(M)),
                        norm_min=float(min(np.linalg.norm(v) for v in E.values())), norm_max=float(max(np.linalg.norm(v) for v in E.values())))
        siniflar = list(df["label"].unique())
        havuz_birlesim = set()
        for seed in SEEDLER:
            for k in KLAR:
                hv = create_samples(df, 10 * k, seed)
                havuz_birlesim |= set(hv["id"])
                f = V / "kshot" / f"{set_adi}_k{k}_s{seed}.json"
                ham = f.read_bytes(); kay = json.loads(ham.decode("utf-8"))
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
                dosya_ids = kay["ids"]
                T2.append(dict(set=kisa, k=k, seed=seed,
                               ayni_sinif_bazinda=int(all(yeni[c] == kay["ids_sinif"][c] for c in yeni)),
                               ayni_kume=int(set(sum(yeni.values(), [])) == set(dosya_ids)),
                               alt_havuz=int(set(dosya_ids) <= set(hv["id"])), alt_train=int(set(dosya_ids) <= tr_ids),
                               kesisim_val=len(set(dosya_ids) & val_ids), kesisim_valfs=len(set(dosya_ids) & vfs_ids),
                               yinelenen=len(dosya_ids) - len(set(dosya_ids)),
                               sinif_basi_k=int(all(len(kay["ids_sinif"][str(int(c))]) == k for c in siniflar)),
                               etiket_dogru=int(all(lab[i] == int(c) for c in kay["ids_sinif"] for i in kay["ids_sinif"][c])),
                               sha_ozet=int(hashlib.sha256(ham).hexdigest() == ozet[f.name]["sha256"]),
                               gomme_alani=kay.get("secim_gomme")))
        T4[kisa]["havuz_birlesimi_n"] = len(havuz_birlesim)
        T4[kisa]["cache_id_eq_havuz_birlesimi"] = int(set(E) == havuz_birlesim)
        # T3 için örnek: seçilen id'lerden 16 + rastgele havuz id'lerinden 8 (sabit tohum)
        sec_ids = sorted({i for r in T2 if r["set"] == kisa for i in json.loads((V / "kshot" / f"{set_adi}_k{r['k']}_s{r['seed']}.json").read_text(encoding="utf-8"))["ids"]})
        rng = np.random.default_rng(7)
        a = list(rng.choice(sec_ids, 16, replace=False)); b = list(rng.choice(sorted(havuz_birlesim - set(a)), 8, replace=False))
        metin = dict(zip(df["id"], df["text"]))
        ornek[kisa] = ([str(x) for x in a + b], [metin[str(x)] for x in a + b], E, M)
    out["T2_secim"] = dict(n=len(T2), **{k_: int(sum(r[k_] for r in T2)) for k_ in
                          ("ayni_sinif_bazinda", "ayni_kume", "alt_havuz", "alt_train", "kesisim_val", "kesisim_valfs", "yinelenen",
                           "sinif_basi_k", "etiket_dogru", "sha_ozet")},
                          gomme_alani=sorted({r["gomme_alani"] for r in T2}),
                          uyumsuz=[r for r in T2 if not (r["ayni_sinif_bazinda"] and r["ayni_kume"])])
    out["T4_kapsam"] = T4
    # ---- T3: önbellek doğruluğu ----
    from huggingface_hub import snapshot_download
    from sentence_transformers import SentenceTransformer
    yol = snapshot_download(EMRECAN, revision=EM_SHA, local_files_only=True, allow_patterns=["*.json", "*.txt", "*.safetensors"])
    m = SentenceTransformer(yol, device="cpu"); m.max_seq_length = 256
    T3 = {}
    t0 = time.time()
    for kisa, (ids, txt, E, M) in ornek.items():
        Z = m.encode(txt, batch_size=16, normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False)
        C = np.array([float(np.dot(Z[j], E[i])) for j, i in enumerate(ids)])
        Em = np.stack([E[i] for i in ids]); Mm = np.stack([M[i] for i in ids])
        # karışma testi: önbellek vektörü mmpnet vektörüne eşit mi; aynı metinler arası ikili kosinüs yapıları farklı mı
        ust = np.triu_indices(len(ids), 1)
        T3[kisa] = dict(n=len(ids), kos_min=float(C.min()), kos_ort=float(C.mean()),
                        mmpnet_ile_bitbit=int(np.array_equal(Em, Mm)),
                        ikili_kos_kor_emrecan_mmpnet=float(np.corrcoef((Em @ Em.T)[ust], (Mm @ Mm.T)[ust])[0, 1]),
                        ikili_kos_kor_yeniden_onbellek=float(np.corrcoef((Z @ Z.T)[ust], (Em @ Em.T)[ust])[0, 1]))
    T3["sure_sn"] = round(time.time() - t0, 1); T3["model_sha"] = EM_SHA; T3["cihaz"] = str(m.device)
    out["T3_onbellek"] = T3
    (WS / "sonuclar" / "tur3_h06a_secim_teshis.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k_: v for k_, v in out.items()}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
