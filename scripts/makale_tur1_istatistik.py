#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
makale_tur1_istatistik.py — (makale için sonradan eklendi, 2026-10-04, hakem tur-1; AÇIKLAYICI / DUYARLILIK analizleri)

Hakem tur-1 (makale_workspace/setfit-turkce-govde-secim/notes/review.md) maddeleri için mevcut test koşumlarından CPU hesapları.
Model ÇALIŞTIRMAZ, teste YENİ tahmin üretmez; runs/ ve sonuclar/ salt-okunur, mevcut hiçbir dosya değiştirilmez.
Bu analizlerin hiçbiri ön-kayıtlı değildir; karar (karar.md, A — GEÇTİ) değişmez.

Girdi: sonuclar/makale/test_kosum.csv (225 koşum; kosum_id → runs/<id>/preds_test.jsonl),
       sonuclar/yakin_kopya_idleri.json, sonuclar/tur2_kosum.csv, sonuclar/tur2_ozet.json, sonuclar/hata-kirilim-kazanan.csv,
       env/requirements.lock, rakip/KURULUM.md, data/data_manifest.md, data/splits/*.json, varyantlar/*/kshot/*.json, runs/*/metrics.json.

Maddeler:
  A1 (review 9.3) Tohum-kümeli duyarlılık. Örnekleyici önek-tutarlı → aynı tohumun k-shot kümeleri k'lar arasında iç içe; bağımsız
     birim tohumdur. (a) tohum-kümeli bootstrap: set içinde 5 tohum yerine koyarak yeniden örneklenir, tohumun 5 k hücresi birlikte
     taşınır; üç sette set-tabakalı (her set kendi 5 tohumundan). B=10000, rng 20261004, yüzdelik %95. Ek: t-GA (tohum ortalamaları).
     (b) 15 (set,tohum) ortalaması (5 k ortalaması) üzerinde Wilcoxon (tek yönlü greater + iki yönlü; tam dağılım); set başına n=5.
     Aynı 8 testlik aileye Holm (tek ve iki yönlü ayrı).
  A2 (review 9.5) 8 Holm testinin iki yönlü p'leri: aynı aile (2 rakip × {offe,tsat,ttc,uc_set}), ölçü başına ayrı aile
     (k5_test_tablo.py:575); tam test ve yakın kopyasız (ykc) test için Holm düzeltmeli + düzeltmesiz. k5_test_karsilastirma.csv ile assert.
  A3 (review 4.1) MDE: analiz_tur2.py:287–291 ile AYNI yöntem — hücre-içi merkezlenmiş fark std'si (hücre ortalaması çıkarılır,
     sd = sqrt(Σdc²/(n − hücre))), MDE = (1.645 + 0.842)·sd/√n (tek yönlü α=0.05, güç 0.80, z yaklaşımı). Kaynak MDE (n=50, valfs,
     H04−H02) yeniden üretilir; aynı sd ile n=5 (tek hücre) ve n=25 (set); test d_i'lerinden (H04−rakip) set başına n=25, hücre n=5,
     üç set n=75 MDE'leri.
  A4 (review 9.1, 1.1) Kalibrasyon: koşum başına test ECE (15 kutu; k5_test_tablo.ece ile aynı tanım) preds_test.jsonl'den; ana tablo
     ile assert; H04−rakip eşleşik ECE farkı + iki yönlü Wilcoxon (tanımlayıcı, çift düzeyi). Val: H04 vs H02 ECE (tur2_kosum.csv).
  A5 (review 5.1) Eşit etiket bütçesi: H04 k'si sınıf başına 10k etiketli aday kullanır. Eşleştirmeler H04 k=2 ↔ rakip k=16, 32;
     H04 k=4 ↔ k=32; H04 k=8 ↔ k=32 (ızgara 32'de biter; eşit bütçe karşılığı yok, sınırda). Aynı tohumda eşleşik fark + işaret sayısı.
     Ek denetim: H04 k-shot kümesi aynı tohumun rakip k=32 kümesinin alt kümesi mi (havuz önek-tutarlı mı).
  A6 (review 9.8) Yeniden üretilebilirlik: kütüphane sürümleri, setfit commit, model revizyonları (metrics.json model_sha), bölme dosyası
     sha256 (data_manifest.md ile assert), dondurulmuş k-shot dosyaları (dizin özeti sha256), test koşumlarının kshot_ids özeti.

  A3b (hakem tur-2 Y3) Tohumu bağımsız birim alan set düzeyi MDE → tur2_mde_tohum.csv (yalnız `--a3b` ile).

Çıktılar (sonuclar/makale/): tur1_tohum_kumeli.csv, tur1_iki_yonlu_holm.csv, tur1_mde.csv, tur1_kalibrasyon.csv, tur1_esit_butce.csv,
  tur1_yeniden_uretim.json, tur1_ozet.md
Kullanım (DY kökü): PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/makale_tur1_istatistik.py
"""
import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
from scipy import stats
from sklearn.metrics import f1_score

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
SON = WS / "sonuclar"
OUT = SON / "makale"
KS = [2, 4, 8, 16, 32]
SEEDS = list(range(5))
SETLER = ["offe", "tsat", "ttc"]
REF = ["setfit_mmpnet", "ft_berturk"]
YK_ANAHTAR = {"offe": "offenseval_tr", "tsat": "tsatweets", "ttc": "ttc3600"}
YK_KALAN = {"ttc": 302, "offe": 3504, "tsat": 577}
B = 10000
RNG_SEED = 20261004
Z_MDE = 1.645 + 0.842


def oku(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def jload(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def ece(prob, y, nb=15):
    """k5_test_tablo.py:130 ile birebir aynı tanım (15 eşit kutu, en-yüksek-güven)."""
    conf = prob.max(1); acc = (prob.argmax(1) == y).astype(float); e = 0.0
    bins = np.linspace(0, 1, nb + 1)
    for i in range(nb):
        m = (conf > bins[i]) & (conf <= bins[i + 1])
        if m.any():
            e += m.mean() * abs(acc[m].mean() - conf[m].mean())
    return e


def holm(ps):
    m = len(ps)
    sira = sorted(range(m), key=lambda i: ps[i])
    out, onceki = [None] * m, 0.0
    for j, i in enumerate(sira):
        onceki = max(onceki, min(1.0, (m - j) * ps[i]))
        out[i] = onceki
    return out


def wil(d, alt):
    d = np.asarray(d, float)
    if np.all(d == 0):
        return float("nan"), 1.0
    r = stats.wilcoxon(d, alternative=alt, zero_method="wilcox")
    return float(r.statistic), float(r.pvalue)


def yaz_csv(ad, satirlar):
    p = OUT / ad
    alan = list(satirlar[0].keys())
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=alan)
        w.writeheader()
        for r in satirlar:
            w.writerow({k: (f"{v:.10g}" if isinstance(v, float) else v) for k, v in r.items()})
    print("yazıldı", p.relative_to(WS), len(satirlar), "satır")


# ───────────────────────────────────────── 0. koşumlar ve koşum başına ölçüler
def kosumlar():
    tk = oku(OUT / "test_kosum.csv")
    assert len(tk) == 225
    ykj = jload(SON / "yakin_kopya_idleri.json")
    test, set_ids = {}, {}
    for r in tk:
        a = (r["yontem"], r["set"], int(r["k"]), int(r["seed"]))
        d = WS / "runs" / r["kosum_id"]
        ids, yy, tt, pr = [], [], [], []
        with open(d / "preds_test.jsonl", encoding="utf-8") as f:
            for ln in f:
                if ln.strip():
                    x = json.loads(ln)
                    ids.append(x["id"]); yy.append(int(x["y"])); tt.append(int(x["tahmin"])); pr.append(x["olasilik"])
        yy, tt, pr = np.array(yy), np.array(tt), np.array(pr, float)
        C = pr.shape[1]
        s = a[1]
        if s not in set_ids:
            set_ids[s] = ids
        assert ids == set_ids[s], a
        f1 = float(f1_score(yy, tt, labels=list(range(C)), average="macro", zero_division=0))
        assert f1 == float(r["test_macro_f1"]), (a, f1, r["test_macro_f1"])
        yk = set(ykj[YK_ANAHTAR[s]]["test"]["yk0.8"])
        m = np.array([i not in yk for i in ids])
        assert int(m.sum()) == YK_KALAN[s]
        f1y = float(f1_score(yy[m], tt[m], labels=list(range(C)), average="macro", zero_division=0))
        ks = jload(d / "kshot_ids.json")
        test[a] = dict(f1=f1, f1_yk=f1y, ece=float(ece(pr, yy)), kshot=list(ks["ids"]), kosum_id=r["kosum_id"])
    # ana tablo ile çapraz denetim (6 hane)
    for r in oku(SON / "k5_test_ana_tablo.csv"):
        if r["k"] == "ort5k" or r["set"] == "uc_set":
            continue
        y, s, k = r["yontem"], r["set"], int(r["k"])
        f = np.mean([test[(y, s, k, sd)]["f1"] for sd in SEEDS]); e = np.mean([test[(y, s, k, sd)]["ece"] for sd in SEEDS])
        assert abs(round(f, 6) - float(r["test_f1_ort"])) < 1e-9 and abs(round(e, 6) - float(r["test_ece_ort"])) < 1e-9, (r, f, e)
    for r in oku(SON / "k5_test_duyarlilik.csv"):
        if r["k"] == "ort5k" or r["set"] == "uc_set":
            continue
        fy = np.mean([test[(r["yontem"], r["set"], int(r["k"]), sd)]["f1_yk"] for sd in SEEDS])
        assert abs(fy - float(r["test_f1_ykc_ort"])) < 5e-6, (r, fy)
    print("D0 GEÇTİ: 225/225 test makro-F1 preds'ten birebir; hücre f1/ECE ana tabloyla, ykc f1 duyarlılık tablosuyla uyumlu.")
    return test


def dmat(test, metr, ref, s):
    """5×5 matris: satır = tohum, sütun = k; değer H04 − ref."""
    return np.array([[test[("H04", s, k, sd)][metr] - test[(ref, s, k, sd)][metr] for k in KS] for sd in SEEDS])


# ───────────────────────────────────────── A1 tohum-kümeli duyarlılık
def a1(test):
    rng = np.random.default_rng(RNG_SEED)
    satir = []
    for ref in REF:
        for kap in SETLER + ["uc_set"]:
            setler = SETLER if kap == "uc_set" else [kap]
            M = [dmat(test, "f1", ref, s) for s in setler]
            d_cift = np.concatenate([m.reshape(-1) for m in M])          # (k,tohum) çiftleri (bilgi)
            kume = np.concatenate([m.mean(1) for m in M])                 # (set,tohum) ortalamaları (5 k)
            ort = np.zeros(B)
            for m in M:                                                   # set-tabakalı tohum-kümeli bootstrap
                idx = rng.integers(0, 5, size=(B, 5))
                ort += m.mean(1)[idx].mean(1)
            ort /= len(M)
            n = len(kume)
            se = kume.std(ddof=1) / math.sqrt(n)
            tq = stats.t.ppf(0.975, n - 1)
            W1, p1 = wil(kume, "greater")
            W2, p2 = wil(kume, "two-sided")
            satir.append(dict(karsilastirma=f"H04 vs {ref}", kapsam=kap, n_kume=n, n_cift=len(d_cift),
                              delta=float(d_cift.mean()), delta_kume=float(kume.mean()),
                              ga_tk_alt=float(np.percentile(ort, 2.5)), ga_tk_ust=float(np.percentile(ort, 97.5)),
                              ga_t_alt=float(kume.mean() - tq * se), ga_t_ust=float(kume.mean() + tq * se),
                              kume_pos=int((kume > 0).sum()), kume_neg=int((kume < 0).sum()),
                              W_tek=W1, p_tek=p1, p_iki=p2))
            assert abs(satir[-1]["delta"] - satir[-1]["delta_kume"]) < 1e-12
    for key in ("p_tek", "p_iki"):
        h = holm([r[key] for r in satir])
        for r, v in zip(satir, h):
            r[key + "_holm8"] = v
    yaz_csv("tur1_tohum_kumeli.csv", satir)
    return satir


# ───────────────────────────────────────── A2 iki yönlü Holm
def a2(test):
    kc = {(r["olcu"], r["karsilastirma"], r["kapsam"]): r for r in oku(SON / "k5_test_karsilastirma.csv")}
    satir = []
    for olcu, metr in (("tam_test_f1", "f1"), ("ykc_test_f1", "f1_yk")):
        grup = []
        for ref in REF:
            for kap in SETLER + ["uc_set"]:
                setler = SETLER if kap == "uc_set" else [kap]
                d = np.concatenate([dmat(test, metr, ref, s).T.reshape(-1) for s in setler])
                _, p1 = wil(d, "greater")
                _, p2 = wil(d, "two-sided")
                grup.append(dict(olcu=olcu, karsilastirma=f"H04 vs {ref}", kapsam=kap, n=len(d), delta=float(d.mean()),
                                 p_tek=p1, p_iki=p2))
        for key in ("p_tek", "p_iki"):
            for r, v in zip(grup, holm([g[key] for g in grup])):
                r[key + "_holm"] = v
        for r in grup:
            c = kc[(olcu, r["karsilastirma"], r["kapsam"])]
            assert abs(r["delta"] - float(c["delta"])) < 1e-6 and abs(r["p_tek"] - float(c["p"])) < 1e-6
            assert abs(r["p_tek_holm"] - float(c["p_holm"])) < 1e-6 and abs(r["p_iki"] - float(c["p_iki_yonlu"])) < 1e-6
            r["aile"] = "8 test: {H04 vs setfit_mmpnet, H04 vs ft_berturk} x {offe, tsat, ttc, uc_set}; ölçü başına ayrı aile"
        satir += grup
    yaz_csv("tur1_iki_yonlu_holm.csv", satir)
    return satir


# ───────────────────────────────────────── A3 MDE
def sd_hucre_ici(gruplar):
    """gruplar: hücre başına fark vektörleri. analiz_tur2.py:288–289 tanımı."""
    dc = np.concatenate([g - g.mean() for g in gruplar])
    return float(np.sqrt((dc ** 2).sum() / (len(dc) - len(gruplar))))


def mde(sd, n):
    return Z_MDE * sd / math.sqrt(n) * 100


def a3(test):
    satir = []
    # kaynak: valfs H04 − H02, 50 üçlü (2 set × 5 k × 5 tohum)
    rows = oku(SON / "tur2_kosum.csv")
    v = {(r["kol"], r["set"], int(r["k"]), int(r["seed"])): float(r["valfs_macro_f1"]) for r in rows}
    hucre = [np.array([v[("H04", s, k, sd)] - v[("H02", s, k, sd)] for sd in SEEDS]) for s in ("offe", "tsat") for k in KS]
    sd0 = sd_hucre_ici(hucre)
    oz = jload(SON / "tur2_ozet.json")["MDE_H04_H02"]
    assert abs(sd0 - oz["sd_d_hucre_ici"]) < 1e-12 and abs(mde(sd0, 50) - oz["MDE_puan"]) < 1e-9, (sd0, oz)
    base = dict(fark="H04 - H02", bolme="valfs", kapsam="OffE+TSAT", sd_hucre_ici=sd0, sd_kaynagi="valfs H04-H02, 10 hücre, df=40")
    satir.append(dict(base, birim="ana metrik (50 üçlü ortalaması) — KAYNAK, tahlil-tur2 §1c", n=50, MDE_puan=mde(sd0, 50)))
    satir.append(dict(base, birim="set düzeyi (25 çift)", n=25, MDE_puan=mde(sd0, 25)))
    satir.append(dict(base, birim="tek hücre (5 tohum)", n=5, MDE_puan=mde(sd0, 5)))
    # test: H04 − rakip, k hücreleri içinde merkezlenmiş
    for ref in REF:
        for kap in SETLER + ["uc_set"]:
            setler = SETLER if kap == "uc_set" else [kap]
            g = [dmat(test, "f1", ref, s)[:, j] for s in setler for j in range(5)]
            sd = sd_hucre_ici(g)
            n = 5 * len(g)
            b = dict(fark=f"H04 - {ref}", bolme="test", kapsam=kap, sd_hucre_ici=sd,
                     sd_kaynagi=f"test H04-{ref}, {len(g)} hücre, df={n - len(g)}")
            satir.append(dict(b, birim=("üç set (75 çift)" if kap == "uc_set" else "set düzeyi (25 çift)"), n=n, MDE_puan=mde(sd, n)))
            if kap != "uc_set":
                satir.append(dict(b, birim="tek hücre (5 tohum)", n=5, MDE_puan=mde(sd, 5)))
    for r in satir:
        r["yontem"] = "MDE = (1.645 + 0.842) * sd_hucre_ici / sqrt(n) * 100 (tek yönlü alfa=0.05, güç 0.80; analiz_tur2.py:287-291)"
    yaz_csv("tur1_mde.csv", satir)
    return satir


# ───────────────────────────────────────── A4 kalibrasyon
def a4(test):
    satir = []
    for kap in SETLER + ["uc_set"]:
        setler = SETLER if kap == "uc_set" else [kap]
        e = {y: np.array([test[(y, s, k, sd)]["ece"] for s in setler for k in KS for sd in SEEDS]) for y in REF + ["H04"]}
        for ref in REF:
            d = e["H04"] - e[ref]
            _, p2 = wil(d, "two-sided")
            satir.append(dict(bolme="test", kapsam=kap, karsilastirma=f"H04 vs {ref}", n=len(d), ece_H04=float(e["H04"].mean()),
                              ece_ref=float(e[ref].mean()), delta=float(d.mean()), d_pos=int((d > 0).sum()), d_neg=int((d < 0).sum()),
                              p_iki=p2, test_turu="Wilcoxon iki yönlü, düzeltmesiz, (k,tohum) çiftleri (tanımlayıcı; iç içe k-shot → anti-konservatif)"))
    # çapraz denetim: H04 − SetFit test ECE farkı hata-kirilim-kazanan.csv Z6 (val (tam) satırlarının test sütunları)
    hk = {r["set"]: r for r in oku(SON / "hata-kirilim-kazanan.csv") if r["zayiflik"] == "Z6" and r["olcu"] == "ece"
          and r["k"] == "tum" and r["val_bolme"] == "val (tam)"}
    for r in satir:
        if r["kapsam"] in hk and r["karsilastirma"] == "H04 vs setfit_mmpnet":
            h = hk[r["kapsam"]]
            assert abs(r["delta"] - float(h["test_delta"])) < 6e-5 and abs(r["p_iki"] - float(h["test_p"])) / float(h["test_p"]) < 0.01, (r, h)
    # val: H04 vs H02 (tur2_kosum.csv)
    rows = oku(SON / "tur2_kosum.csv")
    for bol in ("val", "valfs"):
        v = {(r["kol"], r["set"], int(r["k"]), int(r["seed"])): float(r[f"{bol}_ece"]) for r in rows}
        keys = [(s, k, sd) for s in ("offe", "tsat") for k in KS for sd in SEEDS]
        d = np.array([v[("H04",) + x] - v[("H02",) + x] for x in keys])
        _, p2 = wil(d, "two-sided")
        satir.append(dict(bolme=bol, kapsam="OffE+TSAT", karsilastirma="H04 vs H02", n=len(d),
                          ece_H04=float(np.mean([v[("H04",) + x] for x in keys])), ece_ref=float(np.mean([v[("H02",) + x] for x in keys])),
                          delta=float(d.mean()), d_pos=int((d > 0).sum()), d_neg=int((d < 0).sum()), p_iki=p2,
                          test_turu="Wilcoxon iki yönlü, düzeltmesiz, 50 üçlü (tahlil-tur2 §2 öngörü 1 ile aynı test)"))
        hk2 = [x for x in keys if x[0] == "offe" and x[1] == 2]
        satir.append(dict(bolme=bol, kapsam="offe_k2", karsilastirma="H04 vs H02", n=5,
                          ece_H04=float(np.mean([v[("H04",) + x] for x in hk2])), ece_ref=float(np.mean([v[("H02",) + x] for x in hk2])),
                          delta=float(np.mean([v[("H04",) + x] - v[("H02",) + x] for x in hk2])), d_pos="", d_neg="", p_iki="",
                          test_turu="hücre ortalaması (tanımlayıcı)"))
    yaz_csv("tur1_kalibrasyon.csv", satir)
    return satir


# ───────────────────────────────────────── A5 eşit etiket bütçesi
ESLES = [(2, 16), (2, 32), (4, 32), (8, 32)]


def a5(test):
    satir = []
    for kh, kr in ESLES:
        for s in SETLER:
            h = np.array([test[("H04", s, kh, sd)]["f1"] for sd in SEEDS])
            for ref in REF:
                r_ = np.array([test[(ref, s, kr, sd)]["f1"] for sd in SEEDS])
                d = h - r_
                alt = [set(test[("H04", s, kh, sd)]["kshot"]) <= set(test[(ref, s, kr, sd)]["kshot"]) for sd in SEEDS]
                satir.append(dict(set=s, H04_k=kh, H04_aday_etiket_sinif=10 * kh, rakip=ref, rakip_k=kr, rakip_etiket_sinif=kr,
                                  H04_ort=float(h.mean()), H04_std=float(h.std(ddof=1)), rakip_ort=float(r_.mean()), rakip_std=float(r_.std(ddof=1)),
                                  delta=float(d.mean()), d_pos=int((d > 0).sum()), d_neg=int((d < 0).sum()),
                                  tutarli_isaret=int(bool((d > 0).all() or (d < 0).all())),
                                  H04_kshot_rakip_kshot_alt_kume=int(sum(alt)),
                                  not_=("ızgara 32'de biter; H04 k=8 (80 aday etiketi/sınıf) için eşit bütçe karşılığı yok (sınırda)"
                                        if kh == 8 else "")))
    yaz_csv("tur1_esit_butce.csv", satir)
    return satir


# ───────────────────────────────────────── A6 yeniden üretilebilirlik
def a6(test):
    out = {"kutuphaneler": {}, "rakip_setfit": {}, "modeller": {}, "bolmeler": {}, "kshot_dondurulmus": {}, "kshot_test_kosumlari": {},
           "ic_ice_kshot_denetimi": {}}
    L = (WS / "env" / "requirements.lock").read_text(encoding="utf-8").splitlines()
    for paket in ("setfit", "torch", "transformers", "sentence-transformers", "scikit-learn", "scipy", "numpy", "datasets"):
        for i, l in enumerate(L, 1):
            if l.lower().startswith(paket + "=="):
                out["kutuphaneler"][paket] = dict(surum=l.split("==")[1], kaynak=f"env/requirements.lock satır {i}")
    K = (WS / "rakip" / "KURULUM.md").read_text(encoding="utf-8").splitlines()
    for i, l in enumerate(K, 1):
        m = re.search(r"commit \*\*`([0-9a-f]{40})`\*\*", l)
        if m and "setfit" in l.lower():
            out["rakip_setfit"] = dict(tag="v1.2.0", commit=m.group(1), kaynak=f"rakip/KURULUM.md satır {i}")
    assert out["rakip_setfit"]["commit"].startswith("6cb5556")
    say = {}
    for p in (WS / "runs").glob("*/metrics.json"):
        try:
            m = jload(p)
        except Exception:
            continue
        if m.get("model"):
            say.setdefault((m["model"], m.get("model_sha")), 0)
            say[(m["model"], m.get("model_sha"))] += 1
    for (mod, sha), n in sorted(say.items()):
        kur = next((f"rakip/KURULUM.md satır {i}" for i, l in enumerate(K, 1) if sha and sha in l), None)
        out["modeller"][mod] = dict(sha=sha, kosum_sayisi=n, kaynak="runs/*/metrics.json model_sha" + (f"; {kur}" if kur else ""))
    assert all(len({s for (m, s) in say if m == mod}) == 1 for mod in out["modeller"]), "bir model iki farklı revizyonla koşmuş"
    dm = (WS / "data" / "data_manifest.md").read_text(encoding="utf-8")
    for p in sorted((WS / "data" / "splits").glob("*.json")):
        h = sha256(p)
        assert f"`data/splits/{p.name}` `{h}`" in dm, p.name
        out["bolmeler"][p.name] = dict(sha256=h, kaynak="data/data_manifest.md (Split dosyaları satırı) ile birebir")
    for dz in ("H02_kmeans", "K5_H04_ttc"):
        d = WS / "varyantlar" / dz / "kshot"
        oz = {(x["set"], int(x["k"]), int(x["seed"])): x["sha256"] for x in jload(d / "_ozet.json")}
        satirlar = []
        for p in sorted(d.glob("*.json")):
            if p.name == "_ozet.json":
                continue
            j = jload(p)
            s = {v: k for k, v in YK_ANAHTAR.items()}[j["set"]]
            h = sha256(p)
            assert oz[(s, int(j["k"]), int(j["seed"]))] == h, p.name
            satirlar.append(f"{p.name} {h}")
        ozet = hashlib.sha256("\n".join(satirlar).encode("utf-8")).hexdigest()
        out["kshot_dondurulmus"][f"varyantlar/{dz}/kshot"] = dict(
            dosya_sayisi=len(satirlar), dizin_ozeti_sha256=ozet,
            ozet_tanimi="sha256( sıralı '<dosya> <sha256>' satırları, '\\n' ile birleştirilmiş, UTF-8 )",
            tek_tek="her dosyanın sha256'sı _ozet.json'daki kayıtla birebir")
    for y in ("setfit_mmpnet", "ft_berturk", "H04"):
        satirlar = [f"{s} {k} {sd} " + ",".join(test[(y, s, k, sd)]["kshot"]) for s in SETLER for k in KS for sd in SEEDS]
        out["kshot_test_kosumlari"][y] = dict(kosum=len(satirlar), ozet_sha256=hashlib.sha256("\n".join(satirlar).encode("utf-8")).hexdigest(),
                                              ozet_tanimi="sha256( '<set> <k> <tohum> <id1,id2,...>' satırları (set offe,tsat,ttc; k artan; tohum artan), '\\n', UTF-8 ) — runs/<kosum_id>/kshot_ids.json")
    # iç içe k-shot (review 9.3): rastgele kollarda S(k) ⊂ S(2k)?
    for y in ("setfit_mmpnet", "ft_berturk", "H04"):
        n_ic, n_top = 0, 0
        for s in SETLER:
            for sd in SEEDS:
                for k1, k2 in zip(KS[:-1], KS[1:]):
                    n_top += 1
                    n_ic += int(set(test[(y, s, k1, sd)]["kshot"]) <= set(test[(y, s, k2, sd)]["kshot"]))
        out["ic_ice_kshot_denetimi"][y] = dict(ic_ice=n_ic, toplam=n_top, tanim="aynı (set,tohum) için S(k) ⊂ S(2k), k ∈ {2,4,8,16}")
    p = OUT / "tur1_yeniden_uretim.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("yazıldı", p.relative_to(WS))
    return out


def ozet_md(s1, s2, s3, s4, s5, s6):
    f = lambda x: f"{x * 100:+.2f}"
    L = ["# Hakem tur-1 ek istatistikleri (makale için sonradan eklendi, 2026-10-04; açıklayıcı/duyarlılık, ön-kayıtsız)",
         "", "Üretici: `scripts/makale_tur1_istatistik.py`. Model çalıştırılmadı, teste yeni tahmin üretilmedi. Karar (A — GEÇTİ) değişmez.", "",
         "## A1 — Tohum-kümeli duyarlılık (review 9.3)", "",
         f"Bootstrap: set içinde 5 tohum yerine koyarak yeniden örneklenir, tohumun 5 k hücresi birlikte taşınır; üç sette set-tabakalı. B={B}, rng {RNG_SEED}. "
         "Wilcoxon: (set,tohum) başına 5 k ortalaması üzerinde (set başına n=5, üç sette n=15); tam dağılım. Holm: aynı 8 testlik aile.", "",
         "| karşılaştırma | kapsam | Δ (puan) | tohum-kümeli %95 GA | t-GA | +/− küme | p tek | p iki | p tek Holm8 | p iki Holm8 |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in s1:
        L.append(f"| {r['karsilastirma']} | {r['kapsam']} | {f(r['delta'])} | [{f(r['ga_tk_alt'])}, {f(r['ga_tk_ust'])}] | [{f(r['ga_t_alt'])}, {f(r['ga_t_ust'])}] | "
                 f"{r['kume_pos']}/{r['kume_neg']} | {r['p_tek']:.3g} | {r['p_iki']:.3g} | {r['p_tek_holm8']:.3g} | {r['p_iki_holm8']:.3g} |")
    L += ["", "Not: n=5 ile tek yönlü Wilcoxon'un alabileceği en küçük p 1/32 = 0,03125, iki yönlü 0,0625'tir. 5 kümeli yüzdelik bootstrap GA'sı dar kalma eğilimindedir; t-GA birlikte verilir.", "",
          "## A2 — İki yönlü p ve Holm (review 9.5)", "", "| ölçü | karşılaştırma | kapsam | p tek | p tek Holm | p iki | p iki Holm |", "|---|---|---|---|---|---|---|"]
    for r in s2:
        L.append(f"| {r['olcu']} | {r['karsilastirma']} | {r['kapsam']} | {r['p_tek']:.3g} | {r['p_tek_holm']:.3g} | {r['p_iki']:.3g} | {r['p_iki_holm']:.3g} |")
    L += ["", "Holm ailesi: " + s2[0]["aile"] + " (k5_test_tablo.py:575). Yakın kopyasız test (ykc) için aynı yapıda ayrı 8 testlik aile.", "",
          "## A3 — MDE (review 4.1)", "", "| fark | bölme | kapsam | birim | n | sd (hücre-içi) | MDE (puan) |", "|---|---|---|---|---|---|---|"]
    for r in s3:
        L.append(f"| {r['fark']} | {r['bolme']} | {r['kapsam']} | {r['birim']} | {r['n']} | {r['sd_hucre_ici'] * 100:.2f} | {r['MDE_puan']:.2f} |")
    L += ["", "Yöntem: " + s3[0]["yontem"], "", "## A4 — Kalibrasyon (review 9.1)", "",
          "| bölme | kapsam | karşılaştırma | n | ECE H04 | ECE ref | Δ (puan) | +/− | p iki |", "|---|---|---|---|---|---|---|---|---|"]
    for r in s4:
        p = f"{r['p_iki']:.2g}" if r["p_iki"] != "" else "—"
        L.append(f"| {r['bolme']} | {r['kapsam']} | {r['karsilastirma']} | {r['n']} | {r['ece_H04']:.3f} | {r['ece_ref']:.3f} | {f(r['delta'])} | {r['d_pos']}/{r['d_neg']} | {p} |")
    L += ["", "## A5 — Eşit etiket bütçesi (review 5.1)", "",
          "| set | H04 k (aday etiketi/sınıf) | rakip k | rakip | H04 | rakip | Δ (puan) | +/5 | H04 k-shot ⊂ rakip k-shot |", "|---|---|---|---|---|---|---|---|---|"]
    for r in s5:
        L.append(f"| {r['set']} | {r['H04_k']} ({r['H04_aday_etiket_sinif']}) | {r['rakip_k']} | {r['rakip']} | {r['H04_ort'] * 100:.1f} ± {r['H04_std'] * 100:.1f} | "
                 f"{r['rakip_ort'] * 100:.1f} ± {r['rakip_std'] * 100:.1f} | {f(r['delta'])} | {r['d_pos']}/5 | {r['H04_kshot_rakip_kshot_alt_kume']}/5 |")
    L += ["", "H04 k=8 ↔ k=32: ızgara 32'de biter; 80 aday etiketine eşit bütçeli rakip koşumu yok (sınırda).", "",
          "## A6 — Yeniden üretilebilirlik (review 9.8)", "", "```json", json.dumps(s6, ensure_ascii=False, indent=1), "```", ""]
    p = OUT / "tur1_ozet.md"
    p.write_text("\n".join(L), encoding="utf-8")
    print("yazıldı", p.relative_to(WS))


# ───────────────────────────────────────── A3b MDE, tohum bağımsız birim (hakem tur-2 Y3, 2026-10-04)
def a3b(test):
    """Tohumu bağımsız birim alan set düzeyi MDE. Birim: (set,tohum) başına 5 k ortalaması (A1 ile aynı küme tanımı).
    Aynı formül/güç: MDE = (1.645 + 0.842)·sd/√n·100 (tek yönlü α=0.05, güç 0.80, z yaklaşımı). sd: set içinde merkezlenmiş
    tohum ortalamaları (A3'teki hücre-içi tanımın kümeleri setler olacak biçimde aynısı; set: n=5, df=4; üç set: n=15, df=12).
    Ek sütun MDE_puan_t: aynı sd ile t yaklaşımı (t_{0.95,df} + t_{0.80,df}); n küçük olduğu için z yaklaşımı iyimserdir."""
    satir = []
    for ref in REF:
        for kap in SETLER + ["uc_set"]:
            setler = SETLER if kap == "uc_set" else [kap]
            g = [dmat(test, "f1", ref, s).mean(1) for s in setler]       # set başına 5 tohum ortalaması
            sd = sd_hucre_ici(g)
            n = 5 * len(g)
            df = n - len(g)
            zt = stats.t.ppf(0.95, df) + stats.t.ppf(0.80, df)
            satir.append(dict(fark=f"H04 - {ref}", bolme="test", kapsam=kap, sd_tohum=sd,
                              sd_kaynagi=f"test H04-{ref}, (set,tohum) 5k ortalamaları, set içinde merkezlenmiş, {len(g)} küme, df={df}",
                              birim=("üç set (15 (set,tohum))" if kap == "uc_set" else "set düzeyi (5 tohum)"), n=n, df=df,
                              delta=float(np.concatenate(g).mean()), MDE_puan=mde(sd, n), MDE_puan_t=float(zt * sd / math.sqrt(n) * 100),
                              yontem="MDE = (1.645 + 0.842) * sd_tohum / sqrt(n) * 100 (tek yönlü alfa=0.05, güç 0.80; A3 ile aynı formül); "
                                     "MDE_puan_t = (t_0.95,df + t_0.80,df) * sd_tohum / sqrt(n) * 100"))
    yaz_csv("tur2_mde_tohum.csv", satir)
    return satir


def main():
    test = kosumlar()
    if "--a3b" in sys.argv:   # hakem tur-2 Y3: yalnız tohum-düzeyi MDE (diğer çıktılara dokunmaz)
        a3b(test)
        return
    s1, s2, s3, s4, s5 = a1(test), a2(test), a3(test), a4(test), a5(test)
    s6 = a6(test)
    ozet_md(s1, s2, s3, s4, s5, s6)


if __name__ == "__main__":
    main()
