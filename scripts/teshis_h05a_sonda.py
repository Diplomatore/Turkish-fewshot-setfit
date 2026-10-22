#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
teshis_h05a_sonda.py — K4 tur-3 H05a TEŞHİSİ (deney-tahlilci, mod 1b/2). YALNIZ TEŞHİS: kart kararı değişmez, yeni varyant koşulmaz,
runs/ altına yazılmaz, GPU kullanılmaz (CUDA_VISIBLE_DEVICES=""), en çok 2 CPU thread.

Soru: H05a'nın H04'e göre −6.05 puanlık düşüşü (OffE k=32 −0.102, kartın YÖN/TEŞHİS sınırı −0.10 aşıldı) kurulum hatası mı, e5'in
gerçek özelliği mi? Ana hipotez: e5'in modül zincirindeki Normalize (L2, norm 1) + SetFit varsayılan başlığı LogisticRegression(C=1)
→ başlık aşırı düzenlileştirilmiş. Yan hipotezler: e5 kosinüs uzayının anizotropisi; "query: " öneki.

Yöntem: İNCE AYARSIZ (donmuş, SetFit öncesi) gömme sondası. Aynı H02 k-shot dosyaları (`varyantlar/H02_kmeans/kshot/`, salt-okunur),
değerlendirme val_fewshot (valfs; ana metrik bölmesi). Her (set,k,seed) üçlüsünde başlık = sklearn LogisticRegression; koşullar:
  gövde ∈ {e5+"query: ", e5 öneksiz, emrecan, mmpnet}  ×  gömme ∈ {ham (mean pooling), L2}  ×  başlık ∈ {C=1 (SetFit varsayılanı,
  max_iter=100), C=100 (max_iter=5000), StandardScaler + C=1}.
SetFit'in gerçek yolu: e5 → L2 + C=1 (Normalize modülü gövdede); emrecan ve mmpnet → ham + C=1 (Normalize yok, normalize_embeddings=False).
Not: CosineSimilarityLoss ölçek-bağımsızdır (cos(u/|u|, v/|v|) = cos(u, v)) → Normalize gövde ince ayarını değiştirmez, yalnız başlığın
gördüğü vektörün ölçeğini değiştirir. Bu yüzden Normalize×LR sorusu donmuş sondayla ayrıştırılabilir; ince ayarın kendisi ölçülmez.

Ek ölçüler: ham gömme normu, valfs içi ortalama ikili kosinüs (anizotropi), sınıf-içi/sınıf-arası kosinüs.

Kullanım (WS kökü):
  CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 PYTHONIOENCODING=utf-8 \
    env/.venv/Scripts/python.exe scripts/teshis_h05a_sonda.py --cache <scratch_dizini>
Çıktı: sonuclar/tur3_h05a_sonda.csv (üçlü × koşul), sonuclar/tur3_h05a_sonda_ozet.json
"""
import argparse, csv, json, os, sys, time
from pathlib import Path

os.environ.setdefault("CUDA_VISIBLE_DEVICES", "")
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")
WS = Path(__file__).resolve().parents[1]
os.environ.setdefault("HF_HOME", str(WS / "data" / "hf_cache"))
os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")

import numpy as np  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
SETLER = {"offe": ("offenseval_tr", 2), "tsat": ("tsatweets", 3)}
KS = [2, 4, 8, 16, 32]
SEEDS = range(5)
HUB = WS / "data" / "hf_cache" / "hub"
GOVDELER = {  # etiket: (yerel anlık görüntü, önek)
    "e5q": (HUB / "models--intfloat--multilingual-e5-base/snapshots/d128750597153bb5987e10b1c3493a34e5a4502a", "query: "),
    "e5": (HUB / "models--intfloat--multilingual-e5-base/snapshots/d128750597153bb5987e10b1c3493a34e5a4502a", ""),
    "emrecan": (HUB / "models--emrecan--bert-base-turkish-cased-mean-nli-stsb-tr/snapshots/7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe", ""),
    "mmpnet": (HUB / "models--sentence-transformers--paraphrase-multilingual-mpnet-base-v2/snapshots/4328cf26390c98c5e3c738b4460a05b95f4911f5", ""),
}
SETFIT_YOLU = {"e5q": "L2", "e5": "L2", "emrecan": "ham", "mmpnet": "ham"}   # SetFit'te başlığın gördüğü gömme


def jl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def metinleri_topla():
    """Gerekli tüm metinler: H02 k-shot id'leri (train) + val_fewshot. Test/TTC okunmaz."""
    veri, kshot = {}, {}
    for s, (dn, _) in SETLER.items():
        tr = {r["id"]: r for r in jl(WS / "data" / dn / "train.jsonl")}
        vf = jl(WS / "data" / dn / "val_fewshot.jsonl")
        veri[s] = {"train": tr, "valfs": vf}
        for k in KS:
            for sd in SEEDS:
                d = json.loads((WS / "varyantlar/H02_kmeans/kshot" / f"{dn}_k{k}_s{sd}.json").read_text(encoding="utf-8"))
                ids = [i for c in d["sinif_sirasi"] for i in d["ids_sinif"][str(c)]]
                kshot[(s, k, sd)] = ids
    return veri, kshot


