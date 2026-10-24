#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""k5_test_tablo.py — K5 TEST değerlendirmesi: ana tablo, eşleştirilmiş karşılaştırmalar, duyarlılık (ii), val→test tutarlılığı.

Ön-kayıt: konu.md ÖN-KAYIT madde 4 (test kilidi; test bir kez; test sonucuna göre seçim/ayar/kapsam değişmez),
tarihli ek 2026-10-02 "Karar 2: A" (her test koşumu karşılığı val koşumunu bit-bit üretir) ve tarihli ek 2026-10-02 21:06
duyarlılık (ii) (yakın kopyaları çıkarılmış test alt kümeleri; ikincil; preds'ten, yeniden koşum yok).

Bu betik KARAR VERMEZ. Karar val üzerinde verildi (K4: OffE+TSAT val_fewshot; K5: TTC val, karar-K5-ttc.md sha 1df39c6f…).
Testteki tüm istatistikler TANIMLAYICI / onaylayıcıdır.

Girdiler (yalnız okuma; runs/ altına yazılmaz):
  runs/*_test_<varyant>_<set>_k<k>_s<seed>/{metrics_test.json, metrics.json, preds_test.jsonl, preds_val.jsonl, config.json}
  her test koşumunun metrics_test.json["val_referans"] → referans val koşumunun metrics.json'ı (+ preds_val.jsonl, bilgi)
  sonuclar/yakin_kopya_idleri.json (<set>.test.yk0.8)
  sonuclar/karar-H04.md, sonuclar/karar-K5-ttc.md (referans koşum kimliklerinin çapraz denetimi)

Denetimler (sırayla; herhangi biri başarısız → DUR, rc=2, hiçbir test istatistiği yazılmaz):
  D1 225 koşum = 3 yöntem × 3 set × 5 k × 5 seed; eksik/çift (yöntem,set,k,seed) yok; her birinde metrics_test.json var.
  D2 metrics_test.json val_bitbit == 1.
  D3 val_referans dosyası var; referansın (set,k,seed) ve yöntem adı test koşumuyla aynı; referanslar tekil.
  D4 val_macro_f1, valfs_macro_f1, val_accuracy, valfs_accuracy: metrics_test == referans metrics.json == test koşumunun metrics.json (Python ==).
  D5 H04 OffE/TSAT referansları karar-H04.md'deki 50 koşum; H04 TTC ve SetFit TTC referansları karar-K5-ttc.md'deki 50 koşum.
  D6 preds_test.jsonl'den tam test kümesinde yeniden hesaplanan makro-F1 ve doğruluk metrics_test ile BİREBİR (==);
     test id kümesi ve y etiketleri her set içinde 75 koşumda aynı.
  D7 yakın kopya id'leri test id kümesinin alt kümesi; kalan alt küme boyutları ön-kayıtlı 302 / 3504 / 577.

Metrik: sklearn f1_score(y, p, labels=range(C), average="macro", zero_division=0) — rakip_kos.py metrikler() ile aynı çağrı.
İstatistik: std ddof=1; eşleştirilmiş test scipy.stats.wilcoxon(d, alternative="greater", zero_method="wilcox");
  Holm düzeltmesi 8 testlik aile (2 karşılaştırma × {offe, tsat, ttc, üç set}) üzerinde; eşleştirilmiş bootstrap %95 GA
  (B=10000, rng 20261003; üç set birlikte → set içinde tabakalı).
Val→test: test makro-F1 ile TAM val makro-F1 (test ile aynı dağılım; OffE/TSAT val_fewshot dengeli olduğu için ayrıca verilir);
  hücre (set,yöntem,k) açığı = ort5seed(test) − ort5seed(val); beklenen gürültü = belge düzeyinde bootstrap SE
  (val ve test bağımsız örneklem; B=1000, rng 7), |z| > 2 sayılır.

Kullanım (WS kökü, CPU):
  env/.venv/Scripts/python.exe scripts/k5_test_tablo.py
Çıkış: 0 tamam · 2 denetim başarısız (DUR) · 3 girdi eksik.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "2"

import hashlib
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats
from sklearn.metrics import accuracy_score, f1_score

WS = Path(__file__).resolve().parent.parent
RUNS = WS / "runs"
SON = WS / "sonuclar"

YONTEMLER = {  # kısa ad → varyant adı (runs/ klasör adındaki)
    "setfit_mmpnet": "baseline_setfit_mmpnet",
    "ft_berturk": "baseline_ft_berturk",
    "H04": "H04_setfit_emrecan_h02sec",
}
# Keşifsel ek deneyler (konu.md tarihli ek 2026-10-22: E2 H06a-K5S, E3 H07) K5 ana tablosunun parçası DEĞİLDİR;
# yalnız bu adlandırılmış öneklerle atlanır, başka tanınmayan varyant yine DUR verir.
KESIFSEL_VARYANTLAR = ("H01_setfit_emrecan", "H06a_setfit_emrecan_emsec", "H07_setfit_emrecan_etksiz", "H07R_setfit_emrecan_etkrast")
YONTEM_ETIKET = {"setfit_mmpnet": "SetFit-mmpnet", "ft_berturk": "FT-BERTurk", "H04": "H04 (SetFit-emrecan + k-means)"}
SETLER = ["offe", "tsat", "ttc"]
SET_ETIKET = {"offe": "OffensEval-TR", "tsat": "TSATweets", "ttc": "TTC-3600"}
YK_ANAHTAR = {"offe": "offenseval_tr", "tsat": "tsatweets", "ttc": "ttc3600"}
YK_KALAN_BEKLENEN = {"ttc": 302, "offe": 3504, "tsat": 577}
KS = [2, 4, 8, 16, 32]
SEEDS = [0, 1, 2, 3, 4]
VAL_ANAHTARLAR = ["val_macro_f1", "valfs_macro_f1", "val_accuracy", "valfs_accuracy"]
# kırmızı bayrak eşikleri (notlar/literatur-cipa.md §5; TTC: teshis-k3-ttc-tavan.md + K5 beklenti eki 0.98)
SOTA = {"offe": 0.80, "tsat": 0.70}
TTC_DIKKAT, TTC_KIRMIZI = 0.96, 0.98
TABAN = {"offe": 0.4435, "tsat": 1 / 3, "ttc": 1 / 6}  # OffE çoğunluk baseline makro-F1 (Zampieri 2020); diğerleri şans
# K3 ön-kayıtlı şans kuralı (kuyruk/k3-baseline-r-p01.beklenti.json): k≥4'te tek-biçimli rastgele makro-F1 − 2σ/√3 marjı (0.057)
SANS_K3 = {"offe": 0.4480 - 0.057, "tsat": 0.3238 - 0.057}

AD_RE = re.compile(r"^\d{8}-\d{6}_test_(?P<var>.+)_(?P<set>offe|tsat|ttc)_k(?P<k>\d+)_s(?P<seed>\d+)$")


def dur(msg, rc=2):
    print("DUR: " + msg, file=sys.stderr)
    sys.exit(rc)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def jload(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def preds_oku(p, bolme=None):
    ids, y, t = [], [], []
    with open(p, encoding="utf-8") as f:
        for ln in f:
            if not ln.strip():
                continue
            r = json.loads(ln)
            if bolme is not None and r.get("bolme") != bolme:
                continue
            ids.append(r["id"]); y.append(int(r["y"])); t.append(int(r["tahmin"]))
    return ids, np.array(y), np.array(t)


def mf1(y, p, C):
    return float(f1_score(y, p, labels=list(range(C)), average="macro", zero_division=0))


def hizli_mf1(y, p, C):
    """Bootstrap için hızlı makro-F1 (zero_division=0). Yalnız GA/SE için; bit-bit denetimde sklearn kullanılır."""
    cm = np.bincount(y * C + p, minlength=C * C).reshape(C, C)
    tp = np.diag(cm).astype(float)
    fp = cm.sum(0) - tp
    fn = cm.sum(1) - tp
    den = 2 * tp + fp + fn
    f = np.where(den > 0, 2 * tp / np.where(den > 0, den, 1), 0.0)
    return float(f.mean())


def ece(prob, y, nb=15):
    """analiz_tur1.py / analiz_hata_kirilim.py ile aynı tanım (15 eşit kutu, en-yüksek-güven)."""
    conf = prob.max(1); acc = (prob.argmax(1) == y).astype(float); e = 0.0
    bins = np.linspace(0, 1, nb + 1)
    for i in range(nb):
        m = (conf > bins[i]) & (conf <= bins[i + 1])
        if m.any():
            e += m.mean() * abs(acc[m].mean() - conf[m].mean())
    return e


def olasilik_oku(p):
    with open(p, encoding="utf-8") as f:
        return np.array([json.loads(ln)["olasilik"] for ln in f if ln.strip()], float)


def wilcox_g(d):
    d = np.asarray(d, float)
    if np.all(d == 0):
        return float("nan"), 1.0
    r = stats.wilcoxon(d, alternative="greater", zero_method="wilcox")
    return float(r.statistic), float(r.pvalue)


def wilcox_iki(d):
    d = np.asarray(d, float)
    if np.all(d == 0):
        return 1.0
    return float(stats.wilcoxon(d, alternative="two-sided", zero_method="wilcox").pvalue)


def holm(ps):
    m = len(ps)
    sira = sorted(range(m), key=lambda i: ps[i])
    out = [None] * m
    onceki = 0.0
    for j, i in enumerate(sira):
        v = min(1.0, (m - j) * ps[i])
        onceki = max(onceki, v)
        out[i] = onceki
    return out


def boot_ci(d_gruplar, B=10000, seed=20261003):
    """Eşleştirilmiş farkların ortalaması için bootstrap %95 GA; birden çok grup → grup içinde tabakalı."""
    rng = np.random.default_rng(seed)
    gr = [np.asarray(g, float) for g in d_gruplar]
    n_top = sum(len(g) for g in gr)
    ort = np.zeros(B)
    for g in gr:
        idx = rng.integers(0, len(g), size=(B, len(g)))
        ort += g[idx].sum(1)
    ort /= n_top
    return [float(np.percentile(ort, 2.5)), float(np.percentile(ort, 97.5))]


def r4(x):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else round(float(x), 4)


def kosum_karar_idleri(md):
    return set(re.findall(r"\d{8}-\d{6}_[A-Za-z0-9_]+?_s\d", (SON / md).read_text(encoding="utf-8")))


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass
    # ───────────── D1: keşif ─────────────
    kos = {}
    for d in sorted(RUNS.iterdir()):
        if not d.is_dir() or "_test_" not in d.name:
            continue
        m = AD_RE.match(d.name)
        if not m:
            dur(f"tanınmayan test koşum adı: {d.name}")
        var = m["var"]
        if var in KESIFSEL_VARYANTLAR:
            continue
        yk = [kk for kk, vv in YONTEMLER.items() if vv == var]
        if not yk:
            dur(f"beklenmeyen varyant: {d.name}")
        anahtar = (yk[0], m["set"], int(m["k"]), int(m["seed"]))
        if anahtar in kos:
            dur(f"çift koşum {anahtar}: {kos[anahtar].name} ve {d.name}")
        kos[anahtar] = d
    beklenen = {(y, s, k, sd) for y in YONTEMLER for s in SETLER for k in KS for sd in SEEDS}
    if set(kos) != beklenen:
        dur(f"eksik {sorted(beklenen - set(kos))[:5]} / fazla {sorted(set(kos) - beklenen)[:5]}")
    print(f"D1 GEÇTİ: {len(kos)} test koşumu, (yöntem,set,k,seed) tekil ve tam.")

    # ───────────── D2–D5: val bit-bit ─────────────
    h04_ref = kosum_karar_idleri("karar-H04.md")
    k5_ref = kosum_karar_idleri("karar-K5-ttc.md")
    refler, val_kayit = {}, {}
    for a, d in sorted(kos.items()):
        y, s, k, sd = a
        mt_p = d / "metrics_test.json"
        if not mt_p.exists():
            dur(f"metrics_test.json yok: {d.name}")
        mt = jload(mt_p)
        if mt.get("val_bitbit") != 1:
            dur(f"val_bitbit != 1: {d.name}")
        ref_p = Path(mt["val_referans"])
        if not ref_p.exists():
            dur(f"val_referans yok: {d.name} → {ref_p}")
        ref_dir = ref_p.parent
        rm = re.match(r"^\d{8}-\d{6}_(?P<var>.+)_(?P<set>offe|tsat|ttc)_k(?P<k>\d+)_s(?P<seed>\d+)$", ref_dir.name)
        if not rm or rm["var"] != YONTEMLER[y] or rm["set"] != s or int(rm["k"]) != k or int(rm["seed"]) != sd:
            dur(f"referans adı uyumsuz: {d.name} → {ref_dir.name}")
        rmet = jload(ref_p)
        kendi = jload(d / "metrics.json")
        for kk in ("k", "seed"):
            if str(rmet.get(kk)) != str(a[2] if kk == "k" else a[3]):
                dur(f"referans metrics {kk} uyumsuz: {d.name}")
        for kk in VAL_ANAHTARLAR:
            if not (mt[kk] == rmet[kk] == kendi[kk]):
                dur(f"val bit-bit değil ({kk}): {d.name} test={mt[kk]!r} ref={rmet[kk]!r} kendi={kendi[kk]!r}")
        if ref_dir.name in refler.values():
            dur(f"referans iki kez kullanılmış: {ref_dir.name}")
        refler[a] = ref_dir.name
        if y == "H04" and s in ("offe", "tsat") and ref_dir.name not in h04_ref:
            dur(f"H04 referansı karar-H04.md'de yok: {ref_dir.name}")
        if s == "ttc" and y in ("H04", "setfit_mmpnet") and ref_dir.name not in k5_ref:
            dur(f"TTC referansı karar-K5-ttc.md'de yok: {ref_dir.name}")
        val_kayit[a] = {kk: rmet[kk] for kk in VAL_ANAHTARLAR}
        val_kayit[a]["ref_dir"] = ref_dir
    print("D2–D5 GEÇTİ: 225/225 val_bitbit=1; val/valfs makro-F1 + doğruluk test = referans = kendi metrics.json (==); "
          "referanslar tekil, karar dosyalarıyla uyumlu.")

    # ───────────── D6: test yeniden hesap ─────────────
    test = {}
    set_idler, set_y, set_C = {}, {}, {}
    bilgi_preds_val_ayni = 0
    for a, d in sorted(kos.items()):
        y, s, k, sd = a
        mt = jload(d / "metrics_test.json")
        C = len(mt["test_karisiklik"])
        ids, yy, tt = preds_oku(d / "preds_test.jsonl")
        if len(set(ids)) != len(ids):
            dur(f"preds_test id çift: {d.name}")
        if s not in set_idler:
            set_idler[s], set_y[s], set_C[s] = ids, yy, C
        else:
            if ids != set_idler[s] or not np.array_equal(yy, set_y[s]) or C != set_C[s]:
                dur(f"test id/y/C seti uyumsuz: {d.name}")
        f = mf1(yy, tt, C)
        acc = float(accuracy_score(yy, tt))
        if f != mt["test_macro_f1"] or acc != mt["test_accuracy"]:
            dur(f"test yeniden hesap birebir değil: {d.name} f1 {f!r} vs {mt['test_macro_f1']!r}; acc {acc!r} vs {mt['test_accuracy']!r}")
        if "n_test" in mt and int(mt["n_test"]) != len(ids):
            dur(f"n_test uyumsuz: {d.name}")
        # bilgi: preds_val tahminleri referansla aynı mı (karar şartı değil)
        _, _, tv = preds_oku(d / "preds_val.jsonl", "val")
        _, _, rv = preds_oku(val_kayit[a]["ref_dir"] / "preds_val.jsonl", "val")
        bilgi_preds_val_ayni += int(np.array_equal(tv, rv))
        enbuyuk_pay = float(np.bincount(tt, minlength=C).max() / len(tt))
        test[a] = {"f1": f, "acc": acc, "tahmin": tt, "cokus": enbuyuk_pay > 0.90, "enbuyuk_pay": enbuyuk_pay,
                   "ece": float(ece(olasilik_oku(d / "preds_test.jsonl"), yy)),
                   "sinif_f1": [float(x) for x in f1_score(yy, tt, labels=list(range(C)), average=None, zero_division=0)]}
    print(f"D6 GEÇTİ: 225/225 tam test makro-F1 ve doğruluk preds_test.jsonl'den birebir (==); "
          f"test boyutları {{{', '.join(f'{s}: {len(set_idler[s])}' for s in SETLER)}}}. "
          f"Bilgi: preds_val 'val' tahminleri referansla aynı {bilgi_preds_val_ayni}/225.")

    # ───────────── D7: yakın kopya alt kümeleri ─────────────
    ykj = jload(SON / "yakin_kopya_idleri.json")
    maske = {}
    for s in SETLER:
        yk = set(ykj[YK_ANAHTAR[s]]["test"]["yk0.8"])
        ids = set_idler[s]
        if not yk <= set(ids):
            dur(f"yakın kopya id'leri test kümesinde değil: {s}")
        m = np.array([i not in yk for i in ids])
        if int(m.sum()) != YK_KALAN_BEKLENEN[s]:
            dur(f"alt küme boyutu {s}: {int(m.sum())} != {YK_KALAN_BEKLENEN[s]}")
        maske[s] = m
    for a in test:
        s = a[1]
        mm = maske[s]
        test[a]["f1_yk"] = mf1(set_y[s][mm], test[a]["tahmin"][mm], set_C[s])
        test[a]["acc_yk"] = float(accuracy_score(set_y[s][mm], test[a]["tahmin"][mm]))
    print("D7 GEÇTİ: yakın kopya alt kümeleri 302 / 3504 / 577 (ttc / offe / tsat).")
    # tanımlayıcı: çıkarılan yakın kopyalarda ve kalan belgelerde doğruluk (beş k × beş seed ortalaması; karara girmez)
    yk_dogruluk = {}
    for s in SETLER:
        for y in YONTEMLER:
            cik = [float((test[(y, s, k, sd)]["tahmin"][~maske[s]] == set_y[s][~maske[s]]).mean()) for k in KS for sd in SEEDS]
            kal = [float((test[(y, s, k, sd)]["tahmin"][maske[s]] == set_y[s][maske[s]]).mean()) for k in KS for sd in SEEDS]
            yk_dogruluk[f"{s}/{y}"] = dict(n_cikarilan=int((~maske[s]).sum()), dogruluk_cikarilan=float(np.mean(cik)),
                                           dogruluk_kalan=float(np.mean(kal)))

    # ───────────── Ana tablo ─────────────
    def hucre(metr, y, s, k):
        return np.array([test[(y, s, k, sd)][metr] for sd in SEEDS])

    ana_satir = []
    for s in SETLER:
        for y in YONTEMLER:
            for k in KS:
                f = hucre("f1", y, s, k); ac = hucre("acc", y, s, k); fy = hucre("f1_yk", y, s, k)
                ana_satir.append(dict(set=s, k=str(k), yontem=y, n=5, test_f1_ort=f.mean(), test_f1_std=f.std(ddof=1),
                                      test_ece_ort=hucre("ece", y, s, k).mean(),
                                      test_acc_ort=ac.mean(), test_acc_std=ac.std(ddof=1),
                                      test_f1_ykc_ort=fy.mean(), test_f1_ykc_std=fy.std(ddof=1),
                                      cokus=int(sum(test[(y, s, k, sd)]["cokus"] for sd in SEEDS))))
            # beş k ortalaması: seed başına 5k ort → 5 değer
            f5 = np.array([np.mean([test[(y, s, k, sd)]["f1"] for k in KS]) for sd in SEEDS])
            a5 = np.array([np.mean([test[(y, s, k, sd)]["acc"] for k in KS]) for sd in SEEDS])
            y5 = np.array([np.mean([test[(y, s, k, sd)]["f1_yk"] for k in KS]) for sd in SEEDS])
            ana_satir.append(dict(set=s, k="ort5k", yontem=y, n=25, test_f1_ort=f5.mean(), test_f1_std=f5.std(ddof=1),
                                  test_ece_ort=float(np.mean([test[(y, s, k, sd)]["ece"] for k in KS for sd in SEEDS])),
                                  test_acc_ort=a5.mean(), test_acc_std=a5.std(ddof=1),
                                  test_f1_ykc_ort=y5.mean(), test_f1_ykc_std=y5.std(ddof=1),
                                  cokus=int(sum(test[(y, s, k, sd)]["cokus"] for k in KS for sd in SEEDS))))
    for y in YONTEMLER:
        f3 = np.array([np.mean([test[(y, s, k, sd)]["f1"] for s in SETLER for k in KS]) for sd in SEEDS])
        a3 = np.array([np.mean([test[(y, s, k, sd)]["acc"] for s in SETLER for k in KS]) for sd in SEEDS])
        y3 = np.array([np.mean([test[(y, s, k, sd)]["f1_yk"] for s in SETLER for k in KS]) for sd in SEEDS])
        ana_satir.append(dict(set="uc_set", k="ort5k", yontem=y, n=75, test_f1_ort=f3.mean(), test_f1_std=f3.std(ddof=1),
                              test_ece_ort=float(np.mean([test[(y, s, k, sd)]["ece"] for s in SETLER for k in KS for sd in SEEDS])),
                              test_acc_ort=a3.mean(), test_acc_std=a3.std(ddof=1),
                              test_f1_ykc_ort=y3.mean(), test_f1_ykc_std=y3.std(ddof=1),
                              cokus=int(sum(test[(y, s, k, sd)]["cokus"] for s in SETLER for k in KS for sd in SEEDS))))
    # std notu: ort5k/uc_set std'si seed başına (k[,set]) ortalamasının seed'ler arası std'sidir (n_seed=5).

    # ───────────── Eşleştirilmiş karşılaştırmalar ─────────────
    def d_vek(metr, ref, s):
        return np.array([test[("H04", s, k, sd)][metr] - test[(ref, s, k, sd)][metr] for k in KS for sd in SEEDS])

    def karsilastir(metr):
        sat = []
        for ref in ("setfit_mmpnet", "ft_berturk"):
            for kap in SETLER + ["uc_set"]:
                setler = SETLER if kap == "uc_set" else [kap]
                gr = [d_vek(metr, ref, s) for s in setler]
                d = np.concatenate(gr)
                W, p = wilcox_g(d)
                sat.append(dict(karsilastirma=f"H04 vs {ref}", kapsam=kap, n=len(d), delta=float(d.mean()),
                                ci95=boot_ci(gr), d_pos=int((d > 0).sum()), d_neg=int((d < 0).sum()), d_sifir=int((d == 0).sum()),
                                W=W, p=p, p_iki_yonlu=wilcox_iki(d)))
        hp = holm([r["p"] for r in sat])
        for r, h in zip(sat, hp):
            r["p_holm"] = h
        return sat

    kars_ana = karsilastir("f1")
    kars_yk = karsilastir("f1_yk")
    kars_acc = karsilastir("acc")

    # hücre düzeyi Δ (tanımlayıcı)
    hucre_delta = []
    for s in SETLER:
        for k in KS:
            for ref in ("setfit_mmpnet", "ft_berturk"):
                dd = np.array([test[("H04", s, k, sd)]["f1"] - test[(ref, s, k, sd)]["f1"] for sd in SEEDS])
                dy = np.array([test[("H04", s, k, sd)]["f1_yk"] - test[(ref, s, k, sd)]["f1_yk"] for sd in SEEDS])
                hucre_delta.append(dict(set=s, k=k, ref=ref, delta=float(dd.mean()), d_pos=int((dd > 0).sum()),
                                        delta_ykc=float(dy.mean())))

    # ───────────── Val → test ─────────────
    rng = np.random.default_rng(7)
    val_preds = {}
    for a in kos:
        ids, yy, tv = preds_oku(kos[a] / "preds_val.jsonl", "val")
        val_preds[a] = (ids, yy, tv)
    vt_satir = []
    for s in SETLER:
        C = set_C[s]
        ids_v, yv, _ = val_preds[("H04", s, 2, 0)]
        for a in val_preds:
            if a[1] == s and (val_preds[a][0] != ids_v or not np.array_equal(val_preds[a][1], yv)):
                dur(f"val id/y uyumsuz: {kos[a].name}")
        # val tam makro-F1 preds'ten = metrics (bilgi denetimi)
        for a in val_preds:
            if a[1] == s and mf1(yv, val_preds[a][2], C) != val_kayit[a]["val_macro_f1"]:
                dur(f"val makro-F1 preds'ten birebir değil: {kos[a].name}")
        nv, nt = len(yv), len(set_y[s])
        Bv = rng.integers(0, nv, size=(1000, nv)); Bt = rng.integers(0, nt, size=(1000, nt))
        for y in YONTEMLER:
            for k in KS:
                tv5 = [val_preds[(y, s, k, sd)][2] for sd in SEEDS]
                tt5 = [test[(y, s, k, sd)]["tahmin"] for sd in SEEDS]
                bv = np.array([np.mean([hizli_mf1(yv[b], t[b], C) for t in tv5]) for b in Bv])
                bt = np.array([np.mean([hizli_mf1(set_y[s][b], t[b], C) for t in tt5]) for b in Bt])
                v = np.mean([val_kayit[(y, s, k, sd)]["val_macro_f1"] for sd in SEEDS])
                vfs = np.mean([val_kayit[(y, s, k, sd)]["valfs_macro_f1"] for sd in SEEDS])
                t = np.mean([test[(y, s, k, sd)]["f1"] for sd in SEEDS])
                se = float(math.sqrt(bv.std(ddof=1) ** 2 + bt.std(ddof=1) ** 2))
                gaps = np.array([test[(y, s, k, sd)]["f1"] - val_kayit[(y, s, k, sd)]["val_macro_f1"] for sd in SEEDS])
                vt_satir.append(dict(set=s, yontem=y, k=k, val_f1=v, valfs_f1=vfs, test_f1=t, acik=t - v,
                                     se_belge=se, z=(t - v) / se if se > 0 else float("nan"),
                                     test_gt_val_seed=int((gaps > 0).sum())))
    # set × yöntem beş k ortalamaları, sıralamalar, Δ val vs test
    vt_ozet = {}
    for s in SETLER:
        o = {}
        for y in YONTEMLER:
            rows = [r for r in vt_satir if r["set"] == s and r["yontem"] == y]
            o[y] = dict(val5=float(np.mean([r["val_f1"] for r in rows])), valfs5=float(np.mean([r["valfs_f1"] for r in rows])),
                        test5=float(np.mean([r["test_f1"] for r in rows])))
            o[y]["acik5"] = o[y]["test5"] - o[y]["val5"]
        sir = lambda key: sorted(YONTEMLER, key=lambda y: -o[y][key])
        dval = {ref: dict(
            valfs=o["H04"]["valfs5"] - o[ref]["valfs5"], val=o["H04"]["val5"] - o[ref]["val5"], test=o["H04"]["test5"] - o[ref]["test5"])
            for ref in ("setfit_mmpnet", "ft_berturk")}
        # seed-eşleşik Δ'lar val'de ve testte: korelasyon + aynı işaret oranı (25 (k,seed))
        es = {}
        for ref in ("setfit_mmpnet", "ft_berturk"):
            dv = np.array([val_kayit[("H04", s, k, sd)]["val_macro_f1"] - val_kayit[(ref, s, k, sd)]["val_macro_f1"] for k in KS for sd in SEEDS])
            dfs = np.array([val_kayit[("H04", s, k, sd)]["valfs_macro_f1"] - val_kayit[(ref, s, k, sd)]["valfs_macro_f1"] for k in KS for sd in SEEDS])
            dt = d_vek("f1", ref, s)
            es[ref] = dict(spearman_val_test=float(stats.spearmanr(dv, dt).statistic),
                           ayni_isaret_val_test=int((np.sign(dv) == np.sign(dt)).sum()),
                           spearman_valfs_test=float(stats.spearmanr(dfs, dt).statistic))
        vt_ozet[s] = dict(yontem=o, sira_valfs=sir("valfs5"), sira_val=sir("val5"), sira_test=sir("test5"),
                          delta=dval, eslesik=es)

    # set düzeyi (beş k ortalaması) val→test açığı ve "Δ korunuyor mu": belge düzeyinde ortak bootstrap
    # (val ve test belgeleri ayrı yeniden örneklenir; aynı yeniden örnek tüm yöntem/k/seed koşumlarına uygulanır → Δ_test − Δ_val için doğru eşleşme)
    rng2 = np.random.default_rng(11)
    vt_set = {}
    for s in SETLER:
        C = set_C[s]
        yv = val_preds[("H04", s, 2, 0)][1]; yt = set_y[s]
        Bv = rng2.integers(0, len(yv), size=(1000, len(yv))); Bt = rng2.integers(0, len(yt), size=(1000, len(yt)))
        bv = {y: np.array([np.mean([hizli_mf1(yv[b], val_preds[(y, s, k, sd)][2][b], C) for k in KS for sd in SEEDS]) for b in Bv]) for y in YONTEMLER}
        bt = {y: np.array([np.mean([hizli_mf1(yt[b], test[(y, s, k, sd)]["tahmin"][b], C) for k in KS for sd in SEEDS]) for b in Bt]) for y in YONTEMLER}
        o = vt_ozet[s]["yontem"]
        d = {}
        for y in YONTEMLER:
            se = float(math.sqrt(bv[y].std(ddof=1) ** 2 + bt[y].std(ddof=1) ** 2))
            d[y] = dict(acik5=o[y]["acik5"], se=se, z=o[y]["acik5"] / se)
        for ref in ("setfit_mmpnet", "ft_berturk"):
            dd = (o["H04"]["test5"] - o[ref]["test5"]) - (o["H04"]["val5"] - o[ref]["val5"])
            se = float(math.sqrt((bv["H04"] - bv[ref]).std(ddof=1) ** 2 + (bt["H04"] - bt[ref]).std(ddof=1) ** 2))
            dt_b = bt["H04"] - bt[ref]
            d[f"delta_test_eksi_val_vs_{ref}"] = dict(deger=dd, se=se, z=dd / se,
                                                      delta_test_ci95_belge=[float(np.percentile(dt_b, 2.5)), float(np.percentile(dt_b, 97.5))])
        vt_set[s] = d

    # ───────────── Kırmızı bayraklar ─────────────
    bayrak = []
    for r in ana_satir:
        if r["k"] == "ort5k":
            continue
        s, f = r["set"], r["test_f1_ort"]
        if s in SOTA and f >= SOTA[s]:
            bayrak.append(dict(tur="KIRMIZI", kural=f"{s} hücre ort ≥ SOTA {SOTA[s]}", hucre=f"{r['yontem']} {s} k={r['k']}", deger=f))
        if s == "ttc" and f >= TTC_KIRMIZI:
            bayrak.append(dict(tur="KIRMIZI", kural=f"ttc hücre ort ≥ {TTC_KIRMIZI}", hucre=f"{r['yontem']} ttc k={r['k']}", deger=f))
        elif s == "ttc" and f >= TTC_DIKKAT:
            bayrak.append(dict(tur="DİKKAT", kural=f"ttc hücre ort ≥ {TTC_DIKKAT} (aynı-protokol tam-veri TF-IDF+SVM 0.962)",
                               hucre=f"{r['yontem']} ttc k={r['k']}", deger=f))
        vt = next(x for x in vt_satir if x["set"] == s and x["yontem"] == r["yontem"] and str(x["k"]) == r["k"])
        if s in SANS_K3 and int(r["k"]) >= 4 and f < SANS_K3[s]:
            bayrak.append(dict(tur="KIRMIZI", kural=f"{s} k≥4 hücre ort < K3 ön-kayıtlı şans−marj {SANS_K3[s]:.4f}",
                               hucre=f"{r['yontem']} {s} k={r['k']}", deger=f, val=vt["val_f1"]))
        elif f <= TABAN[s]:
            bayrak.append(dict(tur="TABAN-BİLGİ", kural=f"{s} hücre ort ≤ çoğunluk/şans tabanı {TABAN[s]:.4f} "
                               "(K3 ön-kayıtlı kurala göre ihlal değil: k=2 muaf, k≥4 eşiği şans−marj; val'de aynı düzey → yeni değil)",
                               hucre=f"{r['yontem']} {s} k={r['k']}", deger=f, val=vt["val_f1"]))
    tek_kosum_sota = [dict(kosum=kos[a].name, f1=test[a]["f1"]) for a in test
                      if (a[1] in SOTA and test[a]["f1"] >= SOTA[a[1]]) or (a[1] == "ttc" and test[a]["f1"] >= TTC_KIRMIZI)]
    z_buyuk = [r for r in vt_satir if abs(r["z"]) > 2]
    pos_acik = sum(1 for r in vt_satir if r["acik"] > 0)
    p_isaret = float(stats.binomtest(pos_acik, len(vt_satir), 0.5, alternative="greater").pvalue)
    # test > val sistematik mi: set × yöntem bazında 25 seed-açığı üzerinden iki yönlü Wilcoxon
    sist = {}
    for s in SETLER:
        for y in YONTEMLER:
            g = np.array([test[(y, s, k, sd)]["f1"] - val_kayit[(y, s, k, sd)]["val_macro_f1"] for k in KS for sd in SEEDS])
            sist[f"{s}/{y}"] = dict(ort_acik=float(g.mean()), test_gt_val=int((g > 0).sum()), p_iki=wilcox_iki(g))
    # sıralama ters dönmesi
    ters = [s for s in SETLER if vt_ozet[s]["sira_val"] != vt_ozet[s]["sira_test"]]
    ters_fs = [s for s in SETLER if vt_ozet[s]["sira_valfs"] != vt_ozet[s]["sira_test"]]
    # literatür yön kuralı: k≤8'de FT, SetFit'i > +10 puan geçerse ya da |SetFit−FT| > 30 → teşhis (literatur-cipa §5)
    yon_ihlal = []
    for s in SETLER:
        for k in KS:
            sf = np.mean([test[("setfit_mmpnet", s, k, sd)]["f1"] for sd in SEEDS])
            ft = np.mean([test[("ft_berturk", s, k, sd)]["f1"] for sd in SEEDS])
            if (k <= 8 and ft - sf > 0.10) or abs(sf - ft) > 0.30:
                yon_ihlal.append(dict(set=s, k=k, setfit=sf, ft=ft, fark=sf - ft))

    # ───────────── Yaz ─────────────
    def yaz_csv(p, satirlar, alanlar):
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(",".join(alanlar) + "\n")
            for r in satirlar:
                vals = []
                for a in alanlar:
                    v = r.get(a)
                    if isinstance(v, float):
                        v = f"{v:.6f}"
                    elif isinstance(v, list):
                        v = '"' + json.dumps([round(x, 6) for x in v]) + '"'
                    vals.append("" if v is None else str(v))
                f.write(",".join(vals) + "\n")

    for r in ana_satir:
        r["latex"] = f"{100 * r['test_f1_ort']:.1f} $\\pm$ {100 * r['test_f1_std']:.1f}"
    yaz_csv(SON / "k5_test_ana_tablo.csv", ana_satir,
            ["set", "k", "yontem", "n", "test_f1_ort", "test_f1_std", "test_acc_ort", "test_acc_std", "test_ece_ort", "cokus", "latex"])
    duy = []
    for r in ana_satir:
        duy.append(dict(set=r["set"], k=r["k"], yontem=r["yontem"], n=r["n"], test_f1_tam_ort=r["test_f1_ort"],
                        test_f1_tam_std=r["test_f1_std"], test_f1_ykc_ort=r["test_f1_ykc_ort"], test_f1_ykc_std=r["test_f1_ykc_std"],
                        fark_ykc_eksi_tam=r["test_f1_ykc_ort"] - r["test_f1_ort"]))
    yaz_csv(SON / "k5_test_duyarlilik.csv", duy,
            ["set", "k", "yontem", "n", "test_f1_tam_ort", "test_f1_tam_std", "test_f1_ykc_ort", "test_f1_ykc_std", "fark_ykc_eksi_tam"])
    kars_csv = []
    for et, L in (("tam_test_f1", kars_ana), ("ykc_test_f1", kars_yk), ("tam_test_acc", kars_acc)):
        for r in L:
            kars_csv.append(dict(olcu=et, **{kk: r[kk] for kk in ("karsilastirma", "kapsam", "n", "delta", "ci95", "d_pos", "d_neg",
                                                                  "d_sifir", "W", "p", "p_holm", "p_iki_yonlu")}))
    yaz_csv(SON / "k5_test_karsilastirma.csv", kars_csv,
            ["olcu", "karsilastirma", "kapsam", "n", "delta", "ci95", "d_pos", "d_neg", "d_sifir", "W", "p", "p_holm", "p_iki_yonlu"])
    yaz_csv(SON / "k5_val_test_tutarlilik.csv", vt_satir,
            ["set", "yontem", "k", "valfs_f1", "val_f1", "test_f1", "acik", "se_belge", "z", "test_gt_val_seed"])

    # LaTeX tablo parçası (makale ana tablosu; booktabs)
    L = ["% k5_test_tablo.py tarafından üretildi — test makro-F1 (×100), ort ± std, n=5 seed; ort5k: seed başına beş k ortalamasının ort ± std'si",
         "\\begin{tabular}{llrrrrrr}", "\\toprule",
         "Set & Yöntem & $k{=}2$ & $k{=}4$ & $k{=}8$ & $k{=}16$ & $k{=}32$ & Ort. \\\\", "\\midrule"]
    for s in SETLER:
        for i, y in enumerate(YONTEMLER):
            hs = [next(r for r in ana_satir if r["set"] == s and r["yontem"] == y and r["k"] == str(k))["latex"] for k in KS]
            o5 = next(r for r in ana_satir if r["set"] == s and r["yontem"] == y and r["k"] == "ort5k")["latex"]
            L.append(f"{SET_ETIKET[s] if i == 0 else ''} & {YONTEM_ETIKET[y]} & " + " & ".join(hs) + f" & {o5} \\\\")
        L.append("\\midrule" if s != SETLER[-1] else "\\bottomrule")
    L.append("\\end{tabular}")
    (SON / "k5_test_ana_tablo.tex").write_text("\n".join(L) + "\n", encoding="utf-8")

    ozet = dict(
        uretildi="scripts/k5_test_tablo.py", betik_sha256=sha256(Path(__file__)),
        girdi_sha256={"yakin_kopya_idleri.json": sha256(SON / "yakin_kopya_idleri.json"),
                      "karar-K5-ttc.md": sha256(SON / "karar-K5-ttc.md"), "karar-H04.md": sha256(SON / "karar-H04.md"),
                      "test-kilidi.json": sha256(SON / "test-kilidi.json")},
        denetim=dict(kosum=len(kos), val_bitbit=225, val_esit=225, test_yeniden_hesap_birebir=225,
                     preds_val_tahmin_ayni_bilgi=bilgi_preds_val_ayni, test_n={s: len(set_idler[s]) for s in SETLER},
                     ykc_n={s: int(maske[s].sum()) for s in SETLER}),
        ana_tablo=[{kk: (r4(v) if isinstance(v, float) else v) for kk, v in r.items() if kk != "latex"} for r in ana_satir],
        karsilastirma_tam=[{kk: (r4(v) if isinstance(v, float) else ([r4(x) for x in v] if isinstance(v, list) else v)) for kk, v in r.items()} for r in kars_ana],
        karsilastirma_ykc=[{kk: (r4(v) if isinstance(v, float) else ([r4(x) for x in v] if isinstance(v, list) else v)) for kk, v in r.items()} for r in kars_yk],
        karsilastirma_acc=[{kk: (r4(v) if isinstance(v, float) else ([r4(x) for x in v] if isinstance(v, list) else v)) for kk, v in r.items()} for r in kars_acc],
        holm_ailesi="8 test: {H04 vs setfit_mmpnet, H04 vs ft_berturk} × {offe, tsat, ttc, uc_set}; ölçü başına ayrı aile",
        hucre_delta=[{kk: (r4(v) if isinstance(v, float) else v) for kk, v in r.items()} for r in hucre_delta],
        val_test=dict(hucre=[{kk: (r4(v) if isinstance(v, float) else v) for kk, v in r.items()} for r in vt_satir],
                      set_ozet=vt_ozet, z_gt2=len(z_buyuk), z_gt2_hucreler=[f"{r['yontem']} {r['set']} k={r['k']} z={r['z']:.2f}" for r in z_buyuk],
                      pozitif_acik_hucre=pos_acik, hucre_sayisi=len(vt_satir), isaret_testi_p_test_gt_val=p_isaret,
                      sistematik=sist, sistematik_not="seed düzeyi Wilcoxon anti-konservatif (tüm seed'ler aynı val ve test belgelerini paylaşır); doğru gürültü modeli belge bootstrap'ı (set_duzeyi_bootstrap)",
                      set_duzeyi_bootstrap=vt_set, sira_ters_val=ters, sira_ters_valfs=ters_fs,
                      ttc_kosum_max=max(test[a]["f1"] for a in test if a[1] == "ttc")),
        kirmizi_bayrak=bayrak, tek_kosum_sota_asimi=tek_kosum_sota, literatur_yon_ihlali=yon_ihlal,
        cokus_sayilari={f"{y}/{s}": int(sum(test[(y, s, k, sd)]["cokus"] for k in KS for sd in SEEDS)) for y in YONTEMLER for s in SETLER},
        cokus_tanimi="test tahminlerinin > %90'ı tek sınıf (tahlil-tur2 tanımı)",
        yk_cikarilan_dogruluk=yk_dogruluk,
    )

    def _j(o):
        if isinstance(o, dict):
            return {k: _j(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [_j(v) for v in o]
        if isinstance(o, (np.floating, float)):
            return None if math.isnan(float(o)) else round(float(o), 6)
        if isinstance(o, np.integer):
            return int(o)
        return o

    with open(SON / "k5_test_ozet.json", "w", encoding="utf-8") as f:
        json.dump(_j(ozet), f, ensure_ascii=False, indent=1)

    # konsol özeti
    print("\n=== ANA TABLO (test makro-F1, ort±std) ===")
    for s in SETLER + ["uc_set"]:
        for y in YONTEMLER:
            rows = [r for r in ana_satir if r["set"] == s and r["yontem"] == y]
            print(f"{s:6s} {y:14s} " + "  ".join(f"k{r['k']}:{r['test_f1_ort']:.4f}±{r['test_f1_std']:.4f}" for r in rows)
                  + f"  | ykc ort5k {rows[-1]['test_f1_ykc_ort']:.4f}  acc5k {rows[-1]['test_acc_ort']:.4f}  ECE5k {rows[-1]['test_ece_ort']:.4f}  çöküş {rows[-1]['cokus']}")
    for et, Lk in (("TAM", kars_ana), ("YKC", kars_yk), ("ACC", kars_acc)):
        print(f"\n=== KARŞILAŞTIRMA {et} ===")
        for r in Lk:
            print(f"{r['karsilastirma']:24s} {r['kapsam']:7s} n={r['n']} Δ={r['delta']:+.4f} GA[{r['ci95'][0]:+.4f},{r['ci95'][1]:+.4f}] "
                  f"{r['d_pos']}/{r['d_neg']}/{r['d_sifir']} W={r['W']} p={r['p']:.3g} holm={r['p_holm']:.3g} p2={r['p_iki_yonlu']:.3g}")
    print("\n=== HÜCRE Δ ===")
    for r in hucre_delta:
        print(f"{r['set']} k{r['k']} vs {r['ref']}: Δ={r['delta']:+.4f} ({r['d_pos']}/5) ykc Δ={r['delta_ykc']:+.4f}")
    print("\n=== VAL→TEST ===")
    print(json.dumps(_j(vt_ozet), ensure_ascii=False, indent=1))
    for r in vt_satir:
        print(f"{r['set']} {r['yontem']:14s} k{r['k']:<2d} valfs {r['valfs_f1']:.4f} val {r['val_f1']:.4f} test {r['test_f1']:.4f} "
              f"açık {r['acik']:+.4f} se {r['se_belge']:.4f} z {r['z']:+.2f} t>v {r['test_gt_val_seed']}/5")
    print("sistematik:", json.dumps(_j(sist), ensure_ascii=False))
    print(f"pozitif açık hücre {pos_acik}/{len(vt_satir)} (işaret p={p_isaret:.3g}); |z|>2: {len(z_buyuk)}; sıra ters (val/valfs): {ters}/{ters_fs}")
    print("set düzeyi bootstrap:", json.dumps(_j(vt_set), ensure_ascii=False, indent=1))
    print("yk doğruluk:", json.dumps(_j(yk_dogruluk), ensure_ascii=False))
    print("ttc koşum max:", max(test[a]["f1"] for a in test if a[1] == "ttc"))
    print("bayraklar:", json.dumps(_j(bayrak), ensure_ascii=False))
    print("tek koşum SOTA:", tek_kosum_sota)
    print("literatür yön ihlali:", json.dumps(_j(yon_ihlal), ensure_ascii=False))
    print("çöküş:", ozet["cokus_sayilari"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
