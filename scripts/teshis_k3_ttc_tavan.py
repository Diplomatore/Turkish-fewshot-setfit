# -*- coding: utf-8 -*-
"""Teshis: K3 TTC baseline "literaturde gorulmemis kadar iyi" (ust esik 0.92) ihlali.

Yalniz train + val okunur (TTC TEST'E DOKUNULMAZ). runs/ altina yazilmaz; yeniden kosum yok.
Cikti: sonuclar/teshis_k3_ttc_tavan.json (+ stdout ozeti).
Calistirma (WS kokunden, CPU, <=2 thread):
  OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 env/.venv/Scripts/python.exe scripts/teshis_k3_ttc_tavan.py
"""
import json, re, glob, os, sys, unicodedata, collections, time
from pathlib import Path
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import f1_score, accuracy_score, confusion_matrix

WS = Path(__file__).resolve().parents[1]
D = WS / "data" / "ttc3600"
C = 6
AD = ["ekonomi", "kultursanat", "saglik", "siyaset", "spor", "teknoloji"]
rng = np.random.default_rng(12345)


def oku(p):
    return [json.loads(l) for l in open(p, encoding="utf-8")]


train, val = oku(D / "train.jsonl"), oku(D / "val.jsonl")
valfs = oku(D / "val_fewshot.jsonl")
assert [r["id"] for r in valfs] == [r["id"] for r in val] and [r["text"] for r in valfs] == [r["text"] for r in val]
tr_id = {r["id"]: i for i, r in enumerate(train)}
va_id = {r["id"]: i for i, r in enumerate(val)}
assert not (set(tr_id) & set(va_id)), "train/val id cakismasi"
ytr = np.array([r["label"] for r in train]); yva = np.array([r["label"] for r in val])
# etiket esleme: id icindeki klasor adi == label_text == AD[label]
esl_hata = sum(1 for r in train + val if not (r["id"].split("-")[1] == r["label_text"] == AD[r["label"]]))

out = {"n_train": len(train), "n_val": len(val), "val_eq_valfs": True, "etiket_esleme_hata": esl_hata,
       "val_sinif": np.bincount(yva, minlength=C).tolist()}


def tr_lower(t):
    return t.replace("İ", "i").replace("I", "ı").lower()


