#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H02 — sınıf-içi k-means temsilci k-shot seçimi (kart: hipotezler/H02.md "Değişen tek şey"). CPU; GPU kullanmaz.

Tanım (karttan birebir):
  havuz(set,k,seed) = setfit.data.create_samples(df_train, 10·k, seed)        (sınıf başına 10·k rastgele)
  her sınıf c için: X_c = ebeveyn gövdesinin (paraphrase-multilingual-mpnet-base-v2 @4328cf26, SetFit-öncesi,
     max_seq_length 256, mean pooling) gömmeleri, L2-normalize (kosinüs ≡ Öklid);
     KMeans(n_clusters=k, n_init=10, random_state=seed).fit(X_c); her küme merkezine en yakın GERÇEK örnek.
  Seçim yalnız train metni + sınıf etiketiyle; val/test okunmaz.
Uygulama yorumları (kartın bıraktığı boşluklar; README'de de yazılı):
  - "merkeze en yakın" küme ÜYELERİ arasında aranır (kümeler ayrık → yinelenen id olamaz). Eşitlikte havuz sırası.
  - Boş küme (yalnız ayırt edilemez yinelenen gömmelerde olası) → havuz sırasıyla seçilmemiş ilk örnekle doldurulur,
    sayısı `bos_kume_doldurma`'ya yazılır (beklenen 0).
  - Seçilen id'lerin sırası: sınıf sırası create_samples'ınkiyle aynı (df.label.unique()), sınıf içinde havuz sırası
    (ebeveyn örnekleyicisinin sırası). Böylece "ilk k" seçimi ebeveyni bit-bit verir (kontrol satırı).
  - Gömme önbelleği yalnız herhangi bir havuza girebilecek id'ler için (5 seed × k=32 havuzlarının birleşimi;
    küçük k havuzları bunların öneki — betik bunu denetler). KMeans yalnız havuz noktalarını gördüğü için seçim
    tüm-train gömmesiyle aynıdır; CPU'da tüm OffE train ≈ 30 dk sürdüğü için kapsam daraltıldı.

Alt komutlar (WS kökünden, deney venv'i):
  python varyantlar/H02_kmeans/sec.py gomme [--en-cok 3000]   # eksik gömmeleri ekler (artımlı; ≈16 cümle/s CPU)
  python varyantlar/H02_kmeans/sec.py sec                     # 2 set × 5 k × 5 seed = 50 seçim dosyası + _ozet.json
Çıktı: varyantlar/H02_kmeans/cache/<set>_mmpnet4328cf26_L256.{npz,meta.json}
       varyantlar/H02_kmeans/kshot/<set>_k<k>_s<seed>.json ve kshot/_ozet.json
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(WS / "data" / "hf_cache"))
os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)

SETLER = {"offenseval_tr": "offe", "tsatweets": "tsat"}
KLAR = [2, 4, 8, 16, 32]
SEEDLER = [0, 1, 2, 3, 4]
HAVUZ_CARPAN = 10
GOVDE = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
GOVDE_SHA = "4328cf26390c98c5e3c738b4460a05b95f4911f5"
MAX_LEN = 256
CACHE = HERE / "cache"
KSHOT = HERE / "kshot"


