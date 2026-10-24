#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""k5s_h06a_analiz.py — E2 (kart `hipotezler/H06a-K5S.md`, sha aa191464…) keşifsel TEST tahlili. KARAR VERMEZ.

Ana sistem H04_setfit_emrecan_h02sec'tir ve bu betiğin çıktısı ne olursa olsun değişmez (konu.md TARİHLİ EK 2026-10-22, E2).
Kartın "Raporlama planı" (madde 1–9) AYNEN uygulanır. Plan dışı her sayı JSON'da `plan_disi_tanimlayici` altında ya da
anahtar adında `_plan_disi` ekiyle durur.

Girdiler (salt-okunur; runs/ altına yazılmaz; model çalıştırılmaz; torch içe aktarılmaz):
  runs/*  config.varyant = test_H06a_setfit_emrecan_emsec_<set>_k<k>   (75; .done rc=0 + metrics_var + metrics_test.json)
          config.varyant = test_H04_setfit_emrecan_h02sec_<set>_k<k>   (75; karşılaştırma kolu)
          config.varyant = test_baseline_setfit_mmpnet_<set>_k<k>      (75; kök rakip, madde 4 ve 8)
          TTC val: K5 val koşumları baseline_setfit_mmpnet_ttc_k<k> ve H04_setfit_emrecan_h02sec_ttc_k<k> (k5_ttc_karar.topla)
          kontrol_K5S_H06a_ilkk_mmpnet_ttc_k2 (D3)
  sonuclar/yakin_kopya_idleri.json, sonuclar/karar-H06a.md, varyantlar/K5_H06a_ttc/kshot/_ozet.json

Ön-denetimler (kart "Öldürme kuralı" D1–D5 + tekrar hesap; biri başarısız → DUR rc=2, hiçbir istatistik yazılmaz):
  S0 75/75/75 koşum, (set,k,seed) tekil ve tam; rc≠0 H06a test koşumları listelenir ve dışarıda kalır.
  D1 OffE/TSAT H06a: val_bitbit=1; val/valfs makro-F1 + doğruluk metrics_test == referans K4 metrics.json == kendi metrics.json (==);
     referans karar-H06a.md'deki 50 koşumdan, tekil.
  D2 OffE/TSAT: secim_sha256 == K4 referansının secim_sha256'sı (50/50). TTC: secim_sha_ozet_ayni=1, secim_sha256 == _ozet.json,
     seçim dosyasının sha256'sı == secim_sha256 (25/25).
  D3 kontrol koşumu: val_macro_f1 == K3 baseline_setfit_mmpnet_ttc_k2_s0 val; test tahmin + olasılık vektörü == K5 test EB ttc k2 s0.
  D4 gpu_tasma == 0 (75/75).
  D5 E2 kümülatif süre ≤ 9.0 sa (konu.md TARİHLİ EK 2026-10-22 ~17:30; kartın 7.5 sa tavanının yerine geçti) — kart değeri de raporlanır.
  T  225 koşumda preds_test.jsonl'den makro-F1 ve doğruluk == metrics_test; test id/y her sette 225 koşumda aynı;
     n_test 3528/593/340; TTC H06a val == valfs; YK alt kümeleri 3504/577/302 (test), 303 (TTC val).

İstatistik (kart madde 1–8):
  d = test_macro_f1(H06a) − test_macro_f1(H04), aynı (set,k,seed).
  Wilcoxon scipy.stats.wilcoxon(d, alternative=..., zero_method="wilcox"); tüm d=0 → p=1.
  Hücre-tabakalı bootstrap GA: B=10000, numpy.random.default_rng(0); tabaka = (set,k) hücresi (5 seed), sıra set→k;
     her analiz kendi taze rng(0)'ı ile.
  Hodges–Lehmann: Walsh ortalamalarının (i≤j) medyanı.
  Holm: madde 2 (OffE, TSAT, TTC iki yönlü), madde 8 (3 set tek yönlü; ana tablo biçimi: B=10000 rng 20261003, set-tabakalı GA).
  Çöküş: tahminlerin > %90'ı tek sınıf.
Kullanım (WS kökü, CPU): CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/k5s_h06a_analiz.py
Çıktı: sonuclar/k5s_h06a_ozet.json, sonuclar/k5s_h06a_hucre.csv, sonuclar/k5s_h06a_kosum.csv. Çıkış: 0 tamam · 2 DUR.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "2"
os.environ["CUDA_VISIBLE_DEVICES"] = ""

import csv  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import re  # noqa: E402
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402
from sklearn.metrics import accuracy_score, f1_score  # noqa: E402

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
import hata_kirilim_kazanan as HK  # noqa: E402  (olc, bolme_oku: K3.5/K5 ikincil ölçü tanımları; main çağrılmaz)
import k5_ttc_karar as KT  # noqa: E402  (topla: K5 TTC val koşumları; main çağrılmaz)

RUNS, SON = WS / "runs", WS / "sonuclar"
SETLER = ["offe", "tsat", "ttc"]
SET_UZUN = {"offe": "offenseval_tr", "tsat": "tsatweets", "ttc": "ttc3600"}
KS, SEEDS = [2, 4, 8, 16, 32], [0, 1, 2, 3, 4]
KOL = {"H06a": "H06a_setfit_emrecan_emsec", "H04": "H04_setfit_emrecan_h02sec", "EB": "baseline_setfit_mmpnet"}
VAL_ANAHTAR = ["val_macro_f1", "valfs_macro_f1", "val_accuracy", "valfs_accuracy"]
N_TEST = {"offe": 3528, "tsat": 593, "ttc": 340}
YK_KALAN = {"offe": 3504, "tsat": 577, "ttc": 302}
YK_VAL_TTC = 303
KOTU5 = {("offe", 2, 2), ("offe", 2, 3), ("offe", 2, 4), ("offe", 4, 2), ("offe", 4, 4)}  # tahlil-tur2 §6 / tahlil-tur3 §2b (val'de tanımlı)
BUTCE_E2_SA, BUTCE_KART_SA = 9.0, 7.5
# kart eşikleri
ESIK_P1 = 0.05
ESIK_HUCRE = {("offe", 2): 0.20}  # diğer 14 hücre 0.10
SOTA = {"offe": 0.80, "tsat": 0.70}


def dur(msg):
    print("DUR: " + msg, file=sys.stderr)
    sys.exit(2)


def jload(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def preds(p, bolme):
    ids, y, t, pr = [], [], [], []
    with open(p, encoding="utf-8") as f:
        for ln in f:
            if not ln.strip():
                continue
            r = json.loads(ln)
            if r.get("bolme") != bolme:
                continue
            ids.append(r["id"]); y.append(int(r["y"])); t.append(int(r["tahmin"])); pr.append(r["olasilik"])
    return ids, np.array(y), np.array(t), pr


def mf1(y, p, C):
    return float(f1_score(y, p, labels=list(range(C)), average="macro", zero_division=0))


def w_p(d, alt):
    d = np.asarray(d, float)
    if np.all(d == 0):
        return float("nan"), 1.0
    r = stats.wilcoxon(d, alternative=alt, zero_method="wilcox")
    return float(r.statistic), float(r.pvalue)


def hl(d):
    d = np.asarray(d, float)
    i, j = np.triu_indices(len(d))
    return float(np.median((d[i] + d[j]) / 2))


def holm(ps):
    m = len(ps)
    sira = sorted(range(m), key=lambda i: ps[i])
    out, onceki = [None] * m, 0.0
    for j, i in enumerate(sira):
        onceki = max(onceki, min(1.0, (m - j) * ps[i]))
        out[i] = onceki
    return out


def boot_hucre(gruplar, B=10000, seed=0):
    """Hücre-tabakalı bootstrap (kart madde 1): her tabaka kendi içinde yeniden örneklenir; ortalama = toplam / n."""
    rng = np.random.default_rng(seed)
    gr = [np.asarray(g, float) for g in gruplar]
    n = sum(len(g) for g in gr)
    ort = np.zeros(B)
    for g in gr:
        ort += g[rng.integers(0, len(g), size=(B, len(g)))].sum(1)
    ort /= n
    return [float(np.percentile(ort, 2.5)), float(np.percentile(ort, 97.5))]


def boot_ana_tablo(gruplar, B=10000, seed=20261003):
    """k5_test_tablo.boot_ci ile birebir (madde 8: 'ana tablodaki karşılaştırmayla aynı biçim')."""
    return boot_hucre(gruplar, B, seed)


def ozet_d(d, gruplar, yonler=("greater", "two-sided"), boot=True):
    d = np.asarray(d, float)
    o = dict(n=len(d), delta=float(d.mean()), medyan=float(np.median(d)), hl=hl(d),
             d_pos=int((d > 0).sum()), d_neg=int((d < 0).sum()), d_sifir=int((d == 0).sum()))
    if "greater" in yonler:
        o["W"], o["p_tek"] = w_p(d, "greater")
    if "two-sided" in yonler:
        o["W_iki"], o["p_iki"] = w_p(d, "two-sided")
    if boot:
        o["ga95"] = boot_hucre(gruplar)
    return o


def kosum_topla():
    out, red = {}, []
    for d in sorted(RUNS.iterdir()):
        cp, dp = d / "config.json", d / ".done"
        if not (d.is_dir() and cp.exists() and dp.exists()):
            continue
        c = jload(cp)
        m = re.fullmatch(r"test_(.+)_(offe|tsat|ttc)_k(\d+)", c.get("varyant", ""))
        if not m:
            continue
        kol = [kk for kk, vv in KOL.items() if vv == m.group(1)]
        if not kol:
            continue
        dn = jload(dp)
        if dn.get("rc") != 0 or not dn.get("metrics_var") or not (d / "metrics_test.json").exists():
            red.append(dict(kosum=d.name, kol=kol[0], rc=dn.get("rc"), metrics_var=dn.get("metrics_var")))
            continue
        key = (kol[0], m.group(2), int(m.group(3)), int(c["seed"]))
        if key in out:
            dur(f"çift test koşumu {key}: {out[key].name} / {d.name}")
        out[key] = d
    return out, red


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass
    den = {}
    # ───────── S0 ─────────
    R, red = kosum_topla()
    beklenen = {(kol, s, k, sd) for kol in KOL for s in SETLER for k in KS for sd in SEEDS}
    if set(R) != beklenen:
        dur(f"eksik {sorted(beklenen - set(R))[:6]} / fazla {sorted(set(R) - beklenen)[:6]}")
    red_h06a = [r for r in red if r["kol"] == "H06a"]
    den["S0"] = dict(kosum={kol: sum(1 for a in R if a[0] == kol) for kol in KOL}, dislanan_rc_degil_0=red)
    print(f"S0 GEÇTİ: 225 test koşumu (H06a/H04/EB 75'er), tekil. Dışlanan (rc≠0): {[r['kosum'] for r in red]}")

    M, MT = {}, {}
    for a, d in R.items():
        M[a], MT[a] = jload(d / "metrics.json"), jload(d / "metrics_test.json")

    # ───────── D1 / D2 (OffE/TSAT) ─────────
    k4_ids = set(re.findall(r"\d{8}-\d{6}_H06a_setfit_emrecan_emsec_(?:offe|tsat)_k\d+_s\d", (SON / "karar-H06a.md").read_text(encoding="utf-8")))
    if len(k4_ids) != 50:
        dur(f"karar-H06a.md koşum listesi {len(k4_ids)} != 50")
    refler = {}
    for s in ("offe", "tsat"):
        for k in KS:
            for sd in SEEDS:
                a = ("H06a", s, k, sd)
                mt, m = MT[a], M[a]
                if mt.get("val_bitbit") != 1:
                    dur(f"D1 val_bitbit != 1: {R[a].name}")
                rp = Path(mt["val_referans"])
                rn = rp.parent.name
                if rn != f"{rn[:15]}_H06a_setfit_emrecan_emsec_{s}_k{k}_s{sd}" or rn not in k4_ids:
                    dur(f"D1 referans uyumsuz / karar-H06a.md'de yok: {R[a].name} → {rn}")
                if rn in refler.values():
                    dur(f"D1 referans iki kez: {rn}")
                refler[a] = rn
                rm = jload(rp)
                for kk in VAL_ANAHTAR:
                    if not (mt[kk] == rm[kk] == m[kk]):
                        dur(f"D1 val bit-bit değil ({kk}) {R[a].name}: {mt[kk]!r} / {rm[kk]!r} / {m[kk]!r}")
                if m.get("secim_sha256") != rm.get("secim_sha256") or m.get("secim_sha_K4_ayni") != 1:
                    dur(f"D2 seçim sha K4 ile aynı değil: {R[a].name}")
    den["D1"] = "50/50 val_bitbit=1; val/valfs makro-F1+doğruluk test == K4 ref == kendi (==); ref karar-H06a.md'de, tekil"
    den["D2_offe_tsat"] = "50/50 secim_sha256 == K4 referansı"
    # ───────── D2 (TTC) ─────────
    oz = {(r["k"], r["seed"]): r["sha256"] for r in jload(WS / "varyantlar" / "K5_H06a_ttc" / "kshot" / "_ozet.json") if r["set"] == "ttc"}
    for k in KS:
        for sd in SEEDS:
            a = ("H06a", "ttc", k, sd)
            m = M[a]
            dosya_sha = sha256(WS / m["secim_dosyasi"])
            if not (m.get("secim_sha_ozet_ayni") == 1 and m["secim_sha256"] == oz[(k, sd)] == dosya_sha):
                dur(f"D2 TTC seçim sha uyumsuz: {R[a].name}")
            if not (M[a]["val_macro_f1"] == M[a]["valfs_macro_f1"] == MT[a]["val_macro_f1"]):
                dur(f"TTC H06a val != valfs: {R[a].name}")
            if M[a].get("kisaltilmis") != 0:
                dur(f"TTC kısaltılmış koşum: {R[a].name}")
    den["D2_ttc"] = "25/25 secim_sha_ozet_ayni=1, sha == _ozet.json == dosya sha256; val == valfs; kisaltilmis=0"
    # ───────── D3 ─────────
    kon = [d for d in RUNS.iterdir() if d.name.endswith("_kontrol_K5S_H06a_ilkk_mmpnet_ttc_k2_s0")]
    if len(kon) != 1:
        dur(f"D3 kontrol koşumu sayısı {len(kon)}")
    kon = kon[0]
    if jload(kon / ".done").get("rc") != 0:
        dur("D3 kontrol koşumu rc != 0")
    ebt = R[("EB", "ttc", 2, 0)]
    k3_ref = Path(MT[("EB", "ttc", 2, 0)]["val_referans"])
    km = jload(kon / "metrics.json")
    if km["val_macro_f1"] != jload(k3_ref)["val_macro_f1"]:
        dur("D3 kontrol val != K3 baseline_setfit_mmpnet_ttc_k2_s0")
    _, _, kt, kp = preds(kon / "preds_test.jsonl", "test")
    _, _, et, ep = preds(ebt / "preds_test.jsonl", "test")
    if not (np.array_equal(kt, et) and kp == ep):
        dur("D3 kontrol test tahmin/olasılık vektörü EB ile bit-bit değil")
    den["D3"] = f"{kon.name}: val == {k3_ref.parent.name}; test tahmin+olasılık vektörü == {ebt.name} (340/340, ==)"
    # ───────── D4 ─────────
    if any(M[("H06a", s, k, sd)].get("gpu_tasma") != 0 for s in SETLER for k in KS for sd in SEEDS):
        dur("D4 gpu_tasma > 0")
    den["D4"] = "75/75 gpu_tasma=0"
    # ───────── D5 ─────────
    e2 = [(M[("H06a", s, k, sd)].get("e2_kumulatif_sa_once"), M[("H06a", s, k, sd)]["toplam_sure_sn"])
          for s in SETLER for k in KS for sd in SEEDS]
    son = max(e2, key=lambda x: x[0])
    e2_toplam = son[0] + son[1] / 3600
    if e2_toplam > BUTCE_E2_SA:
        dur(f"D5 E2 kümülatif {e2_toplam:.2f} sa > {BUTCE_E2_SA}")
    kart_asim = sorted(R[("H06a", s, k, sd)].name for s in SETLER for k in KS for sd in SEEDS
                       if M[("H06a", s, k, sd)].get("e2_kumulatif_sa_once", 0) > BUTCE_KART_SA)
    den["D5"] = dict(e2_toplam_sa=e2_toplam, tavan_gecerli_sa=BUTCE_E2_SA, kart_tavani_sa=BUTCE_KART_SA,
                     kart_tavani_sonrasi_baslayan=kart_asim,
                     not_="tavan 7.5→9.0: konu.md TARİHLİ EK 2026-10-22 ~17:30 (TTC kuyruğu başlamadan önce)")
    print("D1–D5 GEÇTİ.", f"E2 ≈ {e2_toplam:.2f} sa (tavan {BUTCE_E2_SA}; kart {BUTCE_KART_SA} sonrası başlayan {len(kart_asim)} koşum)")

    # ───────── T: test yeniden hesap ─────────
    T, set_ids, set_y = {}, {}, {}
    for a in sorted(R):
        kol, s, k, sd = a
        C = len(HK.SETS[s][1])
        ids, y, t, pr = preds(R[a] / "preds_test.jsonl", "test")
        if s not in set_ids:
            set_ids[s], set_y[s] = ids, y
        elif ids != set_ids[s] or not np.array_equal(y, set_y[s]):
            dur(f"T test id/y uyumsuz: {R[a].name}")
        f, acc = mf1(y, t, C), float(accuracy_score(y, t))
        if f != MT[a]["test_macro_f1"] or acc != MT[a]["test_accuracy"] or len(ids) != N_TEST[s] or MT[a]["n_test"] != N_TEST[s]:
            dur(f"T test yeniden hesap birebir değil: {R[a].name}")
        T[a] = dict(f1=f, t=t, prob=np.array(pr, float))
    print("T GEÇTİ: 225/225 test makro-F1 + doğruluk preds'ten == metrics_test; id/y ortak; n_test 3528/593/340.")
    # YK maskeleri
    ykj = jload(SON / "yakin_kopya_idleri.json")
    mask = {}
    for s in SETLER:
        yk = set(ykj[SET_UZUN[s]]["test"]["yk0.8"])
        if not yk <= set(set_ids[s]):
            dur(f"YK id test dışı: {s}")
        mask[s] = np.array([i not in yk for i in set_ids[s]])
        if int(mask[s].sum()) != YK_KALAN[s]:
            dur(f"YK alt küme {s}: {int(mask[s].sum())} != {YK_KALAN[s]}")
    # TTC val (H06a ve H04 TTC test koşumlarının preds_val 'val' bölmesi)
    VP = {}
    for kol in ("H06a", "H04"):
        for k in KS:
            for sd in SEEDS:
                a = (kol, "ttc", k, sd)
                ids, y, t, _ = preds(R[a] / "preds_val.jsonl", "val")
                if mf1(y, t, 6) != M[a]["val_macro_f1"]:
                    dur(f"TTC val preds yeniden hesap birebir değil: {R[a].name}")
                VP[a] = (ids, y, t)
    vids, vy = VP[("H04", "ttc", 2, 0)][0], VP[("H04", "ttc", 2, 0)][1]
    if any(VP[a][0] != vids or not np.array_equal(VP[a][1], vy) for a in VP):
        dur("TTC val id/y uyumsuz")
    ykv = set(ykj["ttc3600"]["val"]["yk0.8"])
    vmask = np.array([i not in ykv for i in vids])
    if int(vmask.sum()) != YK_VAL_TTC:
        dur(f"TTC val YK alt küme {int(vmask.sum())} != {YK_VAL_TTC}")
    den["T"] = dict(test_yeniden_hesap="225/225 ==", ykc_n={s: int(mask[s].sum()) for s in SETLER}, ttc_val_ykc_n=int(vmask.sum()))
    print("YK GEÇTİ: 3504/577/302 test, 303 TTC val.")

    # ───────── yardımcılar ─────────
    def dv(s, metr="f1", ks=KS, kol_a="H06a", kol_b="H04", dislan=()):
        out = []
        for k in ks:
            g = []
            for sd in SEEDS:
                if (s, k, sd) in dislan:
                    continue
                if metr == "f1":
                    g.append(T[(kol_a, s, k, sd)]["f1"] - T[(kol_b, s, k, sd)]["f1"])
                elif metr == "ykc":
                    C = len(HK.SETS[s][1]); mm = mask[s]
                    g.append(mf1(set_y[s][mm], T[(kol_a, s, k, sd)]["t"][mm], C) - mf1(set_y[s][mm], T[(kol_b, s, k, sd)]["t"][mm], C))
                else:
                    g.append(M[(kol_a, s, k, sd)][metr] - M[(kol_b, s, k, sd)][metr])
            out.append(g)
        return out  # hücre grupları

    def birlestir(gruplar):
        return np.concatenate([np.asarray(g, float) for g in gruplar if len(g)])

    # ───────── Madde 1: P1 ─────────
    g1 = dv("offe") + dv("tsat")
    d1 = birlestir(g1)
    p1 = ozet_d(d1, g1)
    h06_5k = np.mean([np.mean([T[("H06a", s, k, sd)]["f1"] for sd in SEEDS]) for s in ("offe", "tsat") for k in KS])
    h04_5k = np.mean([np.mean([T[("H04", s, k, sd)]["f1"] for sd in SEEDS]) for s in ("offe", "tsat") for k in KS])
    p1.update(H06a_5k=float(h06_5k), H04_5k=float(h04_5k), delta_5k=float(h06_5k - h04_5k))
    assert abs(p1["delta_5k"] - p1["delta"]) < 1e-12
    print(f"P1: Δ={p1['delta']:+.4f} GA{p1['ga95']} p_tek={p1['p_tek']:.4g} p_iki={p1['p_iki']:.4g} +/−={p1['d_pos']}/{p1['d_neg']}")

    # ───────── Madde 2: set düzeyi ─────────
    m2 = {}
    for s in SETLER:
        g = dv(s); d = birlestir(g)
        o = ozet_d(d, g, yonler=("two-sided",), boot=False)
        o["ga95_plan_disi"] = boot_hucre(g)
        m2[s] = o
    for s, h in zip(SETLER, holm([m2[s]["p_iki"] for s in SETLER])):
        m2[s]["p_iki_holm"] = h

    # ───────── Madde 3: hücre tablosu ─────────
    hucre = []
    for s in SETLER:
        for k in KS:
            d = [T[("H06a", s, k, sd)]["f1"] - T[("H04", s, k, sd)]["f1"] for sd in SEEDS]
            h06 = float(np.mean([T[("H06a", s, k, sd)]["f1"] for sd in SEEDS]))
            h04 = float(np.mean([T[("H04", s, k, sd)]["f1"] for sd in SEEDS]))
            eb = float(np.mean([T[("EB", s, k, sd)]["f1"] for sd in SEEDS]))
            vfs = float(np.mean([M[("H06a", s, k, sd)]["valfs_macro_f1"] - M[("H04", s, k, sd)]["valfs_macro_f1"] for sd in SEEDS]))
            vt = float(np.mean([M[("H06a", s, k, sd)]["val_macro_f1"] - M[("H04", s, k, sd)]["val_macro_f1"] for sd in SEEDS]))
            hucre.append(dict(set=s, k=k, n=5, H04=h04, H06a=h06, delta=h06 - h04, d_s0=d[0], d_s1=d[1], d_s2=d[2], d_s3=d[3], d_s4=d[4],
                              d_pos=int(sum(x > 0 for x in d)), valfs_delta=vfs, tamval_delta=vt, EB_plan_disi=eb,
                              H06a_std=float(np.std([T[("H06a", s, k, sd)]["f1"] for sd in SEEDS], ddof=1)),
                              H04_std=float(np.std([T[("H04", s, k, sd)]["f1"] for sd in SEEDS], ddof=1)),
                              esik=ESIK_HUCRE.get((s, k), 0.10)))

    # ───────── ikincil ölçüler (kart "Yan etkiler"; tanımlayıcı, düzeltmesiz, iki yönlü) ─────────
    O = {}
    for a in R:
        kol, s, k, sd = a
        B = HK.bolme_oku(R[a], "test")
        O[a] = HK.olc(s, B)
        O[a]["egitim_sure_sn"] = M[a].get("egitim_sure_sn"); O[a]["gpu_bellek_tepe_mb"] = M[a].get("gpu_bellek_tepe_mb")
    OV = {}  # val (valfs + tam) — OffE k=2 seed tablosu ve bilgi
    for kol in KOL:
        for sd in SEEDS:
            for k in KS:
                a = (kol, "offe", k, sd)
                OV[a] = {b: HK.olc("offe", HK.bolme_oku(R[a], b)) for b in ("val_fewshot", "val")}

    def ikincil(metr, setler, ks=KS):
        d = np.array([O[("H06a", s, k, sd)][metr] - O[("H04", s, k, sd)][metr] for s in setler for k in ks for sd in SEEDS], float)
        a_ = np.mean([O[("H06a", s, k, sd)][metr] for s in setler for k in ks for sd in SEEDS])
        b_ = np.mean([O[("H04", s, k, sd)][metr] for s in setler for k in ks for sd in SEEDS])
        return dict(H06a=float(a_), H04=float(b_), delta=float(d.mean()), d_pos=int((d > 0).sum()), d_neg=int((d < 0).sum()),
                    p_iki=w_p(d, "two-sided")[1], n=len(d))

    ik = dict(
        ece_offe_tsat=ikincil("ece", ["offe", "tsat"]), ece_ttc=ikincil("ece", ["ttc"]), ece_uc_set=ikincil("ece", SETLER),
        offe_tahmin_OFF=ikincil("tahmin_OFF", ["offe"]),
        offe_tahmin_OFF_k={k: ikincil("tahmin_OFF", ["offe"], [k]) for k in KS},
        offe_test_onsel_OFF=float(np.mean(set_y["offe"] == 1)),
        tsat_Z1_fp_url_var=ikincil("Z1_fp_url_var", ["tsat"]),
        tsat_Z1_fp_url_var_k={k: ikincil("Z1_fp_url_var", ["tsat"], [k]) for k in KS},
        tsat_Z1_fp_url_yok=ikincil("Z1_fp_url_yok", ["tsat"]),
        tsat_f1_notr=ikincil("f1_notr", ["tsat"]), tsat_f1_notr_k={k: ikincil("f1_notr", ["tsat"], [k]) for k in KS},
        egitim_sure_sn={s: ikincil("egitim_sure_sn", [s]) for s in SETLER},
        gpu_bellek_tepe_mb={s: ikincil("gpu_bellek_tepe_mb", [s]) for s in SETLER},
        cokus={f"{kol}/{s}": int(sum(O[(kol, s, k, sd)]["cokme"] for k in KS for sd in SEEDS)) for kol in KOL for s in SETLER},
        cokus_hucre={f"{kol}/{s}/k{k}": int(sum(O[(kol, s, k, sd)]["cokme"] for sd in SEEDS)) for kol in KOL for s in SETLER for k in KS
                     if sum(O[(kol, s, k, sd)]["cokme"] for sd in SEEDS) > 0},
    )
    # seçilen OFF örneklerinin ortalama uzunluğu (bilgi; seçim dosyası K4 ile aynı — D2)
    tr = {r["id"]: r for r in HK.jl(WS / "data" / "offenseval_tr" / "train.jsonl")}
    def off_uz(kol):
        L = []
        for k in KS:
            for sd in SEEDS:
                ids = jload(R[(kol, "offe", k, sd)] / "kshot_ids.json")["ids"]
                L += [len(tr[i]["text"]) for i in ids if tr[i]["label"] == 1]
        return float(np.mean(L))
    ik["offe_secilen_OFF_ort_uzunluk"] = {"H06a": off_uz("H06a"), "H04": off_uz("H04")}

    # ───────── Madde 4: OffE k=2 ─────────
    seed_tab = []
    for sd in SEEDS:
        row = dict(seed=sd)
        for kol in ("EB", "H04", "H06a"):
            a = (kol, "offe", 2, sd)
            row[f"{kol}_test_f1"] = T[a]["f1"]; row[f"{kol}_test_tahminOFF"] = O[a]["tahmin_OFF"]; row[f"{kol}_test_cokus"] = O[a]["cokme"]
            row[f"{kol}_valfs_f1"] = M[a]["valfs_macro_f1"]; row[f"{kol}_valfs_tahminOFF"] = OV[a]["val_fewshot"]["tahmin_OFF"]
            row[f"{kol}_valfs_cokus"] = OV[a]["val_fewshot"]["cokme"]; row[f"{kol}_tamval_f1"] = M[a]["val_macro_f1"]
            row[f"{kol}_tamval_tahminOFF"] = OV[a]["val"]["tahmin_OFF"]
            row[f"{kol}_kosum"] = R[a].name
        row["d_test"] = row["H06a_test_f1"] - row["H04_test_f1"]
        row["d_valfs"] = row["H06a_valfs_f1"] - row["H04_valfs_f1"]
        row["d_tamval"] = row["H06a_tamval_f1"] - row["H04_tamval_f1"]
        seed_tab.append(row)
    g45 = dv("offe", dislan=KOTU5) + dv("tsat")
    d45 = birlestir(g45)
    if len(d45) != 45:
        dur("kötü-5 hariç n != 45")
    kotu5 = ozet_d(d45, g45, yonler=("greater",), boot=False)
    kotu5["p_iki_plan_disi"] = w_p(d45, "two-sided")[1]
    kotu5["ga95_plan_disi"] = boot_hucre(g45)
    kotu5_d = {f"{s}_k{k}_s{sd}": T[("H06a", s, k, sd)]["f1"] - T[("H04", s, k, sd)]["f1"] for (s, k, sd) in sorted(KOTU5)}

    # ───────── Madde 5: yakın-kopya duyarlılığı ─────────
    m5 = {}
    for s in SETLER:
        g = dv(s, "ykc"); d = birlestir(g)
        o = ozet_d(d, g)
        o["delta_tam"] = m2[s]["delta"]; o["fark_ykc_eksi_tam"] = o["delta"] - m2[s]["delta"]; o["n_belge"] = YK_KALAN[s]
        m5[f"{s}_test"] = o
    gv, gv_tam = [], []
    for k in KS:
        a_, b_ = [], []
        for sd in SEEDS:
            ha, hb = VP[("H06a", "ttc", k, sd)][2], VP[("H04", "ttc", k, sd)][2]
            a_.append(mf1(vy[vmask], ha[vmask], 6) - mf1(vy[vmask], hb[vmask], 6))
            b_.append(M[("H06a", "ttc", k, sd)]["val_macro_f1"] - M[("H04", "ttc", k, sd)]["val_macro_f1"])
        gv.append(a_); gv_tam.append(b_)
    o = ozet_d(birlestir(gv), gv)
    o["delta_tam"] = float(birlestir(gv_tam).mean()); o["fark_ykc_eksi_tam"] = o["delta"] - o["delta_tam"]; o["n_belge"] = YK_VAL_TTC
    m5["ttc_val"] = o

    # ───────── Madde 6: val → test ─────────
    h10 = [h for h in hucre if h["set"] in ("offe", "tsat")]
    sp = stats.spearmanr([h["tamval_delta"] for h in h10], [h["delta"] for h in h10])
    sp_fs = stats.spearmanr([h["valfs_delta"] for h in h10], [h["delta"] for h in h10])
    m6 = dict(spearman_tamval_test=dict(rho=float(sp.statistic), p=float(sp.pvalue), n=10),
              spearman_valfs_test_plan_disi=dict(rho=float(sp_fs.statistic), p=float(sp_fs.pvalue), n=10),
              ayni_isaret_tamval_test=int(sum(np.sign(h["tamval_delta"]) == np.sign(h["delta"]) for h in h10)),
              ttc=[dict(k=h["k"], val_delta=h["tamval_delta"], test_delta=h["delta"]) for h in hucre if h["set"] == "ttc"],
              ttc_5k=dict(val_delta=float(np.mean([h["tamval_delta"] for h in hucre if h["set"] == "ttc"])),
                          test_delta=m2["ttc"]["delta"]),
              offe_tsat_5k=dict(tamval_delta=float(np.mean([h["tamval_delta"] for h in h10])),
                                valfs_delta=float(np.mean([h["valfs_delta"] for h in h10])), test_delta=p1["delta"]))

    # ───────── Madde 7: TTC val ─────────
    E = KT.topla(WS, KT.EB_ONEK)
    H4V = KT.topla(WS, KT.ADAY_ONEK["H04"])
    if len(E) != 25 or len(H4V) != 25:
        dur(f"TTC val koşumları eksik EB {len(E)} H04 {len(H4V)}")
    for k in KS:
        for sd in SEEDS:
            if E[(k, sd)]["val"] != M[("EB", "ttc", k, sd)]["val_macro_f1"] or H4V[(k, sd)]["val"] != M[("H04", "ttc", k, sd)]["val_macro_f1"]:
                dur(f"TTC val K5 koşumu ≠ test koşumunun val'i (k{k} s{sd})")
    d7 = [M[("H06a", "ttc", k, sd)]["val_macro_f1"] - E[(k, sd)]["val"] for k in KS for sd in SEEDS]
    W7, p7 = w_p(d7, "greater")
    a5 = np.mean([np.mean([M[("H06a", "ttc", k, sd)]["val_macro_f1"] for sd in SEEDS]) for k in KS])
    e5 = np.mean([np.mean([E[(k, sd)]["val"] for sd in SEEDS]) for k in KS])
    h5 = np.mean([np.mean([H4V[(k, sd)]["val"] for sd in SEEDS]) for k in KS])
    d7b = [M[("H06a", "ttc", k, sd)]["val_macro_f1"] - H4V[(k, sd)]["val"] for k in KS for sd in SEEDS]
    d7h = [H4V[(k, sd)]["val"] - E[(k, sd)]["val"] for k in KS for sd in SEEDS]
    m7 = dict(H06a_5k=float(a5), EB_5k=float(e5), H04_5k=float(h5), delta_5k_vs_EB=float(a5 - e5),
              d_pos=int(sum(x > 0 for x in d7)), d_neg=int(sum(x < 0 for x in d7)), W=W7, p_tek=p7,
              etiket="genelleşti (tanımlayıcı)" if (a5 - e5 > 0 and p7 < 0.05) else "genelleşmedi (tanımlayıcı)",
              H04_ayni_kural=dict(delta_5k=float(h5 - e5), p_tek=w_p(d7h, "greater")[1]),
              H06a_eksi_H04_val=dict(delta=float(np.mean(d7b)), d_pos=int(sum(x > 0 for x in d7b)), d_neg=int(sum(x < 0 for x in d7b)),
                                     p_iki=w_p(d7b, "two-sided")[1]),
              hucre=[dict(k=k, EB=float(np.mean([E[(k, sd)]["val"] for sd in SEEDS])),
                          H04=float(np.mean([H4V[(k, sd)]["val"] for sd in SEEDS])),
                          H06a=float(np.mean([M[("H06a", "ttc", k, sd)]["val_macro_f1"] for sd in SEEDS])),
                          d_pos_vs_EB=int(sum(M[("H06a", "ttc", k, sd)]["val_macro_f1"] > E[(k, sd)]["val"] for sd in SEEDS))) for k in KS],
              eb_kosumlar=[E[(k, sd)]["run"] for k in KS for sd in SEEDS])
    # YK-hariç TTC val, aynı kural (ek 21:06 (i) ile aynı biçim; madde 5'in parçası değil → plan dışı)
    ebv = {}
    for k in KS:
        for sd in SEEDS:
            ids, y, t, _ = preds(RUNS / E[(k, sd)]["run"] / "preds_val.jsonl", "val")
            if ids != vids:
                dur("EB TTC val id sırası farklı")
            ebv[(k, sd)] = t
    d7y = [mf1(vy[vmask], VP[("H06a", "ttc", k, sd)][2][vmask], 6) - mf1(vy[vmask], ebv[(k, sd)][vmask], 6) for k in KS for sd in SEEDS]
    m7["ykc_val_plan_disi"] = dict(delta_5k=float(np.mean(d7y)), p_tek=w_p(d7y, "greater")[1])

    # ───────── Madde 8: kök rakibe karşı ─────────
    m8 = {}
    for kol in ("H06a", "H04"):
        sat = {}
        for kap in SETLER + ["uc_set"]:
            ss = SETLER if kap == "uc_set" else [kap]
            gr = [birlestir(dv(s, kol_a=kol, kol_b="EB")) for s in ss]
            d = np.concatenate(gr)
            W, p = w_p(d, "greater")
            sat[kap] = dict(n=len(d), delta=float(d.mean()), ga95=boot_ana_tablo(gr), d_pos=int((d > 0).sum()), d_neg=int((d < 0).sum()),
                            W=W, p_tek=p, p_iki=w_p(d, "two-sided")[1])
        for s, h in zip(SETLER, holm([sat[s]["p_tek"] for s in SETLER])):
            sat[s]["p_holm_3set"] = h
        m8[kol] = sat
    # yeniden üretim denetimi: H04 vs EB ana tablo (k5_test_ozet.json) ile aynı mı (Δ, W, p, GA)
    ana = {r["kapsam"]: r for r in jload(SON / "k5_test_ozet.json")["karsilastirma_tam"] if r["karsilastirma"] == "H04 vs setfit_mmpnet"}
    uyum = all(abs(round(m8["H04"][kp]["delta"], 4) - ana[kp]["delta"]) < 1e-9 and m8["H04"][kp]["W"] == ana[kp]["W"]
               and abs(round(m8["H04"][kp]["ga95"][0], 4) - ana[kp]["ci95"][0]) < 1e-9 for kp in ana)
    m8["H04_ana_tablo_ile_ayni"] = bool(uyum)
    if not uyum:
        dur("madde 8 yeniden üretim: H04 vs EB ana tabloyla aynı değil")

    # ───────── kırmızı bayrak / eşik ─────────
    bayrak = []
    if p1["delta"] > ESIK_P1:
        bayrak.append(f"İNCELE: P1 Δ {p1['delta']:+.4f} > +{ESIK_P1}")
    for h in hucre:
        if h["delta"] > h["esik"]:
            bayrak.append(f"İNCELE: hücre {h['set']} k={h['k']} Δ {h['delta']:+.4f} > +{h['esik']}")
        if h["set"] in SOTA and h["H06a"] >= SOTA[h["set"]]:
            bayrak.append(f"KIRMIZI: SOTA {h['set']} k={h['k']} H06a {h['H06a']:.4f}")
    bitbit_ayni_H04 = sum(np.array_equal(T[("H06a", s, k, sd)]["t"], T[("H04", s, k, sd)]["t"]) for s in SETLER for k in KS for sd in SEEDS)
    seed_ayni = [f"{s} k{k}" for s in SETLER for k in KS if len({T[("H06a", s, k, sd)]["f1"] for sd in SEEDS}) < 5]

    # ───────── Madde 9: sonuç cümlesi ─────────
    if p1["p_iki"] < 0.05 and p1["delta"] > 0:
        kalip = "p<0.05 ve Δ>0"
        cumle = (f"Keşifsel testte H06a, H04'ten yüksek çıktı (Δ = {100 * p1['delta']:+.2f} puan, GA %95 [{100 * p1['ga95'][0]:+.2f}, "
                 f"{100 * p1['ga95'][1]:+.2f}]). Ön-kayıt gereği ana sistem değişmedi.")
    elif p1["p_iki"] < 0.05 and p1["delta"] < 0:
        kalip = "p<0.05 ve Δ<0"
        cumle = (f"Keşifsel testte H06a, H04'ün altında kaldı (Δ = {100 * p1['delta']:+.2f} puan, GA %95 [{100 * p1['ga95'][0]:+.2f}, "
                 f"{100 * p1['ga95'][1]:+.2f}]).")
    else:
        kalip = "diğer"
        cumle = (f"Testte H04 ile H06a ayırt edilemedi (Δ = {100 * p1['delta']:+.2f} puan, GA %95 [{100 * p1['ga95'][0]:+.2f}, "
                 f"{100 * p1['ga95'][1]:+.2f}], iki yönlü Wilcoxon p = {p1['p_iki']:.3f}).")

    # ───────── yaz ─────────
    def _j(o):
        if isinstance(o, dict):
            return {str(k): _j(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [_j(v) for v in o]
        if isinstance(o, (np.floating, float)):
            return None if math.isnan(float(o)) else round(float(o), 6)
        if isinstance(o, (np.integer,)):
            return int(o)
        if isinstance(o, np.bool_):
            return bool(o)
        return o

    with open(SON / "k5s_h06a_hucre.csv", "w", encoding="utf-8", newline="") as f:
        alan = ["set", "k", "n", "H04", "H06a", "delta", "d_s0", "d_s1", "d_s2", "d_s3", "d_s4", "d_pos", "valfs_delta", "tamval_delta",
                "H04_std", "H06a_std", "esik", "EB_plan_disi"]
        w = csv.DictWriter(f, fieldnames=alan); w.writeheader()
        for h in hucre:
            w.writerow({a: (f"{h[a]:.6f}" if isinstance(h[a], float) else h[a]) for a in alan})
    with open(SON / "k5s_h06a_kosum.csv", "w", encoding="utf-8", newline="") as f:
        alan = ["set", "k", "seed", "H06a_test_f1", "H04_test_f1", "EB_test_f1", "d", "H06a_val_f1", "H06a_valfs_f1", "H04_val_f1",
                "H04_valfs_f1", "H06a_cokus", "H04_cokus", "H06a_kosum", "H04_kosum", "EB_kosum", "H06a_val_referans"]
        w = csv.DictWriter(f, fieldnames=alan); w.writeheader()
        for s in SETLER:
            for k in KS:
                for sd in SEEDS:
                    a, b, e = ("H06a", s, k, sd), ("H04", s, k, sd), ("EB", s, k, sd)
                    w.writerow(dict(set=s, k=k, seed=sd, H06a_test_f1=f"{T[a]['f1']:.6f}", H04_test_f1=f"{T[b]['f1']:.6f}",
                                    EB_test_f1=f"{T[e]['f1']:.6f}", d=f"{T[a]['f1'] - T[b]['f1']:.6f}",
                                    H06a_val_f1=f"{M[a]['val_macro_f1']:.6f}", H06a_valfs_f1=f"{M[a]['valfs_macro_f1']:.6f}",
                                    H04_val_f1=f"{M[b]['val_macro_f1']:.6f}", H04_valfs_f1=f"{M[b]['valfs_macro_f1']:.6f}",
                                    H06a_cokus=O[a]["cokme"], H04_cokus=O[b]["cokme"], H06a_kosum=R[a].name, H04_kosum=R[b].name,
                                    EB_kosum=R[e].name, H06a_val_referans=refler.get(a, "(kendi koşumu; TTC)")))
    ozet = dict(
        uretildi="scripts/k5s_h06a_analiz.py", betik_sha256=sha256(Path(__file__)),
        kart="hipotezler/H06a-K5S.md", kart_sha256_analiz_aninda=sha256(WS / "hipotezler" / "H06a-K5S.md"),
        girdi_sha256={p: sha256(SON / p) for p in ("yakin_kopya_idleri.json", "karar-H06a.md", "k5_test_ozet.json")},
        not_="KARAR YOK. Ana sistem H04 (konu.md TARİHLİ EK 2026-10-22). Tüm sayılar keşifsel/tanımlayıcı.",
        denetim=den,
        madde1_P1=p1, madde2_set=m2, madde3_hucre=hucre,
        madde4_offe_k2=dict(seed_tablosu=seed_tab, kotu5_haric=kotu5, kotu5_d=kotu5_d,
                            cokus_offe_k2={kol: int(sum(O[(kol, "offe", 2, sd)]["cokme"] for sd in SEEDS)) for kol in KOL}),
        madde5_yakin_kopya=m5, madde6_val_test=m6, madde7_ttc_val=m7, madde8_kok=m8,
        madde9=dict(kalip=kalip, cumle=cumle),
        ikincil_kart_yan_etkiler=ik,
        bayrak=dict(esik_asimi=bayrak, H06a_tahmin_vektoru_H04_ile_ayni=int(bitbit_ayni_H04), seed_ayni_hucre=seed_ayni),
    )
    with open(SON / "k5s_h06a_ozet.json", "w", encoding="utf-8") as f:
        json.dump(_j(ozet), f, ensure_ascii=False, indent=1)

    # konsol
    print(json.dumps(_j(dict(P1=p1, set=m2, kotu5=kotu5, kotu5_d=kotu5_d, yk=m5, vt=m6, ttc_val=m7, kok=m8, m9=ozet["madde9"],
                             bayrak=ozet["bayrak"], ik=ik)), ensure_ascii=False, indent=1))
    print("\nHÜCRE")
    for h in hucre:
        print(f"{h['set']:4s} k{h['k']:<2d} H04 {h['H04']:.4f} H06a {h['H06a']:.4f} Δ {h['delta']:+.4f} d "
              + " ".join(f"{h[f'd_s{i}']:+.3f}" for i in range(5)) + f" ({h['d_pos']}/5) valfsΔ {h['valfs_delta']:+.4f} tamvalΔ {h['tamval_delta']:+.4f}")
    print("\nOffE k=2")
    for r in seed_tab:
        print(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