def agresif(t):  # NFC, kucuk harf, harf/rakam disi sil, bosluk daralt
    t = tr_lower(unicodedata.normalize("NFC", t))
    t = re.sub(r"[^\w]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


# --- 1a: agresif normalize esitlik + bas 300 karakter esitligi
A_tr = collections.defaultdict(list)
for i, r in enumerate(train):
    A_tr[agresif(r["text"])].append(i)
agr_eq = [j for j, r in enumerate(val) if agresif(r["text"]) in A_tr]
P_tr = collections.defaultdict(list)
for i, r in enumerate(train):
    P_tr[agresif(r["text"])[:300]].append(i)
bas_eq = [j for j, r in enumerate(val) if len(agresif(r["text"])) >= 300 and agresif(r["text"])[:300] in P_tr]
out["agresif_normalize_esit_val"] = len(agr_eq)
out["bas300_esit_val"] = len(bas_eq)
out["bas300_esit_ornek"] = [{"val": val[j]["id"], "train": [train[i]["id"] for i in P_tr[agresif(val[j]["text"])[:300]]],
                             "ayni_etiket": all(ytr[i] == yva[j] for i in P_tr[agresif(val[j]["text"])[:300]])}
                            for j in bas_eq[:20]]

# --- 1b: TF-IDF kosinus (tam metin karakter 3-5 gram; kelime 1-2 gram; bas 1500 karakter ~ 256 token)
LEAD = 1500
temsil = {}
for ad, vec, f in (
    ("char_tam", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=2, lowercase=True), lambda t: t),
    ("kelime_tam", TfidfVectorizer(analyzer="word", ngram_range=(1, 2), sublinear_tf=True, min_df=1, lowercase=True), lambda t: t),
    ("char_bas1500", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=2, lowercase=True), lambda t: t[:LEAD]),
):
    Xtr = vec.fit_transform([f(r["text"]) for r in train]); Xva = vec.transform([f(r["text"]) for r in val])
    S = (Xva @ Xtr.T).toarray()                       # 340 x 2727 (satirlar l2-normlu)
    nn = S.argmax(1); mx = S.max(1)
    Svv = (Xva @ Xva.T).toarray(); np.fill_diagonal(Svv, 0)
    temsil[ad] = {"S": S, "nn": nn, "mx": mx}
    d = {"esik": {}}
    for th in (0.95, 0.9, 0.8, 0.7):
        m = mx >= th
        d["esik"][str(th)] = {"val_n": int(m.sum()), "nn_ayni_etiket": int((ytr[nn[m]] == yva[m]).sum()),
                             "sinif_dagilim": np.bincount(yva[m], minlength=C).tolist(),
                             "val_ici_cift": int((np.triu(Svv, 1) >= th).sum())}
    d["max_kos_yuzdelik"] = {q: float(np.quantile(mx, q)) for q in (0.5, 0.9, 0.95, 0.99, 1.0)}
    # referans: train ici en yakin komsu (tekillestirilmis train'de ayni dagilim beklenir)
    sub = rng.choice(len(train), 400, replace=False)
    Stt = (Xtr[sub] @ Xtr.T).toarray(); Stt[np.arange(400), sub] = 0
    d["train_ici_max_kos_yuzdelik"] = {q: float(np.quantile(Stt.max(1), q)) for q in (0.5, 0.9, 0.95, 0.99, 1.0)}
    d["train_ici_ge_0.8_oran"] = float((Stt.max(1) >= 0.8).mean())
    # 1-NN dogrulugu (tum train) ve en yakin komsu ayni etiket orani
    d["nn1_val_acc_tamtrain"] = float((ytr[nn] == yva).mean())
    d["en_yuksek_10"] = [{"val": val[j]["id"], "train": train[nn[j]]["id"], "kos": round(float(mx[j]), 4),
                          "ayni_etiket": bool(ytr[nn[j]] == yva[j])} for j in np.argsort(-mx)[:10]]
    out["kosinus_" + ad] = d

# 1c: yakin kopya cifti icin kelime 5-shingle Jaccard + icerme (val'in train'de icerilme orani)
def shingle(t, n=5):
    w = agresif(t).split()
    return {" ".join(w[i:i + n]) for i in range(max(1, len(w) - n + 1))}
jac = []
for j in range(len(val)):
    i = temsil["char_tam"]["nn"][j]
    a, b = shingle(val[j]["text"]), shingle(train[i]["text"])
    jac.append((len(a & b) / max(1, len(a | b)), len(a & b) / max(1, len(a))))
jac = np.array(jac)
out["shingle5_nn"] = {"jaccard_ge_0.5": int((jac[:, 0] >= 0.5).sum()), "jaccard_ge_0.8": int((jac[:, 0] >= 0.8).sum()),
                      "icerme_ge_0.5": int((jac[:, 1] >= 0.5).sum()), "icerme_ge_0.8": int((jac[:, 1] >= 0.8).sum()),
                      "jaccard_yuzdelik": {q: float(np.quantile(jac[:, 0], q)) for q in (0.5, 0.9, 0.99, 1.0)}}

# yakin kopya kumeleri (birlesik tanim): herhangi bir temsilde kos>=th VEYA shingle icerme>=0.5
def ykumesi(th):
    m = np.zeros(len(val), bool)
    for ad in temsil:
        m |= temsil[ad]["mx"] >= th
    return m | (jac[:, 1] >= 0.5)
YK = {"0.9": ykumesi(0.9), "0.8": ykumesi(0.8)}
out["yakin_kopya_birlesik"] = {k: {"n": int(v.sum()), "ids": [val[j]["id"] for j in np.where(v)[0]][:60]} for k, v in YK.items()}


# --- hizli makro-F1
def mf1(y, p):
    cm = np.bincount(y * C + p, minlength=C * C).reshape(C, C)
    tp = np.diag(cm); fp = cm.sum(0) - tp; fn = cm.sum(1) - tp
    den = 2 * tp + fp + fn
    f = np.where(den > 0, 2 * tp / np.maximum(den, 1), 0.0)
    return f.mean()


