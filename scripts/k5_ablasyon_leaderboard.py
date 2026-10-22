#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
k5_ablasyon_leaderboard.py — K6 devri öncesi kanıt paketi (teslim-kontrol-listesi A): ablasyon tablosu + validation/test leaderboard.
CPU; model çalıştırmaz, torch import etmez; runs/ altına YAZMAZ (yalnız okur).

Koşum seçimi analiz_tur1.topla ile aynı kural: config.varyant TAM eşleşme, .done rc=0 + metrics_var, aşama 2–3; çift koşum → DUR.
`test_` önekli koşumlar validation tablolarına GİRMEZ (yalnız test leaderboard'u, o da k5_test_ana_tablo.csv'den okunur).

Çıktılar (sonuclar/):
  ablasyon.csv             — kazanan zinciri (H04, H01=H04−seçim, H02=H04−gövde, EB=ikisi de geri) + bilgi satırları (H06a, H05a);
                             kapsam × sistem; eşleştirilmiş Δ (sistem − H04), Wilcoxon (iki yönlü + tek yönlü "H04 üstün"),
                             hücre-tabakalı bootstrap %95 GA, çöküş sayısı, tam-val ikincil.
  ablasyon_kontrol.json    — tur2_faktoriyel.csv ve karar-H0x.md ile tutarlılık denetimi (fark > 6e-6 → DUR rc=2; iki dosyanın yuvarlama payı).
  leaderboard.csv          — validation, varyant-hücre + sistem düzeyi özet (n, ort, std, min, max, Δ ve eşleştirilmiş p).
  leaderboard_kosum.csv    — validation koşum satırları (SK/leaderboard.py topla biçimi; test_ hariç).
  leaderboard.md           — validation tabloları (n<3 işaretli).
  leaderboard_test.csv/md  — test (üç set × üç yöntem; k5_test_ana_tablo.csv + k5_test_karsilastirma.csv'den, yeniden hesap yok).

Kullanım (WS kökü): OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/k5_ablasyon_leaderboard.py
"""
import csv, json, math, re, sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
OUT = WS / "sonuclar"
SETS2 = ["offe", "tsat"]
KS = [2, 4, 8, 16, 32]
SEEDS = list(range(5))
RNG = np.random.default_rng(20261003)

KOLLAR = {  # kısa ad → (varyant öneki, gövde, seçim, rol)
    "H04": ("H04_setfit_emrecan_h02sec", "emrecan", "k-means / mmpnet uzayı", "tam sistem (nihai)"),
    "H01": ("H01_setfit_emrecan", "emrecan", "rastgele (create_samples)", "H04 − seçim"),
    "H02": ("H02_setfit_mmpnet_kmeans", "mmpnet", "k-means / mmpnet uzayı", "H04 − gövde"),
    "EB": ("baseline_setfit_mmpnet", "mmpnet", "rastgele (create_samples)", "H04 − gövde − seçim (kök baseline)"),
    "H06a": ("H06a_setfit_emrecan_emsec", "emrecan", "k-means / emrecan uzayı", "bilgi: seçim uzayı mmpnet→emrecan (İNCELE)"),
    "H05a": ("H05a_setfit_e5_h02sec", "e5", "k-means / mmpnet uzayı", "bilgi: gövde emrecan→e5 (ÖLDÜR)"),
}
ZINCIR = ["H04", "H01", "H02", "EB"]
KAPILAR = {"kapiA_setfit_sst5_k8", "kapiA_setfit_sst5_k8_trcfg", "kapiA2_setfit_cr_k8", "kapiB_ft_berturk_offe_full"}  # replikasyon*.md
LB_SISTEM = {  # leaderboard sistem düzeyi: kısa ad → (önek, ebeveyn kısa adı, karar, karar dosyası)
    "EB": ("baseline_setfit_mmpnet", None, "kök baseline (rakip)", "replikasyon-kapiA.md"),
    "FT": ("baseline_ft_berturk", None, "rakip", "replikasyon-kapiB.md"),
    "H01": ("H01_setfit_emrecan", "EB", "TUT", "karar-H01.md"),
    "H02": ("H02_setfit_mmpnet_kmeans", "EB", "TUT", "karar-H02.md"),
    "H03": ("H03_setfit_mmpnet_metasil", "EB", "ÖLDÜR", "karar-H03.md"),
    "H04": ("H04_setfit_emrecan_h02sec", "H02", "TUT (nihai)", "karar-H04.md"),
    "H05a": ("H05a_setfit_e5_h02sec", "H04", "ÖLDÜR", "karar-H05a.md"),
    "H06a": ("H06a_setfit_emrecan_emsec", "H04", "İNCELE (TUT-eşdeğeri sayılmadı; kullanıcı 2026-10-02 07:40)", "karar-H06a.md"),
}


def jl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def wcsv(rows, path):
    keys = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    print("yazıldı", path.relative_to(WS), len(rows))


def r6(x):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else round(float(x), 6)


def rp(p):
    """p değerleri: 4 anlamlı basamak (6 ondalığa yuvarlama küçük p'yi 0 yapardı)."""
    return None if p is None or (isinstance(p, float) and math.isnan(p)) else float(f"{p:.4g}")


# ---------------------------------------------------------------- koşumlar
def tum_kosumlar():
    out = []
    for d in sorted((WS / "runs").iterdir()):
        cp, dp = d / "config.json", d / ".done"
        if not (cp.exists() and dp.exists()):
            continue
        c = json.loads(cp.read_text(encoding="utf-8")); dn = json.loads(dp.read_text(encoding="utf-8"))
        out.append((d, c, dn))
    return out


KOSUMLAR = tum_kosumlar()


def topla(onek, setler=("offe", "tsat")):
    """analiz_tur1.topla ile aynı: tam eşleşme, rc=0 + metrics_var, aşama 2–3; çift → DUR."""
    out = {}
    pat = re.compile(rf"{re.escape(onek)}_({'|'.join(setler)})_k(\d+)")
    for d, c, dn in KOSUMLAR:
        if dn.get("rc") != 0 or not dn.get("metrics_var") or c.get("asama") not in (2, 3):
            continue
        m = pat.fullmatch(c.get("varyant", ""))
        if not m:
            continue
        key = (m.group(1), int(m.group(2)), int(c["seed"]))
        if key in out:
            sys.exit(f"HATA çift koşum {onek} {key}: {out[key]['run']} / {d.name}")
        met = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
        out[key] = dict(run=d.name, d=d, met=met)
    return out


def cokme(d):
    """valfs tahminlerinin > %90'ı tek sınıf (analiz_hata_kirilim / tur2 tanımı)."""
    yh = [p["tahmin"] for p in jl(d / "preds_val.jsonl") if p["bolme"] == "val_fewshot"]
    return int(Counter(yh).most_common(1)[0][1] / len(yh) > 0.9)


def wil(d, alt="two-sided"):
    d = np.asarray(d, float)
    if not np.any(d != 0):
        return float("nan")
    return float(stats.wilcoxon(d, zero_method="wilcox", alternative=alt).pvalue)


def boot_tabakali(d_by_cell, B=10000):
    """hücre-tabakalı eşleştirilmiş bootstrap: her hücrede seed'ler yeniden örneklenir, hücre ortalamalarının ortalaması."""
    cells = [np.asarray(v, float) for v in d_by_cell.values()]
    if len(cells) == 1:
        v = cells[0]; idx = RNG.integers(0, len(v), (B, len(v))); m = v[idx].mean(1)
    else:
        m = np.mean([v[RNG.integers(0, len(v), (B, len(v)))].mean(1) for v in cells], 0)
    return float(np.quantile(m, 0.025)), float(np.quantile(m, 0.975))


# ---------------------------------------------------------------- ablasyon
def kapsamlar():
    K = {"tumu": [(s, k) for s in SETS2 for k in KS], "offe": [("offe", k) for k in KS], "tsat": [("tsat", k) for k in KS],
         "offe_k<=4": [("offe", 2), ("offe", 4)], "offe_k>=8": [("offe", k) for k in (8, 16, 32)],
         "tsat_k<=4": [("tsat", 2), ("tsat", 4)], "tsat_k>=8": [("tsat", k) for k in (8, 16, 32)]}
    for s in SETS2:
        for k in KS:
            K[f"{s}_k{k}"] = [(s, k)]
    return K


def ablasyon():
    R = {ad: topla(v[0]) for ad, v in KOLLAR.items()}
    for ad, r in R.items():
        if len(r) != 50:
            sys.exit(f"HATA {ad}: {len(r)}/50 üçlü")
    CK = {ad: {key: cokme(x["d"]) for key, x in r.items()} for ad, r in R.items()}
    rows = []
    for kap, cells in kapsamlar().items():
        keys = [(s, k, sd) for (s, k) in cells for sd in SEEDS]
        for ad in ZINCIR + ["H06a", "H05a"]:
            onek, govde, secim, rol = KOLLAR[ad]
            v = np.array([R[ad][x]["met"]["valfs_macro_f1"] for x in keys])
            h = np.array([R["H04"][x]["met"]["valfs_macro_f1"] for x in keys])
            vt = np.array([R[ad][x]["met"]["val_macro_f1"] for x in keys])
            ht = np.array([R["H04"][x]["met"]["val_macro_f1"] for x in keys])
            seed_ort = [np.mean([R[ad][(s, k, sd)]["met"]["valfs_macro_f1"] for (s, k) in cells]) for sd in SEEDS]
            row = dict(satir="zincir" if ad in ZINCIR else "bilgi", sistem=ad, varyant_onek=onek, rol=rol, govde=govde, secim=secim,
                       kapsam=kap, n_hucre=len(cells), n_seed=5, n_uclu=len(keys), valfs_mf1_ort=r6(v.mean()),
                       valfs_mf1_std_seed=r6(np.std(seed_ort, ddof=1)))
            if len(cells) == 1:
                row["valfs_mf1_std_seed"] = r6(np.std(v, ddof=1))
            if ad == "H04":
                row.update(delta_vs_H04=None, d_arti=None, d_eksi=None, wilcoxon_p_iki=None, wilcoxon_p_tek_H04_ustun=None,
                           ci95_alt=None, ci95_ust=None)
            else:
                d = v - h
                dc = defaultdict(list)
                for (s, k, sd), x in zip(keys, d):
                    dc[(s, k)].append(x)
                lo, hi = boot_tabakali(dc)
                row.update(delta_vs_H04=r6(d.mean()), d_arti=int((d > 0).sum()), d_eksi=int((d < 0).sum()),
                           wilcoxon_p_iki=rp(wil(d)), wilcoxon_p_tek_H04_ustun=rp(wil(d, "less")), ci95_alt=r6(lo), ci95_ust=r6(hi))
            row.update(val_tam_mf1_ort=r6(vt.mean()), val_tam_delta_vs_H04=None if ad == "H04" else r6((vt - ht).mean()),
                       valfs_cokme_n=int(sum(CK[ad][x] for x in keys)),
                       kosum_kaynak={"H04": "karar-H04.md", "H01": "karar-H01.md", "H02": "karar-H02.md", "EB": "karar-H01.md (ebeveyn)",
                                     "H06a": "karar-H06a.md", "H05a": "karar-H05a.md"}[ad])
            rows.append(row)
    wcsv(rows, OUT / "ablasyon.csv")

    # ---- tutarlılık denetimi ----
    kon = {"tur2_faktoriyel": [], "karar": [], "hata": 0}
    fak = {r["kapsam"]: r for r in csv.DictReader(open(OUT / "tur2_faktoriyel.csv", encoding="utf-8"))}
    idx = {(r["sistem"], r["kapsam"]): r for r in rows}
    for kap, f in fak.items():
        if kap not in kapsamlar():
            continue
        for ad in ZINCIR:
            mine = idx[(ad, kap)]["valfs_mf1_ort"]; theirs = float(f[ad])
            ok = abs(mine - theirs) < 6e-6  # faktöriyel 5, ablasyon 6 haneye yuvarlı
            kon["tur2_faktoriyel"].append(dict(kapsam=kap, sistem=ad, ablasyon=mine, faktoriyel=theirs, ok=ok)); kon["hata"] += int(not ok)
        # türetilmiş: govde_kmeans = H04 − H02, secim_emrecan = H04 − H01
        for col, ad in [("govde_kmeans", "H02"), ("secim_emrecan", "H01")]:
            mine = -idx[(ad, kap)]["delta_vs_H04"]; theirs = float(f[col])
            ok = abs(mine - theirs) < 6e-6  # faktöriyel 5, ablasyon 6 haneye yuvarlı
            kon["tur2_faktoriyel"].append(dict(kapsam=kap, olcu=col, ablasyon=r6(mine), faktoriyel=theirs, ok=ok)); kon["hata"] += int(not ok)
    # karar dosyaları (ana metrik + Δ + tek yönlü p)
    for ad, beklenen in [("H04", (0.5887, None)), ("H01", (0.5670, None)), ("H02", (0.5697, None)), ("EB", (0.5290, None)),
                         ("H06a", (0.6061, None)), ("H05a", (0.5282, None))]:
        mine = idx[(ad, "tumu")]["valfs_mf1_ort"]; ok = abs(round(mine, 4) - beklenen[0]) < 1e-9
        kon["karar"].append(dict(sistem=ad, ablasyon=mine, karar_dosyasi=beklenen[0], ok=ok)); kon["hata"] += int(not ok)
    # H02 satırının tek yönlü p'si = karar-H04 p (H04 > H02); H06a/H05a satırları için Δ işareti ters (karar: varyant − H04)
    p = idx[("H02", "tumu")]["wilcoxon_p_tek_H04_ustun"]; ok = abs(p - 0.001714) < 1e-6
    kon["karar"].append(dict(olcu="karar-H04 p (H04>H02, tek yönlü)", ablasyon=p, karar_dosyasi=0.001714, ok=ok)); kon["hata"] += int(not ok)
    d06 = idx[("H06a", "tumu")]["delta_vs_H04"]; ok = abs(round(d06, 4) - 0.0174) < 1e-9
    kon["karar"].append(dict(olcu="karar-H06a Δ (H06a−H04)", ablasyon=d06, karar_dosyasi=0.0174, ok=ok)); kon["hata"] += int(not ok)
    d05 = idx[("H05a", "tumu")]["delta_vs_H04"]; ok = abs(round(d05, 4) - (-0.0605)) < 1e-9
    kon["karar"].append(dict(olcu="karar-H05a Δ (H05a−H04)", ablasyon=d05, karar_dosyasi=-0.0605, ok=ok)); kon["hata"] += int(not ok)
    # kshot eşliği (ablasyonun 'tek değişken' varsayımı): EB=H01 örnekleri, H02=H04=H05a örnekleri
    def ks(ad, x):
        return json.loads((R[ad][x]["d"] / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    keys50 = sorted(R["H04"])
    kon["kshot_EB_eq_H01"] = sum(ks("EB", x) == ks("H01", x) for x in keys50)
    kon["kshot_H02_eq_H04"] = sum(ks("H02", x) == ks("H04", x) for x in keys50)
    kon["kshot_H05a_eq_H04"] = sum(ks("H05a", x) == ks("H04", x) for x in keys50)
    kon["kshot_H06a_eq_H04"] = sum(ks("H06a", x) == ks("H04", x) for x in keys50)
    kon["test_onekli_kosum_kullanildi"] = sum(x["run"].split("_", 2)[1] == "test" for r in R.values() for x in r.values())
    (OUT / "ablasyon_kontrol.json").write_text(json.dumps(kon, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ablasyon kontrol hata:", kon["hata"], "| kshot EB=H01", kon["kshot_EB_eq_H01"], "H02=H04", kon["kshot_H02_eq_H04"],
          "H05a=H04", kon["kshot_H05a_eq_H04"], "H06a=H04", kon["kshot_H06a_eq_H04"])
    if kon["hata"]:
        sys.exit(2)
    return rows


# ---------------------------------------------------------------- validation leaderboard
def leaderboard():
    # koşum satırları (SK leaderboard.py topla biçimi), test_ hariç
    kos = []
    for d, c, dn in KOSUMLAR:
        if dn.get("rc") != 0 or not dn.get("metrics_var"):
            continue
        if c["varyant"].startswith("test_"):
            continue
        m = dn.get("metrics") or {}
        kos.append({"run_id": c["run_id"], "varyant": c["varyant"], "seed": str(c["seed"]), "hipotez": c.get("hipotez") or "",
                    "ebeveyn": c.get("ebeveyn") or "", "kuyruk": c.get("kuyruk") or "", "asama": c.get("asama"),
                    "etiket": c.get("etiket") or "", "sure_sn": dn.get("sure_sn"), "bitis": dn.get("bitis"),
                    **{k: v for k, v in m.items() if isinstance(v, (int, float))}})
    wcsv(kos, OUT / "leaderboard_kosum.csv")
    n_test_dislanan = sum(1 for d, c, dn in KOSUMLAR if c["varyant"].startswith("test_"))

    lb = []
    # (1) sistem düzeyi, OffE+TSAT ana metrik
    R = {ad: topla(v[0]) for ad, v in LB_SISTEM.items()}
    keys50 = [(s, k, sd) for s in SETS2 for k in KS for sd in SEEDS]
    for ad, (onek, eb, karar, kf) in LB_SISTEM.items():
        r = R[ad]
        assert len(r) == 50, (ad, len(r))
        v = np.array([r[x]["met"]["valfs_macro_f1"] for x in keys50])
        vt = np.array([r[x]["met"]["val_macro_f1"] for x in keys50])
        seed_ort = [np.mean([r[(s, k, sd)]["met"]["valfs_macro_f1"] for s in SETS2 for k in KS]) for sd in SEEDS]
        row = dict(duzey="sistem_ana_metrik", kapsam="offe+tsat (2 set × 5 k)", sistem=ad, varyant=onek, set="offe+tsat", k="tum",
                   n_seed=5, n_uclu=50, ort=r6(v.mean()), std=r6(np.std(seed_ort, ddof=1)), std_turu="seed-düzeyi ana metrik (n=5)",
                   min=r6(min(seed_ort)), max=r6(max(seed_ort)), val_tam_ort=r6(vt.mean()))
        if eb:
            e = np.array([R[eb][x]["met"]["valfs_macro_f1"] for x in keys50]); d = v - e
            row.update(ebeveyn=eb, delta_ebeveyn=r6(d.mean()), d_arti=int((d > 0).sum()), d_eksi=int((d < 0).sum()),
                       p_eslesik=rp(wil(d, "greater")), p_turu="Wilcoxon tek yönlü (greater), 50 üçlü — kart kuralı")
        else:
            row.update(ebeveyn="", delta_ebeveyn=None, d_arti=None, d_eksi=None, p_eslesik=None, p_turu="")
        if ad != "EB":
            e = np.array([R["EB"][x]["met"]["valfs_macro_f1"] for x in keys50]); d = v - e
            row.update(delta_kok=r6(d.mean()), p_kok_iki=rp(wil(d)))
        row.update(karar=karar, karar_dosyasi=kf, n_yetersiz=0, makaleye_girer=1)
        lb.append(row)
    # (2) TTC val (K5 doğrulama; seçimden bağımsız set)
    T = {"EB": topla("baseline_setfit_mmpnet", ("ttc",)), "FT": topla("baseline_ft_berturk", ("ttc",)),
         "H04": topla("H04_setfit_emrecan_h02sec", ("ttc",))}
    keys25 = [("ttc", k, sd) for k in KS for sd in SEEDS]
    for ad, r in T.items():
        assert len(r) == 25, (ad, len(r))
        v = np.array([r[x]["met"]["valfs_macro_f1"] for x in keys25])
        seed_ort = [np.mean([r[("ttc", k, sd)]["met"]["valfs_macro_f1"] for k in KS]) for sd in SEEDS]
        row = dict(duzey="sistem_ttc_val", kapsam="ttc val (5 k; seçimden bağımsız, K5)", sistem=ad, varyant=LB_SISTEM[ad][0], set="ttc",
                   k="tum", n_seed=5, n_uclu=25, ort=r6(v.mean()), std=r6(np.std(seed_ort, ddof=1)), std_turu="seed-düzeyi 5k ort. (n=5)",
                   min=r6(min(seed_ort)), max=r6(max(seed_ort)), val_tam_ort=r6(v.mean()))
        if ad == "H04":
            e = np.array([T["EB"][x]["met"]["valfs_macro_f1"] for x in keys25]); d = v - e
            row.update(ebeveyn="EB", delta_ebeveyn=r6(d.mean()), d_arti=int((d > 0).sum()), d_eksi=int((d < 0).sum()),
                       p_eslesik=rp(wil(d, "greater")), p_turu="Wilcoxon tek yönlü (greater), 25 çift — ön-kayıt madde 3",
                       karar="GENELLEŞTİ", karar_dosyasi="karar-K5-ttc.md")
        else:
            row.update(karar="rakip", karar_dosyasi="teshis-k3-ttc-tavan.md")
        row.update(n_yetersiz=0, makaleye_girer=1)
        lb.append(row)
    # (3) varyant-hücre (tüm aile × set × k), ebeveyn hücresine göre eşleştirilmiş
    hucre_eb = {"H01": "EB", "H02": "EB", "H03": "EB", "H04": "H02", "H05a": "H04", "H06a": "H04"}
    for ad, (onek, eb, karar, kf) in LB_SISTEM.items():
        for s in SETS2 + ["ttc"]:
            src = T.get(ad) if s == "ttc" else R[ad]
            if s == "ttc" and ad not in T:
                continue
            for k in KS:
                xs = [src[(s, k, sd)]["met"]["valfs_macro_f1"] for sd in SEEDS]
                row = dict(duzey="hucre", kapsam=f"{s} k={k}", sistem=ad, varyant=f"{onek}_{s}_k{k}", set=s, k=k, n_seed=5, n_uclu=5,
                           ort=r6(np.mean(xs)), std=r6(np.std(xs, ddof=1)), std_turu="seed (n=5)", min=r6(min(xs)), max=r6(max(xs)),
                           val_tam_ort=r6(np.mean([src[(s, k, sd)]["met"]["val_macro_f1"] for sd in SEEDS])))
                ebh = "EB" if (s == "ttc" and ad == "H04") else hucre_eb.get(ad)
                if ebh:
                    esrc = T[ebh] if s == "ttc" else R[ebh]
                    e = [esrc[(s, k, sd)]["met"]["valfs_macro_f1"] for sd in SEEDS]; d = np.array(xs) - np.array(e)
                    row.update(ebeveyn=ebh, delta_ebeveyn=r6(d.mean()), d_arti=int((d > 0).sum()), d_eksi=int((d < 0).sum()),
                               p_eslesik=rp(wil(d)), p_turu="Wilcoxon iki yönlü, n=5 (en küçük olası p=0.0625; tanımlayıcı)")
                row.update(karar=karar, karar_dosyasi=kf, n_yetersiz=0, makaleye_girer=1)
                lb.append(row)
    # (4) n<3 ve yardımcı varyantlar (duman/kontrol/tekrar) + replikasyon kapıları
    g = defaultdict(list)
    for d, c, dn in KOSUMLAR:
        if dn.get("rc") != 0 or not dn.get("metrics_var") or c["varyant"].startswith("test_"):
            continue
        v = c["varyant"]
        if any(v.startswith(LB_SISTEM[a][0] + "_") for a in LB_SISTEM) and c.get("asama") in (2, 3):
            continue
        g[v].append(dn["metrics"])
    for v, ms in sorted(g.items()):
        rep = v.startswith("kapi")
        kapi = v in KAPILAR
        metrik = "valfs_macro_f1"
        if kapi:
            metrik = "rep_macro_f1" if v.startswith("kapiB") else "rep_accuracy"
        elif rep and not v.startswith("kapiB"):
            metrik = "rep_accuracy"
        xs = [m.get(metrik) for m in ms if m.get(metrik) is not None]
        n = len(ms)
        row = dict(duzey="replikasyon" if rep else "yardimci", kapsam=metrik, sistem="", varyant=v, set="", k="", n_seed=n, n_uclu=n,
                   ort=r6(np.mean(xs)) if xs else None, std=r6(np.std(xs, ddof=1)) if len(xs) > 1 else 0.0,
                   std_turu=f"seed (n={n}); metrik {metrik}", min=r6(min(xs)) if xs else None, max=r6(max(xs)) if xs else None,
                   karar=("replikasyon kapısı (replikasyon*.md)" if kapi else
                          ("YETERSİZ SEED (<3) — makaleye girmez" if n < 3 else "ön-uçuş/yardımcı — makaleye girmez")),
                   n_yetersiz=int(n < 3), makaleye_girer=int(kapi))
        lb.append(row)
    wcsv(lb, OUT / "leaderboard.csv")
    return lb, kos, n_test_dislanan


def f3(x):
    return "—" if x is None else f"{x:.4f}"


def pfmt(p):
    return "—" if p is None or (isinstance(p, float) and math.isnan(p)) else (f"{p:.2g}" if p < 0.001 else f"{p:.4f}")


def lb_md(lb, kos, n_test):
    L = ["# Leaderboard — VALIDATION (K6 devri sürümü, 2026-10-03)", "",
         "*Üretici: `scripts/k5_ablasyon_leaderboard.py` (CPU; runs/ salt-okunur). Önceki sürüm `sonuclar/_arsiv/leaderboard.99d3c918.md` / "
         "`leaderboard.aded516d.csv` (K3 sonu, yalnız baseline'lar).*", "",
         f"**Kapsam.** Yalnız damgalı (`.done` rc=0 + metrics_var) validation koşumları: {len(kos)} koşum (`leaderboard_kosum.csv`). "
         f"`test_` önekli {n_test} K5 test koşumu bu tabloya **girmez** → `leaderboard_test.md`. Karar metriği `valfs_macro_f1` "
         "(OffE 200 / TSAT 300 dengeli `val_fewshot`; TTC'de val = val_fewshot, 340). Koşum seçimi `analiz_tur1.topla` kuralı "
         "(varyant tam eşleşme, aşama 2–3; duman/kontrol hariç). Yetim `20261001-041953_baseline_setfit_mmpnet_tsat_k16_s3` (rc=96) dışlandı.", "",
         "## 1. Sistem düzeyi — ön-kayıtlı ana metrik (OffE + TSAT `val_fewshot`, 2 set × 5 k eşit ağırlık; n = 50 üçlü, 5 seed)", "",
         "| # | sistem | varyant | ana metrik | std (seed, n=5) | min / max (seed) | ebeveyn | Δ vs ebeveyn (puan) | d>0/d<0 | p (tek yönlü, kart) | Δ vs kök (puan) | p vs kök (iki yönlü) | tam-val (ikincil) | karar |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    S = sorted([r for r in lb if r["duzey"] == "sistem_ana_metrik"], key=lambda r: -r["ort"])
    for i, r in enumerate(S, 1):
        de = "—" if r.get("delta_ebeveyn") is None else f"{100 * r['delta_ebeveyn']:+.2f}"
        dk = "—" if r.get("delta_kok") is None else f"{100 * r['delta_kok']:+.2f}"
        pm = "—" if r.get("d_arti") is None else f"{r['d_arti']}/{r['d_eksi']}"
        L.append(f"| {i} | {r['sistem']} | `{r['varyant']}` | **{r['ort']:.4f}** | {r['std']:.4f} | {r['min']:.4f} / {r['max']:.4f} | "
                 f"{r.get('ebeveyn') or '—'} | {de} | {pm} | {pfmt(r.get('p_eslesik'))} | {dk} | {pfmt(r.get('p_kok_iki'))} | "
                 f"{r['val_tam_ort']:.4f} | {r['karar']} |")
    L += ["", "- Karar kuralı (kartlar): TUT ⇔ 50/50 üçlü, Δ_ana > 0, tek yönlü Wilcoxon p < 0.05 ve İNCELE tetiklenmedi. Değerler `karar-H0x.md` ile birebir (denetim `ablasyon_kontrol.json`).",
          "- FT-BERTurk karar zincirinde değildir (rakip). H03/H05a ÖLDÜR, H06a İNCELE: ebeveyn olmadılar; H06a testte koşulmadı (Sınırlılıklar).",
          "- Ana metrikte sıralama ≠ seçim: H06a'nın ana metriği H04'ten yüksek, ancak İNCELE'de kaldı (OffE k=2 hücre tavanı +0.114 > +0.10); kullanıcı kararı 2026-10-02 07:40 ile nihai sistem H04.", "",
          "## 2. TTC-3600 val — seçimden bağımsız doğrulama (K5, ön-kayıt madde 3; 5 k × 5 seed = 25 çift)", "",
          "| sistem | varyant | 5k ort. | std (seed) | Δ vs SetFit-mmpnet (puan) | d>0/d<0 | p (tek yönlü) | karar |", "|---|---|---|---|---|---|---|---|"]
    for r in [x for x in lb if x["duzey"] == "sistem_ttc_val"]:
        de = "—" if r.get("delta_ebeveyn") is None else f"{100 * r['delta_ebeveyn']:+.2f}"
        pm = "—" if r.get("d_arti") is None else f"{r['d_arti']}/{r['d_eksi']}"
        L.append(f"| {r['sistem']} | `{r['varyant']}_ttc` | {r['ort']:.4f} | {r['std']:.4f} | {de} | {pm} | {pfmt(r.get('p_eslesik'))} | {r['karar']} |")
    L += ["", "## 3. Hücre tablosu — valfs makro-F1, ort ± std (n = 5 seed); Δ hücre ebeveynine göre, p iki yönlü Wilcoxon (n=5'te en küçük olası p = 0.0625 → hücre kararı YOK)", ""]
    sist = ["EB", "FT", "H01", "H02", "H03", "H04", "H05a", "H06a"]
    H = {(r["sistem"], r["set"], r["k"]): r for r in lb if r["duzey"] == "hucre"}
    for s in SETS2 + ["ttc"]:
        L += [f"**{ {'offe': 'OffensEval-TR', 'tsat': 'TSATweets', 'ttc': 'TTC-3600 (val; yalnız EB, FT, H04)'}[s] }**", "",
              "| sistem (ebeveyn) | " + " | ".join(f"k={k}" for k in KS) + " |", "|---|" + "---|" * len(KS)]
        for ad in sist:
            if (ad, s, 2) not in H:
                continue
            cells = []
            for k in KS:
                r = H[(ad, s, k)]
                c = f"{r['ort']:.3f} ± {r['std']:.3f}"
                if r.get("delta_ebeveyn") is not None:
                    c += f" ({100 * r['delta_ebeveyn']:+.1f}; {r['d_arti']}/5; p={pfmt(r['p_eslesik'])})"
                cells.append(c)
            eb = H[(ad, s, 2)].get("ebeveyn") or "—"
            L.append(f"| {ad} ({eb}) | " + " | ".join(cells) + " |")
        L.append("")
    L += ["## 4. Replikasyon kapıları ve yardımcı koşumlar", "",
          "| tür | varyant | n | metrik | ort ± std | durum |", "|---|---|---|---|---|---|"]
    for r in [x for x in lb if x["duzey"] in ("replikasyon", "yardimci")]:
        o = "—" if r["ort"] is None else f"{r['ort']:.4f} ± {r['std']:.4f}"
        L.append(f"| {r['duzey']} | `{r['varyant']}` | {r['n_seed']} | {r['kapsam']} | {o} | {r['karar']} |")
    L += ["", "_Kapı ön-uçuş koşumlarında (`kapiA_onucus_*`, `kapiB_onucus_1ep`, `kapiB_duman`) `rep_*` metriği olmayanlarda `valfs_macro_f1` gösterilir (metrik sütunu); bunlar ölçüm/kurulum denemesidir._", "", "_n<3 varyantlar (duman_/kontrol_/tekrar_, kapı dumanları) bilgi amaçlıdır; makaleye girmez. Kontrol satırları ebeveyn yolunu "
          "bit-bit üretmek için tasarlanmış tek koşumlardır (ilgili tahlil dosyalarında denetlendi). Replikasyon değerleri `rep_*` metriğidir "
          "(İngilizce resmî test / OffE tam-veri), `replikasyon*.md` ile aynı kaynak._", "",
          "## 5. Kaynak ve denetim", "",
          "- Tüm sayılar `runs/*/metrics.json` (seçilen koşumlar) → `leaderboard.csv` (özet) ve `leaderboard_kosum.csv` (koşum satırları).",
          "- Ablasyon (kazanan zinciri) `ablasyon.csv` / `ablasyon.md`; test `leaderboard_test.md`."]
    (OUT / "leaderboard.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("yazıldı sonuclar/leaderboard.md")


# ---------------------------------------------------------------- test leaderboard (yeniden hesap yok)
def leaderboard_test():
    A = list(csv.DictReader(open(OUT / "k5_test_ana_tablo.csv", encoding="utf-8")))
    K = list(csv.DictReader(open(OUT / "k5_test_karsilastirma.csv", encoding="utf-8")))
    YAD = {"setfit_mmpnet": "SetFit-mmpnet (kök baseline)", "ft_berturk": "FT-BERTurk (rakip)", "H04": "H04 (nihai)"}
    rows = []
    for r in A:
        rows.append(dict(set=r["set"], k=r["k"], yontem=r["yontem"], yontem_ad=YAD[r["yontem"]], n=int(r["n"]),
                         test_mf1_ort=float(r["test_f1_ort"]), test_mf1_std=float(r["test_f1_std"]),
                         test_acc_ort=float(r["test_acc_ort"]), test_acc_std=float(r["test_acc_std"]), test_ece_ort=float(r["test_ece_ort"]),
                         cokme_n=int(r["cokus"]), n_yetersiz=int(int(r["n"]) < 3), kaynak="k5_test_ana_tablo.csv"))
    for r in K:
        if r["olcu"] not in ("tam_test_f1", "ykc_test_f1"):
            continue
        rows.append(dict(set=r["kapsam"], k="ort5k", yontem=r["karsilastirma"], yontem_ad="eşleştirilmiş: " + r["karsilastirma"],
                         n=int(r["n"]), olcu=r["olcu"], delta=float(r["delta"]), ci95=r["ci95"], d_arti=int(r["d_pos"]), d_eksi=int(r["d_neg"]),
                         p_tek=float(r["p"]), p_holm=float(r["p_holm"]), p_iki=float(r["p_iki_yonlu"]), kaynak="k5_test_karsilastirma.csv"))
    wcsv(rows, OUT / "leaderboard_test.csv")
    idx = {(r["set"], r["k"], r["yontem"]): r for r in rows if "test_mf1_ort" in r}
    L = ["# Leaderboard — TEST (K5; kilit 2026-10-03 03:06'da BİR KEZ açıldı)", "",
         "*Kaynak: `sonuclar/k5_test_ana_tablo.csv` ve `k5_test_karsilastirma.csv` (`scripts/k5_test_tablo.py` sha 874b4b5a…; `karar.md` sha 935bcd4c…). "
         "Bu dosya yeniden hesap yapmaz, yalnız yeniden biçimlendirir (`scripts/k5_ablasyon_leaderboard.py`). Test koşumları `test_` önekli 225 koşumdur; "
         "her biri karşılığı val koşumunu bit-bit üretti (225/225 `val_bitbit=1`). Testte YALNIZ üç yöntem var (kök SetFit-mmpnet, FT-BERTurk, H04); "
         "ablasyon bileşenleri (H01, H02) ve H05a/H06a testte koşulmadı.*", "",
         "## 1. Test makro-F1 (×100), ort ± std, n = 5 seed (5k ort. ve 3 set: n = 25 / 75 koşum; std seed-düzeyi ortalamanın std'si)", "",
         "| Set | Yöntem | k=2 | k=4 | k=8 | k=16 | k=32 | 5k ort. | çöküş (/25) | ECE 5k |", "|---|---|---|---|---|---|---|---|---|---|"]
    for s, sad in [("offe", "OffensEval-TR"), ("tsat", "TSATweets"), ("ttc", "TTC-3600")]:
        for y in ["setfit_mmpnet", "ft_berturk", "H04"]:
            cells = [f"{100 * idx[(s, str(k), y)]['test_mf1_ort']:.1f} ± {100 * idx[(s, str(k), y)]['test_mf1_std']:.1f}" for k in KS]
            o = idx[(s, "ort5k", y)]
            L.append(f"| {sad} | {YAD[y]} | " + " | ".join(cells) + f" | **{100 * o['test_mf1_ort']:.1f} ± {100 * o['test_mf1_std']:.1f}** | {o['cokme_n']} | {o['test_ece_ort']:.3f} |")
    for y in ["setfit_mmpnet", "ft_berturk", "H04"]:
        o = idx[("uc_set", "ort5k", y)]
        L.append(f"| **3 set** | {YAD[y]} |  |  |  |  |  | **{100 * o['test_mf1_ort']:.1f} ± {100 * o['test_mf1_std']:.1f}** | {o['cokme_n']} | {o['test_ece_ort']:.3f} |")
    L += ["", "## 2. Eşleştirilmiş karşılaştırmalar (tanımlayıcı; karar val'de verildi)", "",
          "d = H04 − rakip, (k, seed) çiftleri; tek yönlü Wilcoxon; Holm 8 testlik aile (2 karşılaştırma × 4 kapsam); %95 GA eşleştirilmiş bootstrap (B=10.000).", "",
          "| ölçü | karşılaştırma | kapsam | n | Δ (puan) | %95 GA | d>0/d<0 | p (tek y.) | p Holm | p iki y. |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in [x for x in rows if "delta" in x]:
        lo, hi = json.loads(r["ci95"])
        L.append(f"| {'tam test' if r['olcu'] == 'tam_test_f1' else 'yakın kopyalar çıkarılmış'} | {r['yontem']} | {r['set']} | {r['n']} | "
                 f"{100 * r['delta']:+.2f} | [{100 * lo:+.2f}, {100 * hi:+.2f}] | {r['d_arti']}/{r['d_eksi']} | {pfmt(r['p_tek'])} | {pfmt(r['p_holm'])} | {pfmt(r['p_iki'])} |")
    L += ["", "n<3 hücre yok (tüm hücreler n = 5). Test sonucuna göre hiçbir seçim/ayar/kapsam değişikliği yapılmadı (ön-kayıt madde 4)."]
    (OUT / "leaderboard_test.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("yazıldı sonuclar/leaderboard_test.md")


if __name__ == "__main__":
    ablasyon()
    lb, kos, n_test = leaderboard()
    lb_md(lb, kos, n_test)
    leaderboard_test()