def train_oku(set_adi):
    with open(WS / "data" / set_adi / "train.jsonl", encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def havuzlar(set_adi):
    """(k, seed) → havuz DataFrame; ayrıca önek-tutarlılığını denetler."""
    import pandas as pd
    from setfit.data import create_samples
    df = pd.DataFrame(train_oku(set_adi))
    H = {}
    for seed in SEEDLER:
        for k in KLAR:
            H[(k, seed)] = create_samples(df, HAVUZ_CARPAN * k, seed)
        # önek denetimi: create_samples(df,k,seed) == havuz(k) sınıf başına ilk k ; havuz(k) == havuz(32) öneki
        for k in KLAR:
            eb = create_samples(df, k, seed)
            hv = H[(k, seed)]
            h32 = H[(32, seed)]
            for c in df["label"].unique():
                a = list(eb[eb.label == c]["id"])
                b = list(hv[hv.label == c]["id"])
                z = list(h32[h32.label == c]["id"])
                assert a == b[:k], f"önek-tutarlılık bozuk: {set_adi} k={k} s={seed} c={c}"
                assert b == z[: len(b)], f"havuz öneki bozuk: {set_adi} k={k} s={seed} c={c}"
    return df, H


def cache_yol(set_adi):
    return CACHE / f"{set_adi}_mmpnet{GOVDE_SHA[:8]}_L{MAX_LEN}.npz"


def cache_oku(set_adi):
    import numpy as np
    p = cache_yol(set_adi)
    if not p.exists():
        return {}
    z = np.load(p, allow_pickle=False)
    return dict(zip([str(x) for x in z["ids"]], z["emb"]))


def cmd_gomme(a):
    import numpy as np
    import torch
    torch.cuda.is_available = lambda: False      # GPU'ya hiç dokunma (kapı B GPU'da); model ayrıca device="cpu" ile yüklenir
    torch.cuda.device_count = lambda: 0
    torch.set_num_threads(a.thread)
    from huggingface_hub import snapshot_download
    from sentence_transformers import SentenceTransformer
    CACHE.mkdir(exist_ok=True)
    yol = snapshot_download(GOVDE, revision=GOVDE_SHA, local_files_only=True,
                            allow_patterns=["*.json", "*.txt", "*.model", "*.safetensors"])
    model = None
    butce = a.en_cok
    for set_adi in SETLER:
        df, H = havuzlar(set_adi)
        gerek = sorted(set().union(*[set(h["id"]) for h in H.values()]))
        metin = dict(zip(df["id"], df["text"]))
        var = cache_oku(set_adi)
        eksik = [i for i in gerek if i not in var]
        print(f"[gomme] {set_adi}: havuz birleşimi {len(gerek)} id, önbellekte {len(var)}, eksik {len(eksik)}")
        if not eksik or butce <= 0:
            continue
        if model is None:
            model = SentenceTransformer(yol, device="cpu")
            model.max_seq_length = MAX_LEN
            assert [type(m).__name__ for m in model] == ["Transformer", "Pooling"], model
            assert model[1].get_config_dict().get("pooling_mode", "mean") == "mean", model[1].get_config_dict()
        parca = eksik[:butce]
        t0 = time.time()
        E = model.encode([metin[i] for i in parca], batch_size=64, normalize_embeddings=True,
                         convert_to_numpy=True, show_progress_bar=False).astype(np.float32)
        butce -= len(parca)
        var.update(zip(parca, E))
        ids = sorted(var)
        np.savez(cache_yol(set_adi), ids=np.array(ids), emb=np.stack([var[i] for i in ids]))
        meta = {"govde": GOVDE, "sha": GOVDE_SHA, "max_seq_length": MAX_LEN, "pooling": "mean", "l2_normalize": True,
                "cihaz": "cpu", "torch": torch.__version__, "n": len(ids), "kapsam": "5 seed x k=32 havuz birlesimi",
                "guncelleme": time.strftime("%Y-%m-%dT%H:%M:%S")}
        cache_yol(set_adi).with_suffix(".meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[gomme] {set_adi}: +{len(parca)} gömme {time.time() - t0:.0f} s; önbellek {len(ids)}/{len(gerek)}")
    return 0


def kmeans_sec(X, k, seed):
    """X: (n, d) L2-normalize. → (seçilen satır indeksleri [havuz sırasıyla], boş küme doldurma sayısı, inertia)"""
    import numpy as np
    from sklearn.cluster import KMeans
    km = KMeans(n_clusters=k, n_init=10, random_state=seed).fit(X)
    sec, doldur = [], 0
    for j in range(k):
        uye = np.where(km.labels_ == j)[0]
        if len(uye) == 0:
            doldur += 1
            continue
        d = ((X[uye] - km.cluster_centers_[j]) ** 2).sum(1)
        sec.append(int(uye[np.argmin(d)]))       # argmin: eşitlikte ilk (havuz sırası)
    if doldur:
        for i in range(len(X)):
            if len(sec) == k:
                break
            if i not in sec:
                sec.append(i)
    return sorted(sec), doldur, float(km.inertia_)


def cmd_sec(a):
    import numpy as np
    KSHOT.mkdir(exist_ok=True)
    ozet = []
    for set_adi, kisa in SETLER.items():
        df, H = havuzlar(set_adi)
        E = cache_oku(set_adi)
        metin = dict(zip(df["id"], df["text"]))
        etiket = dict(zip(df["id"], df["label"]))
        siniflar = list(df["label"].unique())
        for seed in SEEDLER:
            for k in KLAR:
                hv = H[(k, seed)]
                ids_sinif, inert, dold = {}, {}, 0
                for c in siniflar:
                    pid = list(hv[hv.label == c]["id"])
                    eksik = [i for i in pid if i not in E]
                    if eksik:
                        raise SystemExit(f"HATA: {set_adi} {len(eksik)} havuz id'sinin gömmesi yok → önce `sec.py gomme`")
                    X = np.stack([E[i] for i in pid]).astype(np.float64)
                    secr, d_, inr = kmeans_sec(X, k, seed)
                    ids_sinif[str(int(c))] = [pid[i] for i in secr]
                    inert[str(int(c))] = round(inr, 8)   # son hane iş parçacığı sayısına göre oynar; id seçimi oynamaz (denetlendi)
                    dold += d_
                ids = [i for c in siniflar for i in ids_sinif[str(int(c))]]
                eb = [i for c in siniflar for i in list(hv[hv.label == c]["id"])[:k]]
                # mekanik denetim (kart): sınıf başına tam k, yinelenen yok, havuzda ve train'de, sınıf doğru
                assert len(ids) == len(set(ids)) == k * len(siniflar)
                assert all(etiket[i] == int(c) for c in siniflar for i in ids_sinif[str(int(c))])
                assert set(ids) <= set(hv["id"])
                kayit = {"set": set_adi, "k": k, "seed": seed, "yontem": "kmeans_merkez_en_yakin_uye",
                         "havuz": f"create_samples(df_train, {HAVUZ_CARPAN}*k, seed)", "havuz_boyutu_sinif": HAVUZ_CARPAN * k,
                         "gomme": {"govde": GOVDE, "sha": GOVDE_SHA, "max_seq_length": MAX_LEN, "pooling": "mean",
                                   "l2_normalize": True, "cihaz": "cpu"},
                         "kmeans": {"n_clusters": k, "n_init": 10, "random_state": seed},
                         "sinif_sirasi": [int(c) for c in siniflar], "ids_sinif": ids_sinif, "ids": ids,
                         "ebeveyn_ids": eb, "ayni_ebeveyn": ids == eb, "ebeveynden_farkli_id": len(set(ids) - set(eb)),
                         "bos_kume_doldurma": dold, "inertia_sinif": inert}
                p = KSHOT / f"{set_adi}_k{k}_s{seed}.json"
                p.write_text(json.dumps(kayit, ensure_ascii=False, indent=1), encoding="utf-8")
                pos = [i for i in ids if etiket[i] == 2] if kisa == "tsat" else []
                pos_eb = [i for i in eb if etiket[i] == 2] if kisa == "tsat" else []
                url = lambda L: round(sum(bool(re.search(r"\bURL\b", metin[i])) for i in L) / len(L), 3) if L else None
                cin = lambda L: round(sum(bool(re.search(r"\(@ |I['’]m at", metin[i])) for i in L) / len(L), 3) if L else None
                ozet.append({"set": kisa, "k": k, "seed": seed, "farkli_id": kayit["ebeveynden_farkli_id"],
                             "ayni_ebeveyn": kayit["ayni_ebeveyn"], "bos_kume": dold,
                             "ort_uzunluk_sec": round(float(np.mean([len(metin[i]) for i in ids])), 1),
                             "ort_uzunluk_eb": round(float(np.mean([len(metin[i]) for i in eb])), 1),
                             "pos_url_sec": url(pos), "pos_url_eb": url(pos_eb),
                             "pos_checkin_sec": cin(pos), "pos_checkin_eb": cin(pos_eb),
                             "sha256": hashlib.sha256(p.read_bytes()).hexdigest()})
    (KSHOT / "_ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in ozet:
        print(json.dumps({k_: v for k_, v in r.items() if k_ != "sha256"}, ensure_ascii=False))
    print(f"[sec] {len(ozet)} seçim dosyası → {KSHOT}")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    g = sp.add_parser("gomme")
    g.add_argument("--en-cok", type=int, default=3000, help="bu çağrıda en çok kaç yeni gömme (foreground ≤ ~4 dk)")
    g.add_argument("--thread", type=int, default=6)
    sp.add_parser("sec")
    a = p.parse_args()
    return cmd_gomme(a) if a.cmd == "gomme" else cmd_sec(a)


if __name__ == "__main__":
    sys.exit(main())