# --- 2/3/4: kosumlar
kos = []
for rd in sorted(glob.glob(str(WS / "runs" / "*_baseline_*_ttc_k*_s*"))):
    rd = Path(rd)
    if "duman" in rd.name or not (rd / "metrics.json").exists():
        continue
    M = json.load(open(rd / "metrics.json", encoding="utf-8"))
    if M.get("kisaltilmis"):
        continue
    P = [json.loads(l) for l in open(rd / "preds_val.jsonl", encoding="utf-8")]
    ks = json.load(open(rd / "kshot_ids.json", encoding="utf-8"))
    pv = [r for r in P if r["bolme"] == "val"]
    assert len(pv) == len(val), (rd.name, len(pv))
    idx = np.array([va_id[r["id"]] for r in pv]); order = np.argsort(idx)
    y = np.array([r["y"] for r in pv])[order]; p = np.array([r["tahmin"] for r in pv])[order]
    assert (y == yva).all(), rd.name
    ksi = np.array([tr_id[i] for i in ks["ids"]])
    assert len(set(ks["ids"]) & set(va_id)) == 0
    # val dokumaninin k-shot havuzuna en yuksek benzerligi (char_tam)
    mxk = temsil["char_tam"]["S"][:, ksi].max(1)
    mxk_b = temsil["char_bas1500"]["S"][:, ksi].max(1)
    yon = M["yontem"]; k = int(M["k"]); s = int(M["seed"])
    rec_f1 = float(f1_score(y, p, average="macro")); rec_acc = float(accuracy_score(y, p))
    r = {"run": rd.name, "yontem": yon, "k": k, "seed": s, "n_kshot": len(ksi),
         "kshot_sinif": np.bincount(ytr[ksi], minlength=C).tolist(),
         "metrics_f1": M["val_macro_f1"], "rec_f1": rec_f1, "fark_f1": rec_f1 - M["val_macro_f1"],
         "metrics_acc": M["val_accuracy"], "rec_acc": rec_acc, "val_eq_valfs_metrik": M["val_macro_f1"] == M["valfs_macro_f1"],
         "sinif_f1": f1_score(y, p, average=None, labels=list(range(C))).tolist(),
         "cm": confusion_matrix(y, p, labels=list(range(C))).tolist(), "p": p}
    for th in ("0.9", "0.8"):
        m = YK[th]
        r[f"f1_yk{th}_cikar"] = float(mf1(y[~m], p[~m]))
        r[f"acc_yk{th}_icinde"] = float((y[m] == p[m]).mean()) if m.any() else None
        r[f"acc_yk{th}_disinda"] = float((y[~m] == p[~m]).mean())
        mk = (mxk >= float(th)) | (mxk_b >= float(th))
        r[f"kshot_yk{th}_n"] = int(mk.sum())
        r[f"acc_kshot_yk{th}_icinde"] = float((y[mk] == p[mk]).mean()) if mk.any() else None
        r[f"acc_kshot_yk{th}_disinda"] = float((y[~mk] == p[~mk]).mean())
        r[f"f1_kshot_yk{th}_cikar"] = float(mf1(y[~mk], p[~mk]))
    # bootstrap (tek kosum)
    B = 2000
    bi = rng.integers(0, len(y), (B, len(y)))
    bs = np.array([mf1(y[b], p[b]) for b in bi])
    r["boot_ci"] = [float(np.quantile(bs, 0.025)), float(np.quantile(bs, 0.975))]
    # yardimci: ayni k-shot havuzuyla TF-IDF+LR (k=32,16) -> yontemden bagimsiz "kolaylik" referansi
    kos.append(r)

# hucre toplami
hucre = collections.defaultdict(list)
for r in kos:
    hucre[(r["yontem"], r["k"])].append(r)