def gomme_hesapla(etiket, metinler, cache_dir):
    """→ {metin_anahtarı: ham mean-pooling vektörü}. Normalize modülü (e5) ATLANIR: zincir [Transformer, Pooling]."""
    yol = cache_dir / f"sonda_{etiket}.npz"
    anahtarlar = sorted(metinler)
    if yol.exists():
        z = np.load(yol, allow_pickle=True)
        if list(z["anahtar"]) == anahtarlar:
            return dict(zip(anahtarlar, z["X"]))
    import torch
    from sentence_transformers import SentenceTransformer
    torch.set_num_threads(2)
    snap, onek = GOVDELER[etiket]
    st = SentenceTransformer(str(snap), device="cpu")
    st.max_seq_length = 256
    moduller = [type(m).__name__ for m in st]
    govde = SentenceTransformer(modules=[st[0], st[1]], device="cpu")   # Normalize yok → ham
    govde.max_seq_length = 256
    t0 = time.time()
    X = govde.encode([onek + metinler[a] for a in anahtarlar], batch_size=32, convert_to_numpy=True,
                     normalize_embeddings=False, show_progress_bar=False)
    print(f"[sonda] {etiket}: {len(anahtarlar)} metin, {time.time() - t0:.0f} sn, modüller={moduller}", flush=True)
    np.savez(yol, anahtar=np.array(anahtarlar, dtype=object), X=X, moduller=np.array(moduller, dtype=object))
    return dict(zip(anahtarlar, X))


def mf1(y, p, n):
    from sklearn.metrics import f1_score
    return float(f1_score(y, p, labels=list(range(n)), average="macro", zero_division=0))


def bas(adi):
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    if adi == "C1":
        return LogisticRegression()                       # SetFit varsayılanı (head_params boş)
    if adi == "C100":
        return LogisticRegression(C=100, max_iter=5000)
    if adi == "std_C1":
        return make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    raise ValueError(adi)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    a = ap.parse_args()
    cache_dir = Path(a.cache); cache_dir.mkdir(parents=True, exist_ok=True)
    veri, kshot = metinleri_topla()
    metinler = {}
    for s in SETLER:
        for ids in (v for kk, v in kshot.items() if kk[0] == s):
            for i in ids:
                metinler[f"{s}|tr|{i}"] = veri[s]["train"][i]["text"]
        for r in veri[s]["valfs"]:
            metinler[f"{s}|vf|{r['id']}"] = r["text"]
    print(f"[sonda] toplam benzersiz metin {len(metinler)}", flush=True)
    G = {g: gomme_hesapla(g, metinler, cache_dir) for g in GOVDELER}

    import warnings
    from sklearn.exceptions import ConvergenceWarning
    warnings.filterwarnings("ignore", category=ConvergenceWarning)
    ozet = {"geometri": {}, "uyari": "donmuş gömme sondası; SetFit ince ayarı YOK — yalnız teşhis"}
    satirlar = []
    for g in GOVDELER:
        for s, (dn, n) in SETLER.items():
            vf = veri[s]["valfs"]
            Xv = np.stack([G[g][f"{s}|vf|{r['id']}"] for r in vf]); yv = np.array([int(r["label"]) for r in vf])
            nr = np.linalg.norm(Xv, axis=1); U = Xv / nr[:, None]; S = U @ U.T
            iu = np.triu_indices(len(U), 1); ayni = (yv[:, None] == yv[None, :])[iu]
            ozet["geometri"][f"{g}|{s}"] = dict(norm_ort=float(nr.mean()), norm_std=float(nr.std()),
                                                cos_ort=float(S[iu].mean()), cos_std=float(S[iu].std()),
                                                cos_sinif_ici=float(S[iu][ayni].mean()), cos_sinif_arasi=float(S[iu][~ayni].mean()),
                                                cos_fark=float(S[iu][ayni].mean() - S[iu][~ayni].mean()))
            for k in KS:
                for sd in SEEDS:
                    ids = kshot[(s, k, sd)]
                    Xt = np.stack([G[g][f"{s}|tr|{i}"] for i in ids]); yt = np.array([int(veri[s]["train"][i]["label"]) for i in ids])
                    for gom in ("ham", "L2"):
                        f = (lambda X: X / np.linalg.norm(X, axis=1, keepdims=True)) if gom == "L2" else (lambda X: X)
                        A_, B_ = f(Xt), f(Xv)
                        for b in ("C1", "C100", "std_C1"):
                            clf = bas(b).fit(A_, yt)
                            pr = clf.predict_proba(B_); yh = pr.argmax(1)
                            lr = clf[-1] if hasattr(clf, "steps") else clf
                            satirlar.append(dict(govde=g, set=s, k=k, seed=sd, gomme=gom, bas=b,
                                                 setfit_yolu=int(gom == SETFIT_YOLU[g] and b == "C1"),
                                                 valfs_macro_f1=mf1(yv, yh, n), train_acc=float((clf.predict(A_) == yt).mean()),
                                                 guven=float(pr.max(1).mean()), w_norm=float(np.linalg.norm(lr.coef_)),
                                                 tahmin_OFF=float(np.mean(yh == 1)) if s == "offe" else None,
                                                 cokme=int(np.bincount(yh, minlength=n).max() / len(yh) > 0.9),
                                                 n_iter=int(np.max(lr.n_iter_))))
    out = WS / "sonuclar" / "tur3_h05a_sonda.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(satirlar[0])); w.writeheader(); w.writerows(satirlar)
    # özet: koşul başına 50 üçlü ortalaması (2 set × 5 k eşit = basit ortalama, ana metrikle aynı ağırlık)
    agg = {}
    for r in satirlar:
        agg.setdefault(f"{r['govde']}|{r['gomme']}|{r['bas']}", []).append(r["valfs_macro_f1"])
    ozet["kosul_ort_50"] = {kk: float(np.mean(v)) for kk, v in sorted(agg.items())}
    (WS / "sonuclar" / "tur3_h05a_sonda_ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ozet["kosul_ort_50"], indent=1))
    print(json.dumps(ozet["geometri"], indent=1))


if __name__ == "__main__":
    main()
