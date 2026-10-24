#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""e3_h07_test_analiz.py — E3 (kart `hipotezler/H07.md`, sha 167f9a5f…) A2 val + A3 test + A4 TTC tahlili. KARAR VERMEZ.

Ana sistem H04_setfit_emrecan_h02sec'tir ve bu betiğin çıktısı ne olursa olsun değişmez (konu.md TARİHLİ EK 2026-10-22, E3).
A2 val kararları (`sonuclar/karar-H07.md` K1 ÖLDÜR, `karar-H07-K2.md` K2 ÖLDÜR) betikle VERİLDİ; bu betik onları yalnız yeniden
üretir (denetim) ve DEĞİŞTİRMEZ. Test/TTC sayıları tanımlayıcıdır. Kartın "Raporlama planı (önceden sabit)" madde 1–5 ve ikincil
öngörüler (a)–(d) AYNEN uygulanır; plan dışı her sayı anahtar adında `_plan_disi` ekiyle ya da `plan_disi` altında durur.

Girdiler (salt-okunur; runs/ altına yazılmaz; model çalıştırılmaz; torch içe aktarılmaz):
  runs/* config.varyant = test_<önek>_<set>_k<k> (.done rc=0 + metrics_var + metrics_test.json); önekler:
     H01_setfit_emrecan (OffE/TSAT 50) · H07_setfit_emrecan_etksiz (75) · H07R_setfit_emrecan_etkrast (OffE/TSAT 50 + TTC k≤8 15)
     · H07T_setfit_emrecan_etksiz_tamam (tetiklenen 17) · baseline_setfit_mmpnet (75, kök) · H04_setfit_emrecan_h02sec (75)
     · H06a_setfit_emrecan_emsec (75, E2; yalnız D6 tablosunda tanımlayıcı)
  K5 TTC val koşumları (k5_ttc_karar.topla), kontrol satırları, varyantlar/H07_etiketsiz/kshot/{_ozet,_kontrol}.json,
  sonuclar/{karar-H01.md, karar-H07.md, karar-H07-K2.md, yakin_kopya_idleri.json}, data/<set>/{train,val,val_fewshot,test}.jsonl.
  rc≠0 klasörler (ör. rc=96 yetimler 20261023-060905_… / 20261023-182235_…) DIŞLANIR ve listelenir.

Ön-denetimler (biri başarısız → DUR rc=2, hiçbir çıktı yazılmaz):
  S0 kollar tam ve tekil. M5 OffE/TSAT 162 test koşumu: val_bitbit=1; val/valfs makro-F1 + doğruluk metrics_test == referans
     metrics.json == kendi metrics.json (==); referans A2 (H07/R/H07T; H07 için karar-H07.md listesinde) ya da K4 (H01; karar-H01.md),
     tekil; H07/R/H07T'de secim_sha256 == referans == _ozet.json ve kshot_ids == referans. TTC 45: val == valfs, kisaltilmis=0,
     secim_sha_ozet_ayni=1, sha == _ozet.json. M1–M3 (_kontrol.json), M4 (iki kontrol satırının bayrakları), M6 gpu_tasma=0,
     M7 E3 kümülatif süre ≤ 16 sa (konu.md TARİHLİ EK 2026-10-22 ~17:30). K4 kararları (Δ_ana) yeniden üretilir.
  T  test makro-F1 + doğruluk preds_test.jsonl'den == metrics_test; test id/y set başına ortak; YK alt kümeleri 3504/577/302 (test),
     303 (TTC val). Sızıntı: tüm k-shot id'leri ⊂ train, val/val_fewshot/test ile kesişim 0.

İstatistik (kart raporlama planı madde 1):
  d = metrik(A) − metrik(B), aynı (set,k,seed). Wilcoxon scipy.stats.wilcoxon(d, alternative=…, zero_method="wilcox"); tüm d=0 → p=1.
  Hücre-tabakalı bootstrap GA: B=10000, numpy.random.default_rng(0) (her analiz kendi taze rng'si); tabaka = (set,k), sıra set→k.
  Hodges–Lehmann: Walsh ortalamalarının (i≤j) medyanı. Holm: K1/K2 tek yönlü p'leri (val ve test ayrı aileler).
  H07T kolu tetiklenmeyen üçlülerde tanım gereği H07'dir (t_ayni=1; koşum yok) → değer H07'den alınır.
  D6 örtük tabakalama maliyeti: train önselleriyle i.i.d. etiket çekimi, her sınıfta k'ya ulaşana dek; 100.000 tekrar, (set,k) başına
  taze default_rng(0).
Kullanım (WS kökü, CPU): CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/e3_h07_test_analiz.py
Çıktı: sonuclar/e3_h07_test_ozet.json, e3_h07_hucre.csv, e3_h07_kosum.csv, e3_h07_esit_butce.csv, e3_h07_k1_sapma.csv. Çıkış: 0 · 2 DUR.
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
KSDIR = WS / "varyantlar" / "H07_etiketsiz" / "kshot"
SETLER = ["offe", "tsat", "ttc"]
OT = ["offe", "tsat"]
SET_UZUN = {"offe": "offenseval_tr", "tsat": "tsatweets", "ttc": "ttc3600"}
C_SET = {"offe": 2, "tsat": 3, "ttc": 6}
KS, SEEDS = [2, 4, 8, 16, 32], [0, 1, 2, 3, 4]
KS_R_TTC = [2, 4, 8]
KOL = {"H01": "H01_setfit_emrecan", "H07": "H07_setfit_emrecan_etksiz", "R": "H07R_setfit_emrecan_etkrast",
       "H07T": "H07T_setfit_emrecan_etksiz_tamam", "EB": "baseline_setfit_mmpnet", "H04": "H04_setfit_emrecan_h02sec",
       "H06a": "H06a_setfit_emrecan_emsec"}
KOL_OZET = {"H07": "h07", "R": "r", "H07T": "h07t"}
VAL_ANAHTAR = ["val_macro_f1", "valfs_macro_f1", "val_accuracy", "valfs_accuracy"]
N_TEST = {"offe": 3528, "tsat": 593, "ttc": 340}
YK_KALAN = {"offe": 3504, "tsat": 577, "ttc": 302}
YK_VAL_TTC = 303
BUTCE_E3_SA, BUTCE_KART_SA = 16.0, 10.0
KART_ONEK_SHA = "8fde4eabf5a8d6627cc691a64e3adcd029a5690e44057663ab8413f1287a1803"  # H07.md "## Sonuç" öncesi (özgün 167f9a5f… ile aynı önek)
B_BOOT, B_MC = 10000, 100000
# kart eşikleri ("Literatürde görülmemiş kadar iyi eşiği"; test/TTC'de aynı eşikler, tanımlayıcı)
ESIK = dict(K1_delta=0.04, K1_hucre=0.10, K2_delta=0.07, K2_hucre_k8=0.15, K2_hucre_k4_aciklama=0.15, TTC_H04_hucre=0.05)
SOTA = {"offe": 0.80, "tsat": 0.70}
# kart "Beklenen etki" bantları (puan/100)
BANT = dict(K1_val=(-0.09, -0.01), RH_val=(-0.10, -0.02), K2_val=(-0.03, 0.03),
            b_K1_test=(-0.06, 0.015), b_K2_test=(-0.03, 0.03),
            c_ttc_H07_R=(-0.01, 0.05), c_ttc_H07_EB=(-0.04, 0.03), a_k8_tamval=(-0.02, 0.03), d_e_offe_k2=(5, 10))
# kart "Beklenen etki" türetmesindeki R hücre kabaları (valfs) ve H01 hücreleri
KART_R_HUCRE = {"offe": [0.43, 0.49, 0.58, 0.60, 0.67], "tsat": [0.30, 0.42, 0.50, 0.54, 0.56]}
KART_EKSIK_OLAS = {"offe": {2: 0.42, 4: 0.18, 8: 0.03, 16: 0.001}, "tsat": {2: 0.35, 4: 0.06}}
KART_K1_SET = {"offe": -0.07, "tsat": -0.044}  # kart: "OffE ≈ −7", "TSAT ≈ −4.4" (R − H01 türetmesi; K1 merkezi ≈ −5)


def dur(msg):
    print("DUR: " + msg, file=sys.stderr)
    sys.exit(2)


def jload(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def jl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def preds(p, bolme):
    ids, y, t, pr = [], [], [], []
    for r in jl(p):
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


def boot_hucre(gruplar, B=B_BOOT, seed=0):
    rng = np.random.default_rng(seed)
    gr = [np.asarray(g, float) for g in gruplar if len(g)]
    n = sum(len(g) for g in gr)
    ort = np.zeros(B)
    for g in gr:
        ort += g[rng.integers(0, len(g), size=(B, len(g)))].sum(1)
    ort /= n
    return [float(np.percentile(ort, 2.5)), float(np.percentile(ort, 97.5))]


def ozet_d(gruplar, yonler=("greater", "two-sided")):
    d = np.concatenate([np.asarray(g, float) for g in gruplar if len(g)])
    o = dict(n=len(d), delta=float(d.mean()), medyan=float(np.median(d)), hl=hl(d),
             d_pos=int((d > 0).sum()), d_neg=int((d < 0).sum()), d_sifir=int((d == 0).sum()))
    if "greater" in yonler:
        o["W"], o["p_tek"] = w_p(d, "greater")
    if "two-sided" in yonler:
        o["W_iki"], o["p_iki"] = w_p(d, "two-sided")
    o["ga95"] = boot_hucre(gruplar)
    return o


def bantta(x, b):
    return bool(b[0] <= x <= b[1])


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


def mc_ortuk(p, k, B=B_MC, seed=0):
    """Rastgele (i.i.d., train önseli) etiketlemeyle her sınıfta ≥k örneğe ulaşmak için gereken etiket sayısı; ort, medyan, %95."""
    rng = np.random.default_rng(seed)
    p = np.asarray(p, float); C = len(p)
    L = int(math.ceil(k / p.min() * 3 + 80))
    out = np.empty(B, dtype=np.int64)
    parca = 5000
    for b0 in range(0, B, parca):
        n = min(parca, B - b0)
        while True:
            x = rng.choice(C, size=(n, L), p=p)
            gerek = np.zeros(n, dtype=np.int64)
            tamam = True
            for c in range(C):
                cum = np.cumsum(x == c, axis=1)
                ulas = cum[:, -1] >= k
                if not ulas.all():
                    tamam = False
                    break
                gerek = np.maximum(gerek, np.argmax(cum >= k, axis=1) + 1)
            if tamam:
                break
            L *= 2  # yetmedi → aynı rng akışından daha uzun dizilerle bu parçayı yeniden çek (deterministik)
        out[b0:b0 + n] = gerek
    return dict(ort=float(out.mean()), medyan=float(np.median(out)), p95=float(np.percentile(out, 95)), L=L)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass
    den = {}
    kart_sha = sha256(WS / "hipotezler" / "H07.md")
    # ───────── S0 ─────────
    R, red = kosum_topla()
    oz = jload(KSDIR / "_ozet.json")
    OZ = {(SET_UZUN_TERS[r["set"]] if r["set"] in SET_UZUN_TERS else r["set"], r["k"], r["seed"], r["kol"]): r for r in oz}
    tetik = sorted((s, k, sd) for (s, k, sd, kol), r in OZ.items() if kol == "h07t" and r.get("tetik") == 1)
    tetik_a = [t for t in tetik if t[0] in OT or t[1] <= 8]
    beklenen = set()
    for kol in ("EB", "H04", "H06a", "H07"):
        beklenen |= {(kol, s, k, sd) for s in SETLER for k in KS for sd in SEEDS}
    beklenen |= {("H01", s, k, sd) for s in OT for k in KS for sd in SEEDS}
    beklenen |= {("R", s, k, sd) for s in OT for k in KS for sd in SEEDS} | {("R", "ttc", k, sd) for k in KS_R_TTC for sd in SEEDS}
    beklenen |= {("H07T",) + t for t in tetik_a}
    if set(R) != beklenen:
        dur(f"eksik {sorted(beklenen - set(R))[:6]} / fazla {sorted(set(R) - beklenen)[:6]}")
    sayim = {kol: sum(1 for a in R if a[0] == kol) for kol in KOL}
    e3_ot = sum(1 for a in R if a[0] in ("H01", "H07", "R", "H07T") and a[1] in OT)
    e3_ttc = sum(1 for a in R if a[0] in ("H07", "R", "H07T") and a[1] == "ttc")
    if (e3_ot, e3_ttc) != (162, 45):
        dur(f"E3 test koşum sayısı {e3_ot}/{e3_ttc} != 162/45")
    den["S0"] = dict(kosum=sayim, e3_offe_tsat=e3_ot, e3_ttc=e3_ttc, tetik_h07t=len(tetik), tetik_kapsam_A3_A4=len(tetik_a),
                     dislanan_rc_degil_0=red)
    print(f"S0 GEÇTİ: {sayim}; E3 OffE/TSAT {e3_ot}, TTC {e3_ttc}. Dışlanan: {[r['kosum'] for r in red]}")

    M, MT = {}, {}
    for a, d in R.items():
        M[a], MT[a] = jload(d / "metrics.json"), jload(d / "metrics_test.json")

    # ───────── M5 ─────────
    def ids_in(p, pat):
        return set(re.findall(pat, p.read_text(encoding="utf-8")))
    h01_ids = ids_in(SON / "karar-H01.md", r"\d{8}-\d{6}_H01_setfit_emrecan_(?:offe|tsat)_k\d+_s\d")
    h07_ids = ids_in(SON / "karar-H07.md", r"\d{8}-\d{6}_H07_setfit_emrecan_etksiz_(?:offe|tsat)_k\d+_s\d")
    if len(h01_ids) != 50 or len(h07_ids) != 50:
        dur(f"karar listeleri {len(h01_ids)}/{len(h07_ids)} != 50")
    refler, REF = {}, {}
    for a in sorted(R):
        kol, s, k, sd = a
        if s == "ttc" or kol not in ("H01", "H07", "R", "H07T"):
            continue
        mt, m = MT[a], M[a]
        if mt.get("val_bitbit") != 1:
            dur(f"M5 val_bitbit != 1: {R[a].name}")
        rp = Path(mt["val_referans"])
        rn = rp.parent.name
        if rn != f"{rn[:15]}_{KOL[kol]}_{s}_k{k}_s{sd}":
            dur(f"M5 referans adı uyumsuz: {R[a].name} → {rn}")
        if kol == "H01" and rn not in h01_ids:
            dur(f"M5 H01 referansı karar-H01.md'de yok: {rn}")
        if kol == "H07" and rn not in h07_ids:
            dur(f"M5 H07 referansı karar-H07.md'de yok: {rn}")
        rd = RUNS / rn
        rc_ = jload(rd / "config.json"); rdn = jload(rd / ".done")
        if rdn.get("rc") != 0 or rc_.get("asama") not in (2, 3) or rc_.get("varyant") != f"{KOL[kol]}_{s}_k{k}":
            dur(f"M5 referans geçersiz (rc/aşama/varyant): {rn}")
        if rn in refler.values():
            dur(f"M5 referans iki kez: {rn}")
        refler[a] = rn
        rm = jload(rd / "metrics.json")
        for kk in VAL_ANAHTAR:
            if not (mt[kk] == rm[kk] == m[kk]):
                dur(f"M5 val bit-bit değil ({kk}) {R[a].name}: {mt[kk]!r} / {rm[kk]!r} / {m[kk]!r}")
        if kol in KOL_OZET:
            o = OZ[(s, k, sd, KOL_OZET[kol])]
            if not (m["secim_sha256"] == rm["secim_sha256"] == o["sha256"]):
                dur(f"M5 seçim sha uyumsuz: {R[a].name}")
            if jload(R[a] / "kshot_ids.json") != jload(rd / "kshot_ids.json"):
                dur(f"M5 kshot_ids referansla aynı değil: {R[a].name}")
        REF[a] = rm
    den["M5"] = dict(offe_tsat=f"{len(refler)}/162 val_bitbit=1; val/valfs makro-F1 + doğruluk test == referans == kendi (==); "
                               "referans A2/K4 (karar-H01.md / karar-H07.md), tekil; H07/R/H07T seçim sha == ref == _ozet, kshot_ids == ref")
    if len(refler) != 162:
        dur(f"M5 {len(refler)} != 162")
    # TTC
    for a in sorted(R):
        kol, s, k, sd = a
        if s != "ttc" or kol not in KOL_OZET:
            continue
        m = M[a]
        o = OZ[(s, k, sd, KOL_OZET[kol])]
        if not (m.get("secim_sha_ozet_ayni") == 1 and m["secim_sha256"] == o["sha256"] == sha256(WS / m["secim_dosyasi"])):
            dur(f"TTC seçim sha uyumsuz: {R[a].name}")
        if not (m["val_macro_f1"] == m["valfs_macro_f1"] == MT[a]["val_macro_f1"]) or m.get("kisaltilmis") != 0:
            dur(f"TTC val≠valfs ya da kısaltılmış: {R[a].name}")
    den["TTC_gecerlilik"] = "45/45 secim_sha == _ozet == dosya; val == valfs; kisaltilmis=0"
    # M1–M3 (A0) ve M4
    kon = jload(KSDIR / "_kontrol.json")
    if not (kon["M1_gecti"] and kon["M2_gecti"] and kon["M3_gecti"] and kon["onbellek_gecti"] and kon["on_denetim_gecti"]):
        dur("A0 _kontrol.json M1–M3 geçmedi")
    # Kart üstü değişmemiş olmalı: tam sha == A0 anındaki sha (167f9a5f…) YA DA Sonuç bölümü doldurulduktan sonra "## Sonuç" öncesi
    # önek sha'sı == özgün kartın aynı öneki (8fde4eab…; 2026-10-24 tahlilcinin Sonuç doldurmasından önce ölçüldü).
    _kb = (WS / "hipotezler" / "H07.md").read_bytes()
    _onek = hashlib.sha256(_kb[:_kb.index("## Sonuç (koşumdan SONRA".encode("utf-8"))]).hexdigest()
    if not (kon["kart_sha256"] == kart_sha or _onek == KART_ONEK_SHA):
        dur("kart üstü değişmiş: tam sha _kontrol.json'dan ve önek sha KART_ONEK_SHA'dan farklı")
    den["kart"] = dict(tam_sha=kart_sha, A0_sha=kon["kart_sha256"], onek_sha=_onek, onek_ayni=_onek == KART_ONEK_SHA)
    den["M1_M3"] = dict(M1=kon["M1_gecti"], M2=kon["M2_gecti"], M3=kon["M3_gecti"], onbellek=kon["onbellek_gecti"],
                        on_denetim=kon["on_denetim_gecti"], zaman=kon["zaman"],
                        M1_permute_bayt_ayni=kon["M1"]["permute"]["bayt_ayni"], M1_sabit_bayt_ayni=kon["M1"]["sabit"]["bayt_ayni"])
    m4 = {}
    for ad, bay in (("20261023-015659_kontrol_H07_tabakali_offe_k8_s0", ["metrik_ayni_ref", "metrik4_ayni_ref", "tahmin_ayni_ref", "kshot_ayni_ref"]),
                    ("20261023-213011_kontrol_H07_tabakali_mmpnet_ttc_k2_s0",
                     ["metrik_ayni_ref", "metrik4_ayni_ref", "tahmin_ayni_ref", "kshot_ayni_ref", "tahmin_testte_ayni_ref"])):
        km = jload(RUNS / ad / "metrics.json")
        if jload(RUNS / ad / ".done").get("rc") != 0 or any(km.get(b) != 1 for b in bay):
            dur(f"M4 kontrol satırı bayrağı: {ad}")
        m4[ad] = dict(ref=km.get("ref_run"), ref_test=km.get("ref_test_run"), bayraklar={b: km[b] for b in bay})
    den["M4"] = m4
    # M6
    e3_runs = [a for a in R if a[0] in ("H01", "H07", "R", "H07T")]
    if any(M[a].get("gpu_tasma") != 0 for a in e3_runs):
        dur("M6 gpu_tasma > 0")
    den["M6"] = f"{len(e3_runs)}/{len(e3_runs)} gpu_tasma=0 (E3 test/TTC koşumları)"
    # M7
    e3_sure, e3_say = 0.0, 0
    for d in RUNS.iterdir():
        cp, dp = d / "config.json", d / ".done"
        if not (cp.exists() and dp.exists()):
            continue
        c = jload(cp)
        if c.get("hipotez") == "H07" or str(c.get("kuyruk", "")).startswith("e3-H07"):
            e3_sure += jload(dp).get("sure_sn") or 0.0; e3_say += 1
    e3_sa = e3_sure / 3600
    if e3_sa > BUTCE_E3_SA:
        dur(f"M7 E3 {e3_sa:.2f} sa > {BUTCE_E3_SA}")
    den["M7"] = dict(e3_toplam_sa=e3_sa, kosum_klasoru=e3_say, tavan_gecerli_sa=BUTCE_E3_SA, kart_tavani_sa=BUTCE_KART_SA,
                     not_="tavan 10/11 → 16 sa, kırpma sırası uygulanmaz: konu.md TARİHLİ EK 2026-10-22 ~17:30")
    print(f"M1–M7 GEÇTİ. E3 ≈ {e3_sa:.2f} sa ({e3_say} klasör; tavan {BUTCE_E3_SA}).")

    # ───────── T: test yeniden hesap + sızıntı ─────────
    T, set_ids, set_y = {}, {}, {}
    for a in sorted(R):
        kol, s, k, sd = a
        C = C_SET[s]
        ids, y, t, pr = preds(R[a] / "preds_test.jsonl", "test")
        if s not in set_ids:
            set_ids[s], set_y[s] = ids, y
        elif ids != set_ids[s] or not np.array_equal(y, set_y[s]):
            dur(f"T test id/y uyumsuz: {R[a].name}")
        f, acc = mf1(y, t, C), float(accuracy_score(y, t))
        if f != MT[a]["test_macro_f1"] or acc != MT[a]["test_accuracy"] or len(ids) != N_TEST[s] or MT[a]["n_test"] != N_TEST[s]:
            dur(f"T test yeniden hesap birebir değil: {R[a].name}")
        T[a] = dict(f1=f, t=t, prob=np.array(pr, float), cokus=int(np.bincount(t, minlength=C).max() / len(t) > 0.90))
    print(f"T GEÇTİ: {len(T)}/{len(T)} test makro-F1 + doğruluk preds'ten == metrics_test; id/y ortak.")
    bolme_id = {}
    for s in SETLER:
        bolme_id[s] = {b: {r["id"] for r in jl(WS / "data" / SET_UZUN[s] / f"{b}.jsonl")} for b in ("train", "val", "val_fewshot", "test")}
    siz = 0
    for a in R:
        s = a[1]
        kid = set(jload(R[a] / "kshot_ids.json")["ids"])
        if not kid <= bolme_id[s]["train"]:
            dur(f"sızıntı: k-shot id train dışı {R[a].name}")
        siz += len(kid & (bolme_id[s]["val"] | bolme_id[s]["val_fewshot"] | bolme_id[s]["test"]))
    if siz:
        dur(f"sızıntı: k-shot ∩ val/valfs/test = {siz}")
    den["sizinti"] = f"{len(R)} koşumun k-shot id'leri ⊂ train; val/val_fewshot/test kesişimi 0"
    ykj = jload(SON / "yakin_kopya_idleri.json")
    mask = {}
    for s in SETLER:
        yk = set(ykj[SET_UZUN[s]]["test"]["yk0.8"])
        mask[s] = np.array([i not in yk for i in set_ids[s]])
        if int(mask[s].sum()) != YK_KALAN[s]:
            dur(f"YK alt küme {s}: {int(mask[s].sum())} != {YK_KALAN[s]}")
    # TTC val (H07/R/H07T/H04/EB test koşumlarının preds_val 'val' bölmesi)
    VP = {}
    for a in R:
        if a[1] != "ttc" or a[0] == "H06a":
            continue
        ids, y, t, _ = preds(R[a] / "preds_val.jsonl", "val")
        if mf1(y, t, 6) != M[a]["val_macro_f1"]:
            dur(f"TTC val preds yeniden hesap birebir değil: {R[a].name}")
        VP[a] = (ids, y, t)
    vref = VP[("H07", "ttc", 2, 0)]
    if any(v[0] != vref[0] or not np.array_equal(v[1], vref[1]) for v in VP.values()):
        dur("TTC val id/y uyumsuz")
    ykv = set(ykj["ttc3600"]["val"]["yk0.8"])
    vmask = np.array([i not in ykv for i in vref[0]])
    vy = vref[1]
    if int(vmask.sum()) != YK_VAL_TTC:
        dur(f"TTC val YK {int(vmask.sum())} != {YK_VAL_TTC}")
    den["T"] = dict(test_yeniden_hesap=f"{len(T)}/{len(T)} ==", ykc_n={s: int(mask[s].sum()) for s in SETLER}, ttc_val_ykc_n=int(vmask.sum()))
    print("YK GEÇTİ: 3504/577/302 test, 303 TTC val; sızıntı 0.")

    # ───────── değer erişimi ─────────
    def anahtar(kol, s, k, sd):
        if kol == "H07T" and (s, k, sd) not in tetik:
            return ("H07", s, k, sd)  # t_ayni=1: tanım gereği aynı eğitim kümesi
        return (kol, s, k, sd)

    def deger(kol, s, k, sd, metr):
        a = anahtar(kol, s, k, sd)
        if metr == "test":
            return T[a]["f1"]
        if metr == "test_yk":
            mm = mask[s]
            return mf1(set_y[s][mm], T[a]["t"][mm], C_SET[s])
        if metr == "valfs":
            return M[a]["valfs_macro_f1"]
        if metr == "tamval":
            return M[a]["val_macro_f1"]
        if metr == "ttcval_yk":
            return mf1(vy[vmask], VP[a][2][vmask], 6)
        raise KeyError(metr)

    def gr(kol_a, kol_b, setler, metr, ks=KS, secici=None):
        out = []
        for s in setler:
            for k in ks:
                g = [deger(kol_a, s, k, sd, metr) - deger(kol_b, s, k, sd, metr) for sd in SEEDS
                     if secici is None or secici(s, k, sd)]
                out.append(g)
        return out

    def karsilastir(kol_a, kol_b, setler, metr, ks=KS, yonler=("greater", "two-sided"), set_kirilim=True):
        o = ozet_d(gr(kol_a, kol_b, setler, metr, ks), yonler)
        if set_kirilim and len(setler) > 1:
            o["set"] = {s: ozet_d(gr(kol_a, kol_b, [s], metr, ks), yonler) for s in setler}
        return o

    # ───────── K4 kararlarının yeniden üretimi (denetim; DEĞİŞTİRİLMEZ) ─────────
    K1v = karsilastir("H07", "H01", OT, "valfs")
    K2v = karsilastir("H07", "R", OT, "valfs")
    RHv = karsilastir("R", "H01", OT, "valfs")
    if round(K1v["delta"], 4) != -0.1103 or round(K2v["delta"], 4) != 0.0351:
        dur(f"K4 karar Δ yeniden üretilemedi: {K1v['delta']} / {K2v['delta']}")
    den["K4_yeniden"] = dict(K1_delta=K1v["delta"], K1_p=K1v["p_tek"], K2_delta=K2v["delta"], K2_p=K2v["p_tek"],
                             not_="karar-H07.md (−0.1103, p=1) ve karar-H07-K2.md (+0.0351, p=0.06316) ile aynı; kararlar değişmez")
    print(f"K4 yeniden: K1 {K1v['delta']:+.4f} p={K1v['p_tek']:.4g}; K2 {K2v['delta']:+.4f} p={K2v['p_tek']:.4g}")

    # ───────── Madde 1: A2 val ─────────
    A2 = dict(K1=K1v, K2=K2v, R_H01=RHv,
              K1_tamval=karsilastir("H07", "H01", OT, "tamval"), K2_tamval=karsilastir("H07", "R", OT, "tamval"),
              R_H01_tamval=karsilastir("R", "H01", OT, "tamval"))
    for kk, h in zip(("K1", "K2"), holm([K1v["p_tek"], K2v["p_tek"]])):
        A2[kk]["p_tek_holm"] = h
    A2["H07T_H01_plan_disi"] = karsilastir("H07T", "H01", OT, "valfs")
    A2["H06a_H07_plan_disi"] = karsilastir("H06a", "H07", OT, "valfs", yonler=("two-sided",))
    # ───────── Madde 2: A3 test ─────────
    K1t = karsilastir("H07", "H01", OT, "test")
    K2t = karsilastir("H07", "R", OT, "test")
    A3 = dict(K1=K1t, K2=K2t, R_H01=karsilastir("R", "H01", OT, "test"),
              H07_EB=karsilastir("H07", "EB", OT, "test"),
              H07T_H01_plan_disi=karsilastir("H07T", "H01", OT, "test"),
              H07_H04_plan_disi=karsilastir("H07", "H04", OT, "test", yonler=("two-sided",)),
              H01_EB_plan_disi=karsilastir("H01", "EB", OT, "test", yonler=("two-sided",)))
    for kk, h in zip(("K1", "K2"), holm([K1t["p_tek"], K2t["p_tek"]])):
        A3[kk]["p_tek_holm"] = h
    A3["H07_EB_govde_karisikligi"] = ("H07 gövdesi emrecan@7e10e2fb, kök SetFit-mmpnet gövdesi paraphrase-multilingual-mpnet; fark = "
                                      "etiketsiz seçim + gövde değişikliği birlikte (ayrıştırılamaz). H01 − EB (aynı seçim mantığı, gövde farkı) "
                                      "plan dışı satırda verilir.")
    # ───────── Madde 3: A4 TTC ─────────
    A4 = dict(H07_R=karsilastir("H07", "R", ["ttc"], "test", ks=KS_R_TTC),
              H07_EB=karsilastir("H07", "EB", ["ttc"], "test"),
              H07_H04=karsilastir("H07", "H04", ["ttc"], "test"),
              H07T_H07_k2_plan_disi=karsilastir("H07T", "H07", ["ttc"], "test", ks=[2]),
              R_EB_k8_plan_disi=karsilastir("R", "EB", ["ttc"], "test", ks=KS_R_TTC, yonler=("two-sided",)))
    # ön-kayıt madde 3 kuralı TTC val (kök'e karşı); EB val = K5 val koşumları
    E = KT.topla(WS, KT.EB_ONEK)
    H4V = KT.topla(WS, KT.ADAY_ONEK["H04"])
    if len(E) != 25 or len(H4V) != 25:
        dur(f"TTC val koşumları eksik EB {len(E)} H04 {len(H4V)}")
    for k in KS:
        for sd in SEEDS:
            if E[(k, sd)]["val"] != M[("EB", "ttc", k, sd)]["val_macro_f1"] or H4V[(k, sd)]["val"] != M[("H04", "ttc", k, sd)]["val_macro_f1"]:
                dur(f"TTC val K5 koşumu ≠ test koşumunun val'i (k{k} s{sd})")
    d3 = [M[("H07", "ttc", k, sd)]["val_macro_f1"] - E[(k, sd)]["val"] for k in KS for sd in SEEDS]
    W3, p3 = w_p(d3, "greater")
    a5 = np.mean([np.mean([M[("H07", "ttc", k, sd)]["val_macro_f1"] for sd in SEEDS]) for k in KS])
    e5 = np.mean([np.mean([E[(k, sd)]["val"] for sd in SEEDS]) for k in KS])
    h5 = np.mean([np.mean([H4V[(k, sd)]["val"] for sd in SEEDS]) for k in KS])
    d3h = [H4V[(k, sd)]["val"] - E[(k, sd)]["val"] for k in KS for sd in SEEDS]
    ebv = {}
    for k in KS:
        for sd in SEEDS:
            ids, y, t, _ = preds(RUNS / E[(k, sd)]["run"] / "preds_val.jsonl", "val")
            if ids != vref[0]:
                dur("EB TTC val id sırası farklı")
            ebv[(k, sd)] = t
    d3y = [mf1(vy[vmask], VP[("H07", "ttc", k, sd)][2][vmask], 6) - mf1(vy[vmask], ebv[(k, sd)][vmask], 6) for k in KS for sd in SEEDS]
    W3y, p3y = w_p(d3y, "greater")
    A4["madde3_ttc_val"] = dict(
        H07_5k=float(a5), EB_5k=float(e5), delta_5k=float(a5 - e5), d_pos=int(sum(x > 0 for x in d3)), d_neg=int(sum(x < 0 for x in d3)),
        W=W3, p_tek=p3, HL=hl(d3), ga95=boot_hucre([[M[("H07", "ttc", k, sd)]["val_macro_f1"] - E[(k, sd)]["val"] for sd in SEEDS] for k in KS]),
        etiket="genelleşti (tanımlayıcı)" if (a5 - e5 > 0 and p3 < 0.05) else "genelleşmedi (tanımlayıcı)",
        H04_ayni_kural_baglam=dict(delta_5k=float(h5 - e5), p_tek=w_p(d3h, "greater")[1]),
        hucre=[dict(k=k, EB=float(np.mean([E[(k, sd)]["val"] for sd in SEEDS])),
                    H07=float(np.mean([M[("H07", "ttc", k, sd)]["val_macro_f1"] for sd in SEEDS])),
                    H04=float(np.mean([H4V[(k, sd)]["val"] for sd in SEEDS])),
                    d_pos=int(sum(M[("H07", "ttc", k, sd)]["val_macro_f1"] > E[(k, sd)]["val"] for sd in SEEDS))) for k in KS],
        ykc=dict(delta=float(np.mean(d3y)), W=W3y, p_tek=p3y, n_belge=YK_VAL_TTC,
                 etiket="genelleşti (tanımlayıcı)" if (np.mean(d3y) > 0 and p3y < 0.05) else "genelleşmedi (tanımlayıcı)"),
        eb_val_kosumlari=[E[(k, sd)]["run"] for k in KS for sd in SEEDS])
    # TTC val H07 − R (k≤8) tanımlayıcı (plan dışı)
    A4["H07_R_ttcval_plan_disi"] = ozet_d([[M[("H07", "ttc", k, sd)]["val_macro_f1"] - M[("R", "ttc", k, sd)]["val_macro_f1"] for sd in SEEDS]
                                           for k in KS_R_TTC])
    # yakın-kopya duyarlılığı
    YKd = {}
    for ad, (ka, kb, setler, ks) in {"K1": ("H07", "H01", OT, KS), "K2": ("H07", "R", OT, KS), "R_H01": ("R", "H01", OT, KS),
                                     "H07_EB_offe_tsat": ("H07", "EB", OT, KS), "ttc_H07_R": ("H07", "R", ["ttc"], KS_R_TTC),
                                     "ttc_H07_EB": ("H07", "EB", ["ttc"], KS), "ttc_H07_H04": ("H07", "H04", ["ttc"], KS)}.items():
        o = karsilastir(ka, kb, setler, "test_yk", ks)
        tam = karsilastir(ka, kb, setler, "test", ks, set_kirilim=False)
        o["delta_tam"] = tam["delta"]; o["fark_ykc_eksi_tam"] = o["delta"] - tam["delta"]
        o["n_belge"] = {s: YK_KALAN[s] for s in setler}
        YKd[ad] = o
    YKd["ttc_val_madde3"] = dict(A4["madde3_ttc_val"]["ykc"], delta_tam=A4["madde3_ttc_val"]["delta_5k"],
                                 fark_ykc_eksi_tam=A4["madde3_ttc_val"]["ykc"]["delta"] - A4["madde3_ttc_val"]["delta_5k"])

    # ───────── koşum düzeyi bayraklar ─────────
    KAR = {}
    for a in R:
        if (R[a] / "karisiklik.json").exists():
            KAR[a] = jload(R[a] / "karisiklik.json")

    def valfs_cokus(a):
        km = KAR[a]["valfs"]
        col = np.array(km).sum(0)
        return int(col.max() / col.sum() > 0.90)

    def sinif_say(a):
        if "sinif_sayim" in M[a]:
            return [int(x) for x in str(M[a]["sinif_sayim"]).split(",")]
        return None

    # ───────── ikincil öngörüler ─────────
    # (a) tam-val
    hk8 = gr("H07", "H01", OT, "tamval", ks=[8, 16, 32])
    a_k8 = float(np.mean(np.concatenate([np.asarray(g) for g in hk8])))
    hucre_tamval = {f"{s}_k{k}": float(np.mean([deger("H07", s, k, sd, "tamval") - deger("H01", s, k, sd, "tamval") for sd in SEEDS]))
                    for s in OT for k in KS}
    a_hucre_bantta = {kk: bantta(v, BANT["a_k8_tamval"]) for kk, v in hucre_tamval.items() if int(kk.split("_k")[1]) >= 8}
    og_a = dict(
        delta_tamval=A2["K1_tamval"]["delta"], delta_valfs=K1v["delta"],
        oran_tamval_valfs=abs(A2["K1_tamval"]["delta"]) / abs(K1v["delta"]),
        kosul1_tuttu=bool(abs(A2["K1_tamval"]["delta"]) < abs(K1v["delta"]) / 2),
        k8ust_havuz_delta=a_k8, k8ust_bant=BANT["a_k8_tamval"], kosul2_havuz_tuttu=bantta(a_k8, BANT["a_k8_tamval"]),
        k8ust_hucre_delta=hucre_tamval, kosul2_hucre_bantta=a_hucre_bantta,
        kosul2_hucre_bantta_sayi=f"{sum(a_hucre_bantta.values())}/{len(a_hucre_bantta)}",
        not_="Kart 'k ≥ 8'de tam-val Δ ∈ [−2,+3]' ifadesi havuzlu (30 üçlü) ve hücre-bazlı okunabilir; ikisi de verilir. "
             "Ana okuma havuzlu (kartın diğer bantları da toplu Δ üzerinden)")
    og_a["tuttu"] = bool(og_a["kosul1_tuttu"] and og_a["kosul2_havuz_tuttu"])
    # (b)
    og_b = dict(K1_test=K1t["delta"], K1_bant=BANT["b_K1_test"], K1_tuttu=bantta(K1t["delta"], BANT["b_K1_test"]),
                K2_test=K2t["delta"], K2_bant=BANT["b_K2_test"], K2_tuttu=bantta(K2t["delta"], BANT["b_K2_test"]))
    # (c)
    og_c = dict(H07_R=A4["H07_R"]["delta"], H07_R_bant=BANT["c_ttc_H07_R"], H07_R_tuttu=bantta(A4["H07_R"]["delta"], BANT["c_ttc_H07_R"]),
                H07_EB=A4["H07_EB"]["delta"], H07_EB_bant=BANT["c_ttc_H07_EB"],
                H07_EB_tuttu=bantta(A4["H07_EB"]["delta"], BANT["c_ttc_H07_EB"]))
    # (d) H07T: tetiklenen OffE/TSAT üçlüleri
    tet_ot = [t for t in tetik if t[0] in OT]
    og_d = {}
    for metr in ("test", "valfs", "tamval"):
        L = np.array([deger("H01", *t, metr) - deger("H07", *t, metr) for t in tet_ot])
        G = np.array([deger("H07T", *t, metr) - deger("H07", *t, metr) for t in tet_ot])
        og_d[metr] = dict(n=len(tet_ot), kayip_H01_eksi_H07=float(L.mean()), kazanc_H07T_eksi_H07=float(G.mean()),
                          geri_alinan_oran=(float(G.mean() / L.mean()) if L.mean() > 0 else None),
                          tuttu=(bool(L.mean() > 0 and G.mean() >= 0.5 * L.mean()) if L.mean() > 0 else None),
                          kosum_bazinda_yari_geri=int(sum((li > 0 and gi >= 0.5 * li) for li, gi in zip(L, G))),
                          kosum_bazinda_kayip_var=int((L > 0).sum()),
                          uclu={f"{t[0]}_k{t[1]}_s{t[2]}": dict(kayip=float(li), kazanc=float(gi)) for t, li, gi in zip(tet_ot, L, G)})
    e_offe_k2 = [OZ[("offe", 2, sd, "h07t")]["ek_etiket"] for sd in SEEDS if ("offe", 2, sd) in tetik]
    e_offe_k2_hepsi = [OZ[("offe", 2, sd, "h07t")]["ek_etiket"] for sd in SEEDS]
    og_d["e_offe_k2"] = dict(tetiklenen=e_offe_k2, ortanca=float(np.median(e_offe_k2)), bant=BANT["d_e_offe_k2"],
                             tuttu=bantta(float(np.median(e_offe_k2)), BANT["d_e_offe_k2"]),
                             bes_seed_ortanca_plan_disi=float(np.median(e_offe_k2_hepsi)),
                             not_="H07T yalnız tetiklenen üçlülerde koşulur (D3-P1) → e ortancası tetiklenenler üzerinden; "
                                  "s4 tetiklenmedi (e=0) ve dahil edilirse ortanca 4 (bandın altı)")
    og_d["tuttu"] = og_d["test"]["tuttu"]
    og_d["ttc_H07T_H07_k2"] = A4["H07T_H07_k2_plan_disi"]
    og_val = dict(K1=dict(delta=K1v["delta"], bant=BANT["K1_val"], tuttu=bantta(K1v["delta"], BANT["K1_val"])),
                  R_H01=dict(delta=RHv["delta"], bant=BANT["RH_val"], tuttu=bantta(RHv["delta"], BANT["RH_val"])),
                  K2=dict(delta=K2v["delta"], bant=BANT["K2_val"], tuttu=bantta(K2v["delta"], BANT["K2_val"])))
    # bileşim yön öngörüleri (1)–(5) (kart "Yan etkiler"; A0 train bilgisi + test Z1)
    def oz_say(s, kol, ks):
        rs = [OZ[(s, k, sd, kol)] for k in ks for sd in SEEDS]
        return rs
    tr_tsat = {r["id"]: r for r in jl(WS / "data" / "tsatweets" / "train.jsonl")}
    def url_pay(kol):
        n = u = 0
        for k in KS:
            for sd in SEEDS:
                for i in jload(KSDIR / OZ[("tsat", k, sd, kol)]["dosya"])["ids"]:
                    if tr_tsat[i]["label"] == 2:
                        n += 1; u += int(bool(re.search(r"\bURL\b", tr_tsat[i]["text"])))
        return u / n
    def pay(s, kol, c):
        rs = oz_say(s, kol, KS)
        return sum(r["sinif_sayim"][c] for r in rs) / sum(r["n"] for r in rs)
    def eksik(s, kol, ks):
        return sum(r["eksik_sinif"] for r in oz_say(s, kol, ks))
    Otest = {}
    for a in R:
        if a[0] in ("H01", "H07", "R", "H07T", "EB") and a[1] in OT:
            Otest[a] = HK.olc(a[1], HK.bolme_oku(R[a], "test"))
    z1 = lambda kol: float(np.mean([Otest[anahtar(kol, "tsat", k, sd)]["Z1_fp_url_var"] for k in KS for sd in SEEDS]))
    url_h, url_r = url_pay("h07"), url_pay("r")
    og_bil = {
        "1_R_eksik_k4alt": dict(deger=eksik("offe", "r", [2, 4]) + eksik("tsat", "r", [2, 4]), bant=[2, 9], analitik=5.3),
        "2_H07_offe_OFF_payi": dict(H07=pay("offe", "h07", 1), R=pay("offe", "r", 1), esik=0.193,
                                    eksik_H07=eksik("offe", "h07", KS), eksik_R=eksik("offe", "r", KS)),
        "3_H07_tsat_pos_payi": dict(H07=pay("tsat", "h07", 2), R=pay("tsat", "r", 2),
                                    eksik_H07=eksik("tsat", "h07", KS), eksik_R=eksik("tsat", "r", KS)),
        "4_ttc_k2_eksik": dict(H07=eksik("ttc", "h07", [2]), R=eksik("ttc", "r", [2])),
        "5_Z1": dict(secilen_pos_URL_payi_H07=url_h, secilen_pos_URL_payi_R=url_r,
                     test_fp_url_var_H07=z1("H07"), test_fp_url_var_R=z1("R"), test_fp_url_var_H01=z1("H01")),
    }
    b = og_bil
    b["1_R_eksik_k4alt"]["tuttu"] = bool(2 <= b["1_R_eksik_k4alt"]["deger"] <= 9)
    b["2_H07_offe_OFF_payi"]["tuttu"] = bool(b["2_H07_offe_OFF_payi"]["H07"] <= 0.193 and b["2_H07_offe_OFF_payi"]["eksik_H07"] >= b["2_H07_offe_OFF_payi"]["eksik_R"])
    b["3_H07_tsat_pos_payi"]["tuttu"] = bool(b["3_H07_tsat_pos_payi"]["H07"] > b["3_H07_tsat_pos_payi"]["R"] and b["3_H07_tsat_pos_payi"]["eksik_H07"] <= b["3_H07_tsat_pos_payi"]["eksik_R"])
    b["4_ttc_k2_eksik"]["tuttu"] = bool(b["4_ttc_k2_eksik"]["H07"] < b["4_ttc_k2_eksik"]["R"])
    b["5_Z1"]["tuttu"] = bool(url_h > url_r and z1("H07") > z1("R"))

    # ───────── madde 5 (görev): K1 val büyüklük sapması mekanizması ─────────
    sap_rows = []
    for s in OT:
        for k in KS:
            row = dict(set=s, k=k)
            for kol in ("H01", "R", "H07"):
                row[f"{kol}_valfs"] = float(np.mean([deger(kol, s, k, sd, "valfs") for sd in SEEDS]))
                row[f"{kol}_tamval"] = float(np.mean([deger(kol, s, k, sd, "tamval") for sd in SEEDS]))
                row[f"{kol}_test"] = float(np.mean([deger(kol, s, k, sd, "test") for sd in SEEDS]))
                row[f"{kol}_sabit"] = int(sum(M[(kol, s, k, sd)].get("egitilemedi", 0) == 1 for sd in SEEDS))
                row[f"{kol}_valfs_cokus_egitilmis"] = int(sum(valfs_cokus((kol, s, k, sd)) and M[(kol, s, k, sd)].get("egitilemedi", 0) != 1
                                                              for sd in SEEDS))
                row[f"{kol}_test_cokus_egitilmis"] = int(sum(T[(kol, s, k, sd)]["cokus"] and M[(kol, s, k, sd)].get("egitilemedi", 0) != 1
                                                             for sd in SEEDS))
                if kol != "H01":
                    row[f"{kol}_eksik_sinif_egitilmis"] = int(sum(M[(kol, s, k, sd)].get("eksik_sinif_sayisi", 0) > 0
                                                                  and M[(kol, s, k, sd)].get("egitilemedi", 0) != 1 for sd in SEEDS))
                # azınlık/zayıf sınıf tahmin payı (valfs dengeli: ideal 1/C)
                cidx = 1 if s == "offe" else 1  # OffE: OFF; TSAT: notr
                row[f"{kol}_valfs_tahmin_{'OFF' if s == 'offe' else 'notr'}"] = float(np.mean(
                    [np.array(KAR[(kol, s, k, sd)]["valfs"]).sum(0)[cidx] / np.array(KAR[(kol, s, k, sd)]["valfs"]).sum() for sd in SEEDS]))
                row[f"{kol}_tamval_tahmin_{'OFF' if s == 'offe' else 'notr'}"] = float(np.mean(
                    [np.array(KAR[(kol, s, k, sd)]["val"]).sum(0)[cidx] / np.array(KAR[(kol, s, k, sd)]["val"]).sum() for sd in SEEDS]))
                row[f"{kol}_test_tahmin_{'OFF' if s == 'offe' else 'notr'}"] = float(np.mean([np.mean(T[(kol, s, k, sd)]["t"] == cidx) for sd in SEEDS]))
            row["kart_R_valfs_kabasi"] = KART_R_HUCRE[s][KS.index(k)]
            row["H07_eksi_H01_valfs"] = row["H07_valfs"] - row["H01_valfs"]
            row["R_eksi_H01_valfs"] = row["R_valfs"] - row["H01_valfs"]
            row["R_eksi_kart_kabasi"] = row["R_valfs"] - row["kart_R_valfs_kabasi"]
            row["H07_eksi_H01_test"] = row["H07_test"] - row["H01_test"]
            row["H07_eksi_H01_tamval"] = row["H07_tamval"] - row["H01_tamval"]
            sap_rows.append(row)
    # ayrıştırma: K1 valfs Δ'nın dejenere (sabit + valfs-çöküş) H07 koşumlarından gelen payı
    def ayristir(metr, cokus_fn):
        tum, deg, nd = [], [], []
        for s in OT:
            for k in KS:
                for sd in SEEDS:
                    a = ("H07", s, k, sd)
                    d = deger("H07", s, k, sd, metr) - deger("H01", s, k, sd, metr)
                    tum.append(d)
                    (deg if (M[a].get("egitilemedi") == 1 or cokus_fn(a)) else nd).append(d)
        n = len(tum)
        return dict(delta=float(np.mean(tum)), n_dejenere=len(deg), katki_dejenere=float(sum(deg) / n), katki_saglam=float(sum(nd) / n),
                    delta_yalniz_saglam=float(np.mean(nd)) if nd else None, delta_yalniz_dejenere=float(np.mean(deg)) if deg else None)
    ayr = dict(valfs=ayristir("valfs", valfs_cokus), test=ayristir("test", lambda a: bool(T[a]["cokus"])))
    for s in OT:
        for metr in ("valfs", "test"):
            ayr[f"{metr}_{s}"] = dict(delta=float(np.mean([deger("H07", s, k, sd, metr) - deger("H01", s, k, sd, metr) for k in KS for sd in SEEDS])))
    # OffE: OFF gözlenen (≥1) ve eğitilmiş H07/R koşumları — kartın "dengeli valfs cezası 4–6 puan" varsayımının ölçümü
    ceza = {}
    for kol in ("H07", "R"):
        for kgrup, ks in (("k2_8", [2, 4, 8]), ("k16_32", [16, 32]), ("tum", KS)):
            ds = [deger(kol, "offe", k, sd, "valfs") - deger("H01", "offe", k, sd, "valfs") for k in ks for sd in SEEDS
                  if M[(kol, "offe", k, sd)].get("egitilemedi") != 1 and sinif_say((kol, "offe", k, sd))[1] >= 1]
            dt = [deger(kol, "offe", k, sd, "test") - deger("H01", "offe", k, sd, "test") for k in ks for sd in SEEDS
                  if M[(kol, "offe", k, sd)].get("egitilemedi") != 1 and sinif_say((kol, "offe", k, sd))[1] >= 1]
            ceza[f"{kol}_{kgrup}"] = dict(n=len(ds), valfs_delta=float(np.mean(ds)), test_delta=float(np.mean(dt)))
    # eğitim OFF payı ↔ valfs tahmin-OFF (OffE, eğitilmiş H07+R+H01)
    xs, ys, ys_t = [], [], []
    for kol in ("H07", "R", "H01"):
        for k in KS:
            for sd in SEEDS:
                a = (kol, "offe", k, sd)
                if M[a].get("egitilemedi") == 1:
                    continue
                ss = sinif_say(a) or [k, k]
                xs.append(ss[1] / sum(ss))
                km = np.array(KAR[a]["valfs"]); ys.append(km.sum(0)[1] / km.sum())
                ys_t.append(float(np.mean(T[a]["t"] == 1)))
    sp = stats.spearmanr(xs, ys)
    sp_t = stats.spearmanr(xs, ys_t)
    val_onsel = {s: None for s in OT}
    for s in OT:
        vids = jl(WS / "data" / SET_UZUN[s] / "val.jsonl")
        val_onsel[s] = float(np.mean([r["label"] == 1 for r in vids]))
    test_onsel = {s: float(np.mean(set_y[s] == 1)) for s in OT}
    k1_sapma = dict(
        K1_valfs=K1v["delta"], bant=BANT["K1_val"], bant_alt_ucuna_uzaklik=K1v["delta"] - BANT["K1_val"][0],
        set_kirilim={s: dict(gozlenen=ayr[f"valfs_{s}"]["delta"], kart_turetme=KART_K1_SET[s],
                             fark=ayr[f"valfs_{s}"]["delta"] - KART_K1_SET[s]) for s in OT},
        ayristirma=ayr, offe_ceza_olcum=ceza, kart_ceza_varsayimi="4–6 puan (OFF var ama azınlıksa)",
        spearman_egitim_OFF_payi_valfs_tahmin_OFF=dict(rho=float(sp.statistic), p=float(sp.pvalue), n=len(xs)),
        spearman_egitim_OFF_payi_test_tahmin_OFF=dict(rho=float(sp_t.statistic), p=float(sp_t.pvalue), n=len(xs)),
        offe_OFF_onseli=dict(valfs=0.5, tamval=val_onsel["offe"], test=test_onsel["offe"]),
        kart_eksik_olasilik=KART_EKSIK_OLAS)

    # ───────── kırmızı bayrak taraması ─────────
    bay = []
    def hucre_ort(kol, s, k, metr):
        return float(np.mean([deger(kol, s, k, sd, metr) for sd in SEEDS]))
    for etik, metr in (("val", "valfs"), ("test", "test")):
        K1x, K2x = (K1v, K2v) if metr == "valfs" else (K1t, K2t)
        if K1x["delta"] > ESIK["K1_delta"]:
            bay.append(f"İNCELE ({etik}): K1 Δ {K1x['delta']:+.4f} > +{ESIK['K1_delta']}")
        if K2x["delta"] > ESIK["K2_delta"]:
            bay.append(f"İNCELE ({etik}): K2 Δ {K2x['delta']:+.4f} > +{ESIK['K2_delta']}")
        for s in OT:
            for k in KS:
                d1 = hucre_ort("H07", s, k, metr) - hucre_ort("H01", s, k, metr)
                d2 = hucre_ort("H07", s, k, metr) - hucre_ort("R", s, k, metr)
                if d1 > ESIK["K1_hucre"]:
                    bay.append(f"İNCELE ({etik}): H07−H01 hücre {s} k={k} {d1:+.4f}")
                if k >= 8 and d2 > ESIK["K2_hucre_k8"]:
                    bay.append(f"İNCELE ({etik}): H07−R hücre {s} k={k} {d2:+.4f}")
                if k <= 4 and d2 > ESIK["K2_hucre_k4_aciklama"]:
                    acik = sum(deger("H07", s, k, sd, metr) - deger("R", s, k, sd, metr) for sd in SEEDS
                               if M[("R", s, k, sd)].get("eksik_sinif_sayisi", 0) > 0) / 5
                    if acik < d2 / 2:
                        bay.append(f"İNCELE ({etik}): H07−R hücre {s} k={k} {d2:+.4f}, R eksik-sınıf açıklaması {acik:+.4f} < yarısı")
                for kol in ("H01", "R", "H07", "H07T"):
                    if hucre_ort(kol, s, k, metr) >= SOTA[s]:
                        bay.append(f"KIRMIZI ({etik}): SOTA {kol} {s} k={k} {hucre_ort(kol, s, k, metr):.4f}")
    for k in KS:
        dh = hucre_ort("H07", "ttc", k, "test") - hucre_ort("H04", "ttc", k, "test")
        if dh > ESIK["TTC_H04_hucre"]:
            bay.append(f"İNCELE (TTC test): H07−H04 hücre k={k} {dh:+.4f} > +{ESIK['TTC_H04_hucre']}")
    # TTC: K2 hücre eşikleri (aynı eşikler) — k=8 tavan, k≤4 açıklama
    for k in KS_R_TTC:
        d2 = hucre_ort("H07", "ttc", k, "test") - hucre_ort("R", "ttc", k, "test")
        if (k >= 8 and d2 > ESIK["K2_hucre_k8"]) or (k <= 4 and d2 > ESIK["K2_hucre_k4_aciklama"]):
            bay.append(f"İNCELE (TTC test): H07−R hücre k={k} {d2:+.4f}")
    # TTC: K2 toplu eşiği (kart "Test/TTC (tanımlayıcı): aynı eşikler" → Δ(H07 − R) > +7.0 → İNCELE), test ve aynı koşumların val'i
    for etik, oo in (("TTC test", A4["H07_R"]), ("TTC val", A4["H07_R_ttcval_plan_disi"])):
        if oo["delta"] > ESIK["K2_delta"]:
            bay.append(f"İNCELE ({etik}): H07−R (k≤8, 15 üçlü) Δ {oo['delta']:+.4f} > +{ESIK['K2_delta']} (kart K2 eşiği)")

    # ───────── A2 val aşama-3 beklenti kuralları (kuyruk e3-H07-val-v2; kapı raporu üretilmemişti) — yeniden değerlendirme ─────────
    #   Beklenti dosyası DEĞİŞTİRİLMEZ; kurallar A2 val koşumlarının (M5 referansları) değerleriyle aynen uygulanır.
    bkl = jload(WS / "kuyruk" / "e3-H07-val-v2.beklenti.json")
    ters = {v: kk for kk, v in KOL.items()}
    def vkey(vn):
        m_ = re.fullmatch(r"(.+)_(offe|tsat)_k(\d+)", vn)
        return ters[m_.group(1)], m_.group(2), int(m_.group(3))
    def vdeg(vn):
        kol, s, k = vkey(vn)
        return [REF[(kol, s, k, sd)]["valfs_macro_f1"] for sd in SEEDS if (kol, s, k, sd) in REF]
    a2_kural = []
    for r_ in bkl["asama"]["3"]["kurallar"]:
        t_ = r_["tur"]
        if t_ == "aralik":
            v_ = vdeg(r_["varyant"]); o_ = float(np.mean(v_))
            a2_kural.append(dict(tur=t_, varyant=r_["varyant"], n=len(v_), ort=o_, alt=r_["alt"], ust=r_["ust"],
                                 seviye="OK" if r_["alt"] <= o_ <= r_["ust"] else "İHLAL", kaynak=r_.get("kaynak", "")[:160]))
        elif t_ == "tavan":
            fark_ = float(np.mean(vdeg(r_["varyant"])) - np.mean(vdeg(r_["referans"])))
            a2_kural.append(dict(tur=t_, varyant=r_["varyant"], referans=r_["referans"], fark=fark_, en_cok=r_["en_cok"],
                                 seviye="OK" if fark_ <= r_["en_cok"] else "İHLAL"))
        elif t_ == "ikincil_aralik":
            kotu = [f"{kk[0]}_{kk[1]}_k{kk[2]}_s{kk[3]}" for kk, rm_ in REF.items() if kk[0] in ("H07", "R", "H07T")
                    and ("varyant" not in r_ or r_["varyant"] == f"{KOL[kk[0]]}_{kk[1]}_k{kk[2]}")
                    and r_["metrik"] in rm_ and not (r_["alt"] <= float(rm_[r_["metrik"]]) <= r_["ust"])]
            a2_kural.append(dict(tur=t_, metrik=r_["metrik"], alt=r_["alt"], ust=r_["ust"], ihlal_kosum=kotu,
                                 seviye="OK" if not kotu else "İHLAL"))
        elif t_ == "sonlu":
            ok_ = all(math.isfinite(rm_["valfs_macro_f1"]) for rm_ in REF.values())
            a2_kural.append(dict(tur=t_, seviye="OK" if ok_ else "İHLAL"))
        elif t_ == "min_kosum":
            a2_kural.append(dict(tur=t_, n=r_["n"], seviye="OK"))
    a2_ihlal = [x for x in a2_kural if x["seviye"] == "İHLAL"]
    for x in a2_ihlal:
        bay.append(f"İHLAL (A2 val aşama-3 beklenti, yeniden değerlendirme): {x.get('varyant', x.get('metrik'))} "
                   f"{x.get('ort', x.get('fark'))} ∉ [{x.get('alt')}, {x.get('ust', x.get('en_cok'))}] — {x.get('kaynak', '')[:90]}")
    # ───────── TTC H07−R İNCELE teşhisi (yalnız var olan dosyalardan; yeni koşum yok) ─────────
    TTC_SINIF = HK.SETS["ttc"][1]
    kayit = []
    for kol in ("H07", "R"):
        for k in KS_R_TTC:
            for sd in SEEDS:
                a = (kol, "ttc", k, sd)
                ss = sinif_say(a)
                p_ = np.array(ss, float) / sum(ss)
                ent = float(-(p_[p_ > 0] * np.log(p_[p_ > 0])).sum() / np.log(6))
                kayit.append(dict(kol=kol, k=k, seed=sd, sinif_sayim=ss, n_tekil=int(sum(x == 1 for x in ss)), n_min=int(min(ss)),
                                  entropi=ent, test=T[a]["f1"], val=M[a]["val_macro_f1"],
                                  p0_sutun_genisletme=M[a].get("p0_sutun_genisletme"), eksik=M[a].get("eksik_sinif_sayisi"),
                                  n_train=M[a]["n_train"], metrik_sinif_tam=M[a].get("metrik_sinif_tam"),
                                  sinif_f1=[MT[a][f"test_f1_{c}"] for c in TTC_SINIF]))
    rk = [x for x in kayit if x["kol"] == "R"]
    sp_vt = stats.spearmanr([x["val"] for x in rk], [x["test"] for x in rk])
    tes = dict(R_eksik_sinif_toplam=int(sum(x["eksik"] for x in rk)), R_p0_sutun_genisletme_toplam=int(sum(x["p0_sutun_genisletme"] or 0 for x in rk)),
               R_n_train_kC=bool(all(x["n_train"] == 6 * x["k"] for x in rk)), R_metrik_sinif_tam=bool(all(x["metrik_sinif_tam"] == 1 for x in rk)),
               R_val_test_spearman=dict(rho=float(sp_vt.statistic), p=float(sp_vt.pvalue)),
               R_val_ort=float(np.mean([x["val"] for x in rk])), R_test_ort=float(np.mean([x["test"] for x in rk])),
               R_offe_tsat_R_H01_test=A3["R_H01"]["delta"],
               M1_ttc_etiket_permute_degisen=kon["M1"]["permute"]["degisen_etiket_sayisi"]["ttc3600"])
    kutu = [(1, 1), (2, 2), (3, 4), (5, 8), (9, 99)]
    sf = {}
    for kol in ("H07", "R", "birlikte"):
        for lo, hi in kutu:
            v = [f for x in kayit if kol in (x["kol"], "birlikte") for n, f in zip(x["sinif_sayim"], x["sinif_f1"]) if lo <= n <= hi]
            sf[f"{kol}_n{lo}-{hi}"] = dict(n=len(v), f1_ort=float(np.mean(v)) if v else None)
    zc = np.load(WS / "varyantlar" / "H07_etiketsiz" / "cache" / "ttc3600_emrecan7e10e2fb_L256.npz", allow_pickle=False)
    cid = [str(x) for x in zc["ids"]]; Ec = zc["emb"].astype(np.float64)
    Ec /= np.linalg.norm(Ec, axis=1, keepdims=True)
    tr_ttc = {r["id"]: r["label"] for r in jl(WS / "data" / "ttc3600" / "train.jsonl")}
    yc = np.array([tr_ttc[i] for i in cid])
    merk = np.stack([Ec[yc == c].mean(0) for c in range(6)]); merk /= np.linalg.norm(merk, axis=1, keepdims=True)
    pos = {i: j for j, i in enumerate(cid)}
    for x in kayit:
        ids = jload(R[(x["kol"], "ttc", x["k"], x["seed"])] / "kshot_ids.json")["ids"]
        if not all(i in pos for i in ids):
            dur("TTC teşhis: seçilen id önbellekte yok")
        S = Ec[[pos[i] for i in ids]] @ merk.T
        yy = np.array([tr_ttc[i] for i in ids])
        x["tipiklik"] = float(np.mean(S[np.arange(len(ids)), yy]))
        x["merkez_isabet"] = float(np.mean(S.argmax(1) == yy))
    tip = {f"{kol}_k{k}": dict(tipiklik=float(np.mean([x["tipiklik"] for x in kayit if x["kol"] == kol and x["k"] == k])),
                               merkez_isabet=float(np.mean([x["merkez_isabet"] for x in kayit if x["kol"] == kol and x["k"] == k])),
                               n_tekil_ort=float(np.mean([x["n_tekil"] for x in kayit if x["kol"] == kol and x["k"] == k])),
                               entropi_ort=float(np.mean([x["entropi"] for x in kayit if x["kol"] == kol and x["k"] == k])),
                               test_ort=float(np.mean([x["test"] for x in kayit if x["kol"] == kol and x["k"] == k])))
           for kol in ("H07", "R") for k in KS_R_TTC}
    k4 = [x for x in kayit if x["k"] <= 4]
    Y = np.array([x["test"] for x in k4])
    def ols(cols):
        X = np.array([[1.0, float(x["k"] == 4)] + [float(c(x)) for c in cols] for x in k4])
        b_, *_ = np.linalg.lstsq(X, Y, rcond=None)
        return [float(v) for v in b_]
    b1 = ols([lambda x: x["n_tekil"], lambda x: x["kol"] == "H07"])
    b2 = ols([lambda x: x["entropi"], lambda x: x["kol"] == "H07"])
    b3 = ols([lambda x: x["n_tekil"], lambda x: x["merkez_isabet"], lambda x: x["kol"] == "H07"])
    sp_is = stats.spearmanr([x["merkez_isabet"] for x in k4], Y)
    sp_tk = stats.spearmanr([x["n_tekil"] for x in k4], Y)
    ttc_teshis = dict(
        tesisat=tes, sinif_f1_sinif_sayisina_gore=sf,
        ols_k4alt_n_tekil=dict(n=len(k4), n_tekil=b1[2], kol_H07=b1[3]),
        ols_k4alt_entropi=dict(n=len(k4), entropi=b2[2], kol_H07=b2[3]),
        ols_k4alt_n_tekil_isabet=dict(n=len(k4), n_tekil=b3[2], merkez_isabet=b3[3], kol_H07=b3[4]),
        spearman_k4alt_merkez_isabet_test=dict(rho=float(sp_is.statistic), p=float(sp_is.pvalue), n=len(k4)),
        spearman_k4alt_n_tekil_test=dict(rho=float(sp_tk.statistic), p=float(sp_tk.pvalue), n=len(k4)),
        havuz_birlesimi_merkez_isabet=float(np.mean((Ec @ merk.T).argmax(1) == yc)), tipiklik=tip,
        kosum=kayit,
        yakin_kopya_H07_R=YKd["ttc_H07_R"]["delta"], val_ayni_kosum_H07_R=A4["H07_R_ttcval_plan_disi"]["delta"],
        not_="Sınıf merkezleri train havuz birleşiminden (etiket yalnız analizde); seçimde etiket kullanılmadığı M1 (TTC 2262 permüte etiket, "
             "150/150 bayt aynı) ile kanıtlı. OLS n=20 (k≤4), tanımlayıcı; nedensellik iddiası değil.")
    # bit-bit aynı tahmin vektörleri (kollar arası, aynı üçlü)
    ayni = []
    for (ka, kb) in (("H07", "R"), ("H07", "H01"), ("R", "H01"), ("H07T", "H07"), ("H07", "EB"), ("H07", "H04")):
        for a in R:
            if a[0] != ka:
                continue
            bkey = (kb,) + a[1:]
            if bkey not in R:
                continue
            if np.array_equal(T[a]["t"], T[bkey]["t"]):
                ayni.append(dict(kollar=f"{ka}={kb}", uclu=f"{a[1]}_k{a[2]}_s{a[3]}", a=R[a].name, b=R[bkey].name,
                                 a_sabit=int(M[a].get("egitilemedi", 0) == 1), b_sabit=int(M[bkey].get("egitilemedi", 0) == 1),
                                 a_cokus=T[a]["cokus"], b_cokus=T[bkey]["cokus"],
                                 olasilik_ayni=bool(np.array_equal(T[a]["prob"], T[bkey]["prob"]))))
    ayni_dejenere_degil = [x for x in ayni if not ((x["a_sabit"] or x["a_cokus"]) and (x["b_sabit"] or x["b_cokus"]))]
    if ayni_dejenere_degil:
        bay.append(f"İNCELE: dejenere olmayan bit-bit aynı tahmin vektörü {len(ayni_dejenere_degil)}")
    # seed-aynı hücre (test), dejenere muafiyetiyle
    seed_ayni = []
    for kol in ("H01", "H07", "R"):
        for s in SETLER:
            for k in KS:
                ks_ = [sd for sd in SEEDS if (kol, s, k, sd) in R]
                for i in range(len(ks_)):
                    for j in range(i + 1, len(ks_)):
                        a, b_ = (kol, s, k, ks_[i]), (kol, s, k, ks_[j])
                        if np.array_equal(T[a]["t"], T[b_]["t"]):
                            dej = all(M[x].get("egitilemedi", 0) == 1 or T[x]["cokus"] for x in (a, b_))
                            seed_ayni.append(dict(kol=kol, hucre=f"{s}_k{k}", seedler=[a[3], b_[3]], dejenere=bool(dej)))
    if any(not x["dejenere"] for x in seed_ayni):
        bay.append("İNCELE: dejenere olmayan seed-aynı test tahmini")
    # şans altı: test makro-F1 < en kötü sabit tahmincinin test makro-F1'i (anti-öğrenme)
    sabit_f1 = {}
    for s in SETLER:
        C = C_SET[s]
        sabit_f1[s] = [mf1(set_y[s], np.full(len(set_y[s]), c), C) for c in range(C)]
    sans_alti = [R[a].name for a in R if T[a]["f1"] < min(sabit_f1[a[1]]) - 1e-12]
    cogunluk_alti = {kol: sum(1 for a in R if a[0] == kol and T[a]["f1"] < max(sabit_f1[a[1]]) - 1e-12) for kol in KOL}
    if sans_alti:
        bay.append(f"İNCELE: en kötü sabit tahmincinin altında {len(sans_alti)} koşum")
    bayrak = dict(esik_ve_sota=bay, bitbit_ayni_tahmin=ayni, bitbit_ayni_dejenere_degil=ayni_dejenere_degil, seed_ayni_test=seed_ayni,
                  sabit_tahminci_test_f1=sabit_f1, en_kotu_sabit_alti=sans_alti, cogunluk_sabitinin_alti_kosum=cogunluk_alti,
                  sizinti=den["sizinti"], yakin_kopya="bkz. yakin_kopya (fark_ykc_eksi_tam)")

    # ───────── D6: eşit etiket bütçesi tablosu ─────────
    onsel = {}
    for s in SETLER:
        ytr = np.array([r["label"] for r in jl(WS / "data" / SET_UZUN[s] / "train.jsonl")])
        onsel[s] = (np.bincount(ytr, minlength=C_SET[s]) / len(ytr)).tolist()
    d6 = []
    MC = {}
    for s in SETLER:
        C = C_SET[s]
        for k in KS:
            MC[(s, k)] = mc_ortuk(onsel[s], k)
            for kol in ("H01", "EB", "H07", "R", "H07T", "H04", "H06a"):
                sds = [sd for sd in SEEDS if anahtar(kol, s, k, sd) in R]
                if len(sds) != 5:
                    continue
                if kol == "H07T" and not any((s, k, sd) in tetik for sd in SEEDS):
                    continue  # bu (set,k)'da H07T = H07 (hiç tetik yok) → ayrı satır yok
                yv = [deger(kol, s, k, sd, "test") for sd in SEEDS]
                if kol in ("H07", "R"):
                    xg = [k * C] * 5; tip = "gerçek (k·C)"
                elif kol == "H07T":
                    xg = [M[anahtar(kol, s, k, sd)]["gercek_etiket_sayisi"] for sd in SEEDS]; tip = "gerçek (k·C + e)"
                elif kol in ("H01", "EB"):
                    xg = [k * C] * 5; tip = "nominal (k·C; örtük tabakalama)"
                else:
                    xg = [10 * k * C] * 5; tip = "etiketli havuz (10·k·C)"
                row = dict(set=s, k=k, kol=kol, x_tipi=tip, x_etiket_ort=float(np.mean(xg)), x_etiket_min=int(min(xg)), x_etiket_max=int(max(xg)),
                           nominal_kC=k * C, test_f1_ort=float(np.mean(yv)), test_f1_std=float(np.std(yv, ddof=1)), n=5,
                           test_f1_seedler=";".join(f"{v:.6f}" for v in yv))
                if kol in ("H01", "EB"):
                    row.update(ortuk_maliyet_ort=MC[(s, k)]["ort"], ortuk_maliyet_medyan=MC[(s, k)]["medyan"], ortuk_maliyet_p95=MC[(s, k)]["p95"],
                               ortuk_kat=MC[(s, k)]["ort"] / (k * C))
                if s in OT and kol in ("H01", "H07", "R", "H07T", "H04", "H06a"):
                    row["valfs_ort"] = float(np.mean([deger(kol, s, k, sd, "valfs") for sd in SEEDS]))
                    row["tamval_ort"] = float(np.mean([deger(kol, s, k, sd, "tamval") for sd in SEEDS]))
                if s == "ttc" and kol != "H06a":
                    vv = [M[anahtar(kol, s, k, sd)]["val_macro_f1"] for sd in SEEDS]
                    row["tamval_ort"] = float(np.mean(vv))
                d6.append(row)
    # set başına 5-k özet (D6 tablo satırı)
    d6_ozet = {}
    for s in SETLER:
        for kol in ("H01", "EB", "H07", "R", "H07T", "H04", "H06a"):
            rr = [r for r in d6 if r["set"] == s and r["kol"] == kol]
            if kol == "H07T":
                # 5-k ortalaması: tetiklenmeyen (set,k)'larda H07T = H07
                ks_ok = [k for k in KS if all(anahtar("H07T", s, k, sd) in R for sd in SEEDS)]
                if s == "ttc":
                    ks_ok = [k for k in KS]
                yy = [np.mean([deger("H07T", s, k, sd, "test") for sd in SEEDS]) for k in ks_ok]
                xx = [np.mean([M[anahtar("H07T", s, k, sd)]["gercek_etiket_sayisi"] for sd in SEEDS]) for k in ks_ok]
                d6_ozet[f"{s}/{kol}"] = dict(k_sayisi=len(ks_ok), test_f1_5k=float(np.mean(yy)), x_ort=[float(v) for v in xx])
            elif rr:
                d6_ozet[f"{s}/{kol}"] = dict(k_sayisi=len(rr), test_f1_5k=float(np.mean([r["test_f1_ort"] for r in rr])),
                                             x_ort=[r["x_etiket_ort"] for r in rr])

    # ───────── hücre tablosu (madde 1 val + madde 2/3 test) ─────────
    hucre = []
    for s in SETLER:
        for k in KS:
            row = dict(set=s, k=k)
            for kol in ("H01", "R", "H07", "H07T", "H06a", "EB", "H04"):
                if all(anahtar(kol, s, k, sd) in R for sd in SEEDS):
                    row[f"{kol}_test"] = hucre_ort(kol, s, k, "test")
                    row[f"{kol}_test_std"] = float(np.std([deger(kol, s, k, sd, "test") for sd in SEEDS], ddof=1))
                    if s in OT:
                        row[f"{kol}_valfs"] = hucre_ort(kol, s, k, "valfs")
                        row[f"{kol}_tamval"] = hucre_ort(kol, s, k, "tamval")
                    elif kol != "H06a":
                        row[f"{kol}_tamval"] = float(np.mean([M[anahtar(kol, s, k, sd)]["val_macro_f1"] for sd in SEEDS]))
            for kol in ("H07", "R", "H07T"):
                if all(anahtar(kol, s, k, sd) in R for sd in SEEDS):
                    row[f"{kol}_sabit"] = int(sum(M[anahtar(kol, s, k, sd)].get("egitilemedi", 0) == 1 for sd in SEEDS))
                    row[f"{kol}_test_cokus"] = int(sum(T[anahtar(kol, s, k, sd)]["cokus"] for sd in SEEDS))
            for (ka, kb) in (("H07", "H01"), ("H07", "R"), ("R", "H01"), ("H07", "EB"), ("H07", "H04"), ("H07T", "H01")):
                if all(anahtar(ka, s, k, sd) in R and anahtar(kb, s, k, sd) in R for sd in SEEDS):
                    dd = [deger(ka, s, k, sd, "test") - deger(kb, s, k, sd, "test") for sd in SEEDS]
                    row[f"d_{ka}_{kb}_test"] = float(np.mean(dd)); row[f"dpos_{ka}_{kb}_test"] = int(sum(x > 0 for x in dd))
                    if s in OT:
                        row[f"d_{ka}_{kb}_valfs"] = float(np.mean([deger(ka, s, k, sd, "valfs") - deger(kb, s, k, sd, "valfs") for sd in SEEDS]))
            hucre.append(row)

    # ───────── ikincil (kart "Yan etkiler"; test, tanımlayıcı, düzeltmesiz, iki yönlü) ─────────
    def ikincil(metr, kol_a, kol_b, setler, ks=KS):
        d = np.array([Otest[anahtar(kol_a, s, k, sd)][metr] - Otest[anahtar(kol_b, s, k, sd)][metr] for s in setler for k in ks for sd in SEEDS])
        return dict(A=float(np.mean([Otest[anahtar(kol_a, s, k, sd)][metr] for s in setler for k in ks for sd in SEEDS])),
                    B=float(np.mean([Otest[anahtar(kol_b, s, k, sd)][metr] for s in setler for k in ks for sd in SEEDS])),
                    delta=float(d.mean()), d_pos=int((d > 0).sum()), d_neg=int((d < 0).sum()), p_iki=w_p(d, "two-sided")[1], n=len(d))
    ik = {}
    for (ka, kb) in (("H07", "H01"), ("H07", "R")):
        ik[f"{ka}_vs_{kb}"] = dict(ece_offe_tsat=ikincil("ece", ka, kb, OT), offe_tahmin_OFF=ikincil("tahmin_OFF", ka, kb, ["offe"]),
                                   tsat_f1_notr=ikincil("f1_notr", ka, kb, ["tsat"]), tsat_Z1_fp_url_var=ikincil("Z1_fp_url_var", ka, kb, ["tsat"]),
                                   offe_f1_OFF=ikincil("f1_OFF", ka, kb, ["offe"]))
    ik["test_onsel"] = test_onsel
    ik["cokus_test"] = {f"{kol}/{s}": int(sum(T[anahtar(kol, s, k, sd)]["cokus"] for k in KS for sd in SEEDS if anahtar(kol, s, k, sd) in R))
                        for kol in ("H01", "R", "H07", "H07T", "EB", "H04") for s in SETLER}
    ik["sabit_tahminci"] = {f"{kol}/{s}": int(sum(M[anahtar(kol, s, k, sd)].get("egitilemedi", 0) == 1 for k in KS for sd in SEEDS
                                                  if anahtar(kol, s, k, sd) in R)) for kol in ("R", "H07", "H07T") for s in SETLER}
    ik["egitim_sure_sn"] = {f"{kol}/{s}": float(np.mean([M[anahtar(kol, s, k, sd)]["egitim_sure_sn"] for k in KS for sd in SEEDS
                                                         if anahtar(kol, s, k, sd) in R])) for kol in ("H01", "R", "H07") for s in SETLER
                            if any(anahtar(kol, s, k, sd) in R for k in KS for sd in SEEDS)}

    # ───────── madde 5: sonuç cümlesi eşlemesi (önceden sabit; KARAR A2 val'den) ─────────
    c_k1 = (f"Etiketsiz seçim (H07), tabakalı rastgeleyi (H01) nominal eşit bütçede geçemedi: val (dengeli valfs) Δ = "
            f"{100 * K1v['delta']:+.2f} puan, GA %95 [{100 * K1v['ga95'][0]:+.2f}, {100 * K1v['ga95'][1]:+.2f}], tek yönlü Wilcoxon p = "
            f"{K1v['p_tek']:.3g} (K1 ÖLDÜR, keşifsel).")
    c_k2 = ("Eşit gerçek etiket bütçesinde (k·C) etiketsiz kümeleme rastgele etiketsiz seçimi (R) anlamlı biçimde geçmedi "
            f"(val Δ = {100 * K2v['delta']:+.2f} puan, GA %95 [{100 * K2v['ga95'][0]:+.2f}, {100 * K2v['ga95'][1]:+.2f}], p = {K2v['p_tek']:.3g}); "
            "seçimin değeri etiketli havuza bağlı (P-002 doğrulandı).")
    c_vt = (f"Dengeli valfs ile doğal önselli test ayrışıyor: H07 − H01 valfs'te {100 * K1v['delta']:+.2f}, tam val'de "
            f"{100 * A2['K1_tamval']['delta']:+.2f}, testte {100 * K1t['delta']:+.2f} puan (GA %95 [{100 * K1t['ga95'][0]:+.2f}, "
            f"{100 * K1t['ga95'][1]:+.2f}], iki yönlü p = {K1t['p_iki']:.3g}); H07 − R testte {100 * K2t['delta']:+.2f} puan "
            f"(GA %95 [{100 * K2t['ga95'][0]:+.2f}, {100 * K2t['ga95'][1]:+.2f}], tek yönlü p = {K2t['p_tek']:.3g}). Test tanımlayıcıdır; kararlar değişmez.")
    cumle = dict(K1=c_k1, K2=c_k2, valfs_test=c_vt)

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

    def yaz_csv(p, rows):
        alan = []
        for r in rows:
            for kk in r:
                if kk not in alan:
                    alan.append(kk)
        with open(p, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=alan); w.writeheader()
            for r in rows:
                w.writerow({a: (f"{r[a]:.6f}" if isinstance(r.get(a), float) else r.get(a, "")) for a in alan})

    yaz_csv(SON / "e3_h07_hucre.csv", hucre)
    yaz_csv(SON / "e3_h07_esit_butce.csv", d6)
    yaz_csv(SON / "e3_h07_k1_sapma.csv", sap_rows)
    kos = []
    for s in SETLER:
        for k in KS:
            for sd in SEEDS:
                row = dict(set=s, k=k, seed=sd)
                for kol in ("H01", "R", "H07", "H07T", "EB", "H04"):
                    a = anahtar(kol, s, k, sd)
                    if a not in R:
                        continue
                    row[f"{kol}_test"] = T[a]["f1"]
                    if s in OT:
                        row[f"{kol}_valfs"] = M[a]["valfs_macro_f1"]
                    row[f"{kol}_tamval"] = M[a]["val_macro_f1"]
                    if kol in ("R", "H07", "H07T"):
                        row[f"{kol}_sinif_sayim"] = M[a].get("sinif_sayim")
                        row[f"{kol}_sabit"] = M[a].get("egitilemedi", 0)
                        row[f"{kol}_gercek_etiket"] = M[a].get("gercek_etiket_sayisi")
                    row[f"{kol}_test_cokus"] = T[a]["cokus"]
                    row[f"{kol}_kosum"] = R[a].name + (" (t_ayni=1: H07)" if kol == "H07T" and a[0] == "H07" else "")
                    if a in refler:
                        row[f"{kol}_val_referans"] = refler[a]
                kos.append(row)
    yaz_csv(SON / "e3_h07_kosum.csv", kos)
    ozet = dict(
        uretildi="scripts/e3_h07_test_analiz.py", betik_sha256=sha256(Path(__file__)),
        kart="hipotezler/H07.md", kart_sha256_analiz_aninda=kart_sha,
        girdi_sha256={p: sha256(SON / p) for p in ("yakin_kopya_idleri.json", "karar-H01.md", "karar-H07.md", "karar-H07-K2.md")}
        | {"kshot/_ozet.json": sha256(KSDIR / "_ozet.json"), "kshot/_kontrol.json": sha256(KSDIR / "_kontrol.json")},
        not_="KARAR YOK (A2 kararları karar-H07*.md'de, değişmez). Ana sistem H04 (konu.md TARİHLİ EK 2026-10-22). Tüm test/TTC sayıları keşifsel/tanımlayıcı.",
        denetim=den,
        madde1_A2_val=A2, madde2_A3_test=A3, madde3_A4_ttc=A4, yakin_kopya=YKd,
        ongoru=dict(val_bantlari=og_val, a_tamval=og_a, b_test=og_b, c_ttc=og_c, d_H07T=og_d, bilesim_1_5=og_bil),
        k1_sapma_mekanizma=k1_sapma, ttc_H07_R_incele_teshis=ttc_teshis,
        a2_val_asama3_beklenti_yeniden=dict(kural=a2_kural, ihlal=a2_ihlal, kaynak="kuyruk/e3-H07-val-v2.beklenti.json aşama 3 (kapı raporu yoktu)"),
        madde4_D6=dict(onsel_train=onsel, mc_ortuk={f"{s}_k{k}": v for (s, k), v in MC.items()}, set_5k_ozet=d6_ozet,
                       csv="sonuclar/e3_h07_esit_butce.csv"),
        madde5_cumle=cumle, ikincil_kart_yan_etkiler=ik, bayrak=bayrak,
        tetik_h07t=[f"{s}_k{k}_s{sd}" for (s, k, sd) in tetik])
    with open(SON / "e3_h07_test_ozet.json", "w", encoding="utf-8") as f:
        json.dump(_j(ozet), f, ensure_ascii=False, indent=1)

    # konsol özeti
    def p_(o, ad):
        print(f"{ad:28s} n={o['n']:2d} Δ={100 * o['delta']:+7.2f} GA[{100 * o['ga95'][0]:+.2f},{100 * o['ga95'][1]:+.2f}] HL={100 * o['hl']:+.2f} "
              f"+/−/0={o['d_pos']}/{o['d_neg']}/{o['d_sifir']} p_tek={o.get('p_tek', float('nan')):.4g} p_iki={o.get('p_iki', float('nan')):.4g}"
              + (f" holm={o['p_tek_holm']:.4g}" if "p_tek_holm" in o else ""))
    print("\n== A2 val"); [p_(v, k) for k, v in A2.items() if isinstance(v, dict) and "n" in v]
    print("== A3 test"); [p_(v, k) for k, v in A3.items() if isinstance(v, dict) and "n" in v]
    for kk in ("K1", "K2", "R_H01", "H07_EB"):
        for s in OT:
            p_(A3[kk]["set"][s], f"  {kk}/{s}")
    print("== A4 TTC"); [p_(v, k) for k, v in A4.items() if isinstance(v, dict) and "n" in v]
    print("madde3:", json.dumps(_j({kk: v for kk, v in A4["madde3_ttc_val"].items() if kk not in ("eb_val_kosumlari", "hucre")}), ensure_ascii=False))
    print("== YK"); [print(f"  {kk}: Δyk={100 * v['delta']:+.2f} tam={100 * v['delta_tam']:+.2f} fark={100 * v['fark_ykc_eksi_tam']:+.3f}") for kk, v in YKd.items()]
    print("== öngörü", json.dumps(_j(dict(val=og_val, a={kk: v for kk, v in og_a.items() if kk != 'not_'}, b=og_b, c=og_c,
                                           d={kk: (v if kk != 'test' and kk != 'valfs' and kk != 'tamval' else {x: y for x, y in v.items() if x != 'uclu'})
                                              for kk, v in og_d.items() if kk != 'ttc_H07T_H07_k2'}, bil=og_bil)), ensure_ascii=False, indent=0))
    print("== K1 sapma", json.dumps(_j({kk: v for kk, v in k1_sapma.items() if kk not in ("kart_eksik_olasilik",)}), ensure_ascii=False, indent=0))
    print("== bayrak", json.dumps(_j(dict(esik=bay, ayni_dej_degil=ayni_dejenere_degil, n_ayni=len(ayni), seed_ayni=seed_ayni,
                                          sans_alti=sans_alti, cogunluk_alti=cogunluk_alti)), ensure_ascii=False))
    print("== A2 aşama-3 yeniden:", len(a2_kural), "kural;", json.dumps(_j(a2_ihlal), ensure_ascii=False))
    print("== TTC teşhis", json.dumps(_j({kk: v for kk, v in ttc_teshis.items() if kk != "kosum"}), ensure_ascii=False))
    print("== D6 5k", json.dumps(_j(d6_ozet), ensure_ascii=False))
    print("== MC", json.dumps(_j({f"{s}_k{k}": round(v['ort'], 2) for (s, k), v in MC.items()}), ensure_ascii=False))
    print("== cümle"); [print(" ", v) for v in cumle.values()]
    return 0


SET_UZUN_TERS = {v: k for k, v in SET_UZUN.items()}

if __name__ == "__main__":
    sys.exit(main())