H = []
B = 2000
bi = rng.integers(0, len(val), (B, len(val)))
for (yon, k), rs in sorted(hucre.items(), key=lambda x: (x[0][0], x[0][1])):
    Pm = np.stack([r["p"] for r in rs])
    f = np.array([r["rec_f1"] for r in rs])
    bs = np.array([np.mean([mf1(yva[b], Pm[s][b]) for s in range(len(rs))]) for b in bi])
    cm = np.sum([np.array(r["cm"]) for r in rs], 0)
    tum_dogru = int(((Pm == yva).all(0)).sum())
    h = {"yontem": yon, "k": k, "n": len(rs), "ort": float(f.mean()), "std": float(f.std(ddof=1)) if len(rs) > 1 else None,
         "boot_ci_ornek": [float(np.quantile(bs, 0.025)), float(np.quantile(bs, 0.975))],
         "seed_se": float(f.std(ddof=1) / np.sqrt(len(rs))) if len(rs) > 1 else None,
         "sinif_f1_ort": np.mean([r["sinif_f1"] for r in rs], 0).round(4).tolist(),
         "cm_toplam": cm.tolist(), "tum_seedlerde_dogru_val": tum_dogru,
         "max_rec_fark": float(max(abs(r["fark_f1"]) for r in rs)),
         "val_eq_valfs_hepsi": all(r["val_eq_valfs_metrik"] for r in rs)}
    for th in ("0.9", "0.8"):
        h[f"f1_yk{th}_cikar_ort"] = float(np.mean([r[f"f1_yk{th}_cikar"] for r in rs]))
        a_in = [r[f"acc_yk{th}_icinde"] for r in rs if r[f"acc_yk{th}_icinde"] is not None]
        h[f"acc_yk{th}_icinde_ort"] = float(np.mean(a_in)) if a_in else None
        h[f"acc_yk{th}_disinda_ort"] = float(np.mean([r[f"acc_yk{th}_disinda"] for r in rs]))
        h[f"kshot_yk{th}_n_ort"] = float(np.mean([r[f"kshot_yk{th}_n"] for r in rs]))
        a_in = [r[f"acc_kshot_yk{th}_icinde"] for r in rs if r[f"acc_kshot_yk{th}_icinde"] is not None]
        h[f"acc_kshot_yk{th}_icinde_ort"] = float(np.mean(a_in)) if a_in else None
        h[f"acc_kshot_yk{th}_disinda_ort"] = float(np.mean([r[f"acc_kshot_yk{th}_disinda"] for r in rs]))
        h[f"f1_kshot_yk{th}_cikar_ort"] = float(np.mean([r[f"f1_kshot_yk{th}_cikar"] for r in rs]))
    H.append(h)
out["hucre"] = H

# --- yardimci referans: TF-IDF + dogrusal model, AYNI protokol (bizim train -> bizim val), CPU
yard = {}
vec = TfidfVectorizer(analyzer="word", ngram_range=(1, 2), sublinear_tf=True, min_df=2, lowercase=True, max_features=200000)
Xtr = vec.fit_transform([r["text"] for r in train]); Xva = vec.transform([r["text"] for r in val])
for ad, mdl in (("tfidf_linsvc_tamtrain", LinearSVC(C=1.0)), ("tfidf_lr_tamtrain", LogisticRegression(C=10, max_iter=3000))):
    mdl.fit(Xtr, ytr); pp = mdl.predict(Xva)
    bs = np.array([mf1(yva[b], pp[b]) for b in bi])
    yard[ad] = {"macro_f1": float(f1_score(yva, pp, average="macro")), "acc": float(accuracy_score(yva, pp)),
                "boot_ci": [float(np.quantile(bs, .025)), float(np.quantile(bs, .975))],
                "sinif_f1": f1_score(yva, pp, average=None).round(4).tolist()}
