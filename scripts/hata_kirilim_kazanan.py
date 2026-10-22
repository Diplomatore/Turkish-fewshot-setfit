#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
hata_kirilim_kazanan.py — K5/K6: kazanan (H04) için hata kırılımı, kök baseline (SetFit-mmpnet) ile "önce/sonra"; val VE test.
CPU; model çalıştırmaz, torch import etmez; runs/ salt-okunur.

Mantık `scripts/analiz_hata_kirilim.py` (K3.5) ile aynıdır ve onun yardımcıları (jl, ece, mf1) AYNEN içe aktarılır; o betik
DEĞİŞTİRİLMEDİ. O betik iki sabit yöntem adına (setfit_mmpnet / ft_berturk) bağlı eşleştirilmiş bölüm içerdiği için H04'le
doğrudan koşamaz (KeyError) → bu ayrı betik. Alt-grup tanımları (URL, @USER, "??" emoji kaybı, check-in, uzunluk çeyreği —
çeyrek sınırları her sette TAM VAL uzunluklarından) birebir aynıdır; aynı sınırlar test'e de uygulanır.

Kollar: EB = `baseline_setfit_mmpnet` (kök), H04 = `H04_setfit_emrecan_h02sec` (nihai). Val koşumları analiz_tur1.topla kuralıyla
(tam eşleşme, rc=0 + metrics_var, aşama 2–3); test koşumları `test_<önek>_<set>_k<k>` (rc=0 + metrics_test.json + preds_test.jsonl,
val_bitbit=1). Setler: OffE, TSAT (Z1–Z6) + TTC (yalnız sınıf/k; TTC val = val_fewshot).