# ilk 256 kelime (kesmeye yakin girdi) ile
vec2 = TfidfVectorizer(analyzer="word", ngram_range=(1, 2), sublinear_tf=True, min_df=2, lowercase=True)
cut = lambda t: " ".join(t.split()[:256])
Xtr2 = vec2.fit_transform([cut(r["text"]) for r in train]); Xva2 = vec2.transform([cut(r["text"]) for r in val])
pp = LinearSVC(C=1.0).fit(Xtr2, ytr).predict(Xva2)
yard["tfidf_linsvc_tamtrain_ilk256kelime"] = {"macro_f1": float(f1_score(yva, pp, average="macro")), "acc": float(accuracy_score(yva, pp))}
# ayni k-shot havuzlari ile TF-IDF+LinearSVC (vektorlestirici yalniz tam train'in sozlugu: yontemden bagimsiz kolaylik olcusu)
for k in (8, 16, 32):
    vals = []
    for r in kos:
        if r["yontem"] == "setfit" and r["k"] == k:
            ks = json.load(open(WS / "runs" / r["run"] / "kshot_ids.json", encoding="utf-8"))
            ksi = np.array([tr_id[i] for i in ks["ids"]])
            pp = LinearSVC(C=1.0).fit(Xtr[ksi], ytr[ksi]).predict(Xva)
            vals.append(float(f1_score(yva, pp, average="macro")))
    yard[f"tfidf_linsvc_k{k}_ayni_havuz"] = {"ort": float(np.mean(vals)), "degerler": [round(v, 4) for v in vals]}
# sizintidan arindirilmis tam-veri referansi: val'e kos>=0.8 (char_tam) olan train belgeleri cikar; val'den YK0.8 cikar
drop = (temsil["char_tam"]["S"] >= 0.8).any(0); keep = ~drop; m8 = YK["0.8"]
pp = LinearSVC(C=1.0).fit(Xtr, ytr).predict(Xva)
yard["tfidf_linsvc_tamtrain_valYKcikar"] = float(mf1(yva[~m8], pp[~m8]))
vec3 = TfidfVectorizer(analyzer="word", ngram_range=(1, 2), sublinear_tf=True, min_df=2, lowercase=True, max_features=200000)
X3 = vec3.fit_transform([train[i]["text"] for i in np.where(keep)[0]]); pp3 = LinearSVC(C=1.0).fit(X3, ytr[keep]).predict(vec3.transform([r["text"] for r in val]))
yard["tfidf_linsvc_train_yakinkopyasiz"] = {"cikarilan_train": int(drop.sum()), "tam_val": float(mf1(yva, pp3)), "val_YKcikar": float(mf1(yva[~m8], pp3[~m8]))}
out["yardimci_referans"] = yard

# kosum ozeti (p dizisi cikar)
out["kosum"] = [{kk: vv for kk, vv in r.items() if kk != "p"} for r in kos]
json.dump(out, open(WS / "sonuclar" / "teshis_k3_ttc_tavan.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# stdout ozeti
print("n_train", len(train), "n_val", len(val), "etiket_esleme_hata", esl_hata)
print("agresif_esit", len(agr_eq), "bas300_esit", len(bas_eq))
for ad in temsil:
    d = out["kosinus_" + ad]
    print(ad, {k: (v["val_n"], v["nn_ayni_etiket"], v["val_ici_cift"]) for k, v in d["esik"].items()},
          "yuzdelik", {k: round(v, 3) for k, v in d["max_kos_yuzdelik"].items()},
          "train_ici", {k: round(v, 3) for k, v in d["train_ici_max_kos_yuzdelik"].items()}, "1nn", round(d["nn1_val_acc_tamtrain"], 4))
print("shingle", out["shingle5_nn"])
print("YK", {k: v["n"] for k, v in out["yakin_kopya_birlesik"].items()})
for h in H:
    print(f"{h['yontem']:6s} k={h['k']:2d} n={h['n']} ort={h['ort']:.4f} std={h['std']} CI={np.round(h['boot_ci_ornek'],4)} "
          f"yk0.8cikar={h['f1_yk0.8_cikar_ort']:.4f} yk0.9cikar={h['f1_yk0.9_cikar_ort']:.4f} "
          f"acc_in/out0.8={h['acc_yk0.8_icinde_ort']}/{h['acc_yk0.8_disinda_ort']:.4f} kshotyk0.8 n={h['kshot_yk0.8_n_ort']} "
          f"in/out={h['acc_kshot_yk0.8_icinde_ort']}/{h['acc_kshot_yk0.8_disinda_ort']:.4f} maxfark={h['max_rec_fark']:.2e} "
          f"valfs={h['val_eq_valfs_hepsi']} sinifF1={h['sinif_f1_ort']} tumdogru={h['tum_seedlerde_dogru_val']}")
print(json.dumps(yard, ensure_ascii=False))