Çıktı: sonuclar/hata-kirilim-kazanan.csv (geniş biçim: val ve test ayrı sütunlar), sonuclar/hata-kirilim-kazanan_ozet.json
Kullanım (WS kökü): OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/hata_kirilim_kazanan.py
"""
import csv, json, math, re, sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats
from sklearn.metrics import precision_recall_fscore_support

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analiz_hata_kirilim import jl, ece, mf1  # noqa: E402  (K3.5 tanımları; main çağrılmaz)

WS = Path(__file__).resolve().parents[1]
SETS = {"offe": ("offenseval_tr", ["NOT", "OFF"]), "tsat": ("tsatweets", ["negative", "notr", "positive"]),
        "ttc": ("ttc3600", ["ekonomi", "kultursanat", "saglik", "siyaset", "spor", "teknoloji"])}
KS = [2, 4, 8, 16, 32]
SEEDS = list(range(5))
KOL = {"EB": "baseline_setfit_mmpnet", "H04": "H04_setfit_emrecan_h02sec"}


def r4(x):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else round(float(x), 4)


def rp(p):
    return None if p is None or (isinstance(p, float) and math.isnan(p)) else float(f"{p:.3g}")


# ---------------------------------------------------------------- veri ve özellikler
DATA, FEATS, QCUT = {}, {}, {}
for s, (dn, labs) in SETS.items():
    DATA[s] = {b: {r["id"]: r for r in jl(WS / "data" / dn / f"{b}.jsonl")} for b in ["val", "val_fewshot", "test"]}
    f = {}
    for b in ["val", "val_fewshot", "test"]:
        for i, r in DATA[s][b].items():
            t = r["text"]
            f[i] = {"url": bool(re.search(r"\bURL\b", t)), "user": "@USER" in t, "emoji_kayip": "??" in t,
                    "checkin": bool(re.search(r"\(@ |I'm at", t)), "len": len(t)}
    FEATS[s] = f
    QCUT[s] = np.quantile([f[i]["len"] for i in DATA[s]["val"]], [0.25, 0.5, 0.75])


# ---------------------------------------------------------------- koşumlar
def kosumlar():
    val, test, den = {}, {}, Counter()
    for d in sorted((WS / "runs").iterdir()):
        cp, dp = d / "config.json", d / ".done"
        if not (cp.exists() and dp.exists()):
            continue
        c = json.loads(cp.read_text(encoding="utf-8")); dn = json.loads(dp.read_text(encoding="utf-8"))
        if dn.get("rc") != 0 or not dn.get("metrics_var"):
            continue
        for kol, onek in KOL.items():
            m = re.fullmatch(rf"{onek}_(offe|tsat|ttc)_k(\d+)", c["varyant"])
            if m and c.get("asama") in (2, 3):
                key = (kol, m.group(1), int(m.group(2)), int(c["seed"]))
                if key in val:
                    sys.exit(f"HATA çift val koşumu {key}")
                val[key] = d
            m = re.fullmatch(rf"test_{onek}_(offe|tsat|ttc)_k(\d+)", c["varyant"])
            if m:
                key = (kol, m.group(1), int(m.group(2)), int(c["seed"]))
                if key in test:
                    sys.exit(f"HATA çift test koşumu {key}")
                mt = json.loads((d / "metrics_test.json").read_text(encoding="utf-8"))
                den["test_val_bitbit_degil"] += int(mt.get("val_bitbit") != 1)
                test[key] = d
    return val, test, den


def bolme_oku(d, bolme):
    fn = "preds_test.jsonl" if bolme == "test" else "preds_val.jsonl"
    P = [p for p in jl(d / fn) if p["bolme"] == bolme]
    return dict(ids=[p["id"] for p in P], y=np.array([p["y"] for p in P]), yh=np.array([p["tahmin"] for p in P]),
                prob=np.array([p["olasilik"] for p in P]))


def olc(s, B):
    """Bir koşum × bölme için tüm ölçüler (analiz_hata_kirilim tanımları)."""
    labs = SETS[s][1]; n = len(labs)
    y, yh, prob, ids = B["y"], B["yh"], B["prob"], B["ids"]
    o = {"mf1": mf1(y, yh, n), "acc": float((y == yh).mean())}
    pr, rc, f1, _ = precision_recall_fscore_support(y, yh, labels=list(range(n)), zero_division=0)
    for j, l in enumerate(labs):
        o[f"f1_{l}"] = f1[j]; o[f"P_{l}"] = pr[j]; o[f"R_{l}"] = rc[j]; o[f"tahmin_{l}"] = float(np.mean(yh == j))
    o["cokme"] = int(Counter(yh.tolist()).most_common(1)[0][1] / len(yh) > 0.9)
    e, g, _ = ece(prob, y); o["ece"] = e; o["guven"] = g
    F = [FEATS[s][i] for i in ids]
    if s == "offe":
        q = np.array([int(np.searchsorted(QCUT[s], f["len"], side="right")) for f in F])
        for qi in range(4):
            o[f"Z4_tahminOFF_Q{qi + 1}"] = float(np.mean(yh[q == qi] == 1))
        o["Z4_tahminOFF_Q4-Q1"] = o["Z4_tahminOFF_Q4"] - o["Z4_tahminOFF_Q1"]
        o["Z4_Q4_mf1"] = mf1(y[q == 3], yh[q == 3], n); o["Z4_Q1_mf1"] = mf1(y[q == 0], yh[q == 0], n)
        us = np.array([f["user"] for f in F])
        o["Z4_tahminOFF_user_fark"] = float(np.mean(yh[us] == 1) - np.mean(yh[~us] == 1))
    if s == "tsat":
        url = np.array([f["url"] for f in F]); nonpos = y != 2
        o["Z1_fp_url_var"] = float(np.mean(yh[url & nonpos] == 2)); o["Z1_fp_url_yok"] = float(np.mean(yh[~url & nonpos] == 2))
        o["Z1_fp_fark"] = o["Z1_fp_url_var"] - o["Z1_fp_url_yok"]
        o["Z1_url_pos_recall"] = float(np.mean(yh[url & (y == 2)] == 2))
        ci = np.array([f["checkin"] for f in F])
        o["Z1_checkin_tahmin_pos"] = float(np.mean(yh[ci] == 2)); o["Z1_checkin_mf1"] = mf1(y[ci], yh[ci], n)
        o["Z1_checkin_n"] = int(ci.sum())
        for gi, gn in enumerate(labs):
            for pj, pn in enumerate(labs):
                if gi != pj:
                    o[f"Z2_kar_{gn}->{pn}"] = float(np.mean(yh[y == gi] == pj))
        em = np.array([f["emoji_kayip"] for f in F])
        o["Z5_emoji_mf1"] = mf1(y[em], yh[em], n); o["Z5_emoji_fark"] = o["Z5_emoji_mf1"] - mf1(y[~em], yh[~em], n)
        o["Z5_emoji_n"] = int(em.sum())
        us = np.array([f["user"] for f in F])
        o["user_tahmin_pos_fark"] = float(np.mean(yh[us] == 2) - np.mean(yh[~us] == 2))
    if s == "ttc":
        for a, b in [("ekonomi", "teknoloji"), ("teknoloji", "ekonomi"), ("siyaset", "ekonomi"), ("ekonomi", "siyaset"),
                     ("kultursanat", "saglik"), ("saglik", "teknoloji")]:
            ia, ib = labs.index(a), labs.index(b)
            o[f"kar_{a}->{b}"] = float(np.mean(yh[y == ia] == ib))
    return o


OLCU_ACIKLAMA = {
    "mf1": ("k", "makro-F1"), "acc": ("k", "doğruluk"), "ece": ("Z6", "ECE (15 kutu)"), "guven": ("Z6", "ortalama güven"),
    "cokme": ("Z3", "çöküş (>%90 tek sınıf), koşum sayısı"),
    "Z4_tahminOFF_Q1": ("Z4", "tahmin-OFF oranı, uzunluk Q1"), "Z4_tahminOFF_Q2": ("Z4", "tahmin-OFF oranı, uzunluk Q2"),
    "Z4_tahminOFF_Q3": ("Z4", "tahmin-OFF oranı, uzunluk Q3"), "Z4_tahminOFF_Q4": ("Z4", "tahmin-OFF oranı, uzunluk Q4"),
    "Z4_tahminOFF_Q4-Q1": ("Z4", "tahmin-OFF Q4−Q1 (uzunluk kısayolu)"), "Z4_Q4_mf1": ("Z4", "Q4 (en uzun) makro-F1"),
    "Z4_Q1_mf1": ("Z4", "Q1 (en kısa) makro-F1"), "Z4_tahminOFF_user_fark": ("Z4", "@USER'li − @USER'siz tahmin-OFF"),
    "Z1_fp_url_var": ("Z1", "URL'li non-positive → positive (yanlış-positive)"), "Z1_fp_url_yok": ("Z1", "URL'siz non-positive → positive"),
    "Z1_fp_fark": ("Z1", "URL'li − URL'siz yanlış-positive farkı"), "Z1_url_pos_recall": ("Z1", "URL'li positive recall (gerçek sinyal)"),
    "Z1_checkin_tahmin_pos": ("Z1", "check-in tahmin-positive oranı"), "Z1_checkin_mf1": ("Z1", "check-in alt-grup makro-F1"),
    "Z5_emoji_mf1": ("Z5", "\"??\" (emoji kaybı) alt-grup makro-F1"), "Z5_emoji_fark": ("Z5", "\"??\" − diğer makro-F1 farkı"),
    "user_tahmin_pos_fark": ("Z1", "@USER'li − @USER'siz tahmin-positive"),
}


def aciklama(o):
    if o in OLCU_ACIKLAMA:
        return OLCU_ACIKLAMA[o]
    if o.startswith("Z2_kar_"):
        return ("Z2", "karışıklık oranı " + o[7:])
    if o.startswith("kar_"):
        return ("sinif", "karışıklık oranı " + o[4:])
    for p, z in [("f1_", "F1"), ("P_", "kesinlik"), ("R_", "duyarlılık"), ("tahmin_", "tahmin oranı")]:
        if o.startswith(p):
            l = o[len(p):]
            zz = "Z2" if l == "notr" else ("Z4" if l == "OFF" else "sinif")
            return (zz, f"{l} {z}")
    return ("diger", o)


def main():
    VAL, TEST, den = kosumlar()
    eksik = [(kol, s, k, sd) for kol in KOL for s in SETS for k in KS for sd in SEEDS
             if (kol, s, k, sd) not in VAL or (kol, s, k, sd) not in TEST]
    if eksik:
        sys.exit(f"HATA eksik koşum: {eksik[:5]} … ({len(eksik)})")
    if den["test_val_bitbit_degil"]:
        sys.exit("HATA val_bitbit != 1 olan test koşumu var")
    # ölçümler: M[(bolme_turu, kol, s, k, sd)] = dict
    M = {}
    for (kol, s, k, sd), d in VAL.items():
        M[("valfs", kol, s, k, sd)] = olc(s, bolme_oku(d, "val_fewshot"))
        M[("val", kol, s, k, sd)] = olc(s, bolme_oku(d, "val"))
    for (kol, s, k, sd), d in TEST.items():
        M[("test", kol, s, k, sd)] = olc(s, bolme_oku(d, "test"))
    # tutarlılık: metrics.json / metrics_test.json ile yeniden hesap
    fark = 0.0
    for (kol, s, k, sd), d in VAL.items():
        met = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
        fark = max(fark, abs(M[("valfs", kol, s, k, sd)]["mf1"] - met["valfs_macro_f1"]), abs(M[("val", kol, s, k, sd)]["mf1"] - met["val_macro_f1"]))
    for (kol, s, k, sd), d in TEST.items():
        mt = json.loads((d / "metrics_test.json").read_text(encoding="utf-8"))
        fark = max(fark, abs(M[("test", kol, s, k, sd)]["mf1"] - mt["test_macro_f1"]))
    print("metrik yeniden hesap en büyük fark:", fark)
    if fark > 1e-12:
        sys.exit(2)

    rows = []
    def satir(s, k, o, vb):
        ks = KS if k == "tum" else [k]
        out = {}
        for tag, b in [("val", vb), ("test", "test")]:
            a = [M[(b, "EB", s, kk, sd)].get(o) for kk in ks for sd in SEEDS]
            h = [M[(b, "H04", s, kk, sd)].get(o) for kk in ks for sd in SEEDS]
            if any(x is None for x in a + h):
                return None
            a, h = np.array(a, float), np.array(h, float); d = h - a
            agg = np.sum if o == "cokme" else np.nanmean
            out[f"{tag}_EB"] = r4(agg(a)); out[f"{tag}_H04"] = r4(agg(h)); out[f"{tag}_delta"] = r4(agg(h) - agg(a))
            dd = d[~np.isnan(d)]
            out[f"{tag}_p"] = rp(stats.wilcoxon(dd, zero_method="wilcox").pvalue) if o != "cokme" and len(dd) > 0 and np.any(dd != 0) else None
            out[f"{tag}_n"] = int(len(dd))
        z, ac = aciklama(o)
        return dict(zayiflik=z, olcu=o, aciklama=ac, set=s, k=k, val_bolme={"valfs": "val_fewshot", "val": "val (tam)"}[vb], **out)

    olculer = {s: [o for o in M[("val", "EB", s, 2, 0)] if not o.endswith("_n")] for s in SETS}
    for s in SETS:
        for o in olculer[s]:
            vbs = ["valfs", "val"] if o in ("mf1", "acc", "ece", "cokme") or o.startswith(("f1_", "tahmin_")) else ["val"]
            if s == "ttc":
                vbs = ["val"]  # TTC val = val_fewshot
            for vb in vbs:
                for k in ["tum"] + KS:
                    r = satir(s, k, o, vb)
                    if r:
                        rows.append(r)
    # Z3: seed std'si (makro-F1) ve k≤8 std oranı
    z3 = []
    for s in SETS:
        for vb in (["valfs", "val"] if s != "ttc" else ["val"]):
            oran_val, oran_test = [], []
            for k in KS:
                r = dict(zayiflik="Z3", olcu="mf1_seed_std", aciklama="makro-F1 seed std'si (n=5)", set=s, k=k,
                         val_bolme={"valfs": "val_fewshot", "val": "val (tam)"}[vb])
                for tag, b, lst in [("val", vb, oran_val), ("test", "test", oran_test)]:
                    a = np.std([M[(b, "EB", s, k, sd)]["mf1"] for sd in SEEDS], ddof=1)
                    h = np.std([M[(b, "H04", s, k, sd)]["mf1"] for sd in SEEDS], ddof=1)
                    r.update({f"{tag}_EB": r4(a), f"{tag}_H04": r4(h), f"{tag}_delta": r4(h - a), f"{tag}_n": 5})
                    if k <= 8:
                        lst.append(h / a)
                z3.append(r)
            z3.append(dict(zayiflik="Z3", olcu="std_orani_k<=8_ortanca", aciklama="std(H04)/std(EB), k≤8 hücrelerinin ortancası", set=s,
                           k="2-8", val_bolme={"valfs": "val_fewshot", "val": "val (tam)"}[vb],
                           val_H04=r4(np.median(oran_val)), test_H04=r4(np.median(oran_test)),
                           val_EB=1.0, test_EB=1.0, val_n=3, test_n=3))
    rows += z3
    # sütun sırası
    keys = ["zayiflik", "olcu", "aciklama", "set", "k", "val_bolme", "val_EB", "val_H04", "val_delta", "val_p", "val_n",
            "test_EB", "test_H04", "test_delta", "test_p", "test_n"]
    p = WS / "sonuclar" / "hata-kirilim-kazanan.csv"
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k) for k in keys})
    print("yazıldı", p.relative_to(WS), len(rows))
    ozet = dict(n_val_kosum=len(VAL), n_test_kosum=len(TEST), metrik_yeniden_hesap_max_fark=fark,
                test_val_bitbit_degil=den["test_val_bitbit_degil"],
                uzunluk_ceyrek_siniri_val={s: QCUT[s].tolist() for s in SETS},
                alt_grup_n={s: {b: {g: int(sum(FEATS[s][i][g] for i in DATA[s][b])) for g in ["url", "user", "emoji_kayip", "checkin"]}
                                | {"n": len(DATA[s][b])} for b in ["val", "val_fewshot", "test"]} for s in SETS})
    (WS / "sonuclar" / "hata-kirilim-kazanan_ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ozet, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    main()
