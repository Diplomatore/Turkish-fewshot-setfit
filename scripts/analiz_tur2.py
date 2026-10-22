#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
analiz_tur2.py — K4 tur-2 tahlili (deney-tahlilci mod 2): H04 (`H04_setfit_emrecan_h02sec`) vs ebeveyn H02, ayrıca H01 ve
kök ebeveyn (EB = `baseline_setfit_mmpnet`) ile 2×2 faktöriyel okuma (gövde {mmpnet, emrecan} × seçim {rastgele, k-means/mmpnet}).
CPU; model çalıştırmaz, torch import etmez. `scripts/analiz_tur1.py`'nin yardımcılarını (topla, mf1, ece, jl) aynen kullanır ve
koşum başına ölçüleri onunla aynı tanımlarla hesaplar; analiz_tur1.py DEĞİŞTİRİLMEZ, onun çıktı dosyalarına (tur1_*) yazılmaz.

Kapsam kilitleri: yalnız OffE + TSAT, bölmeler val / val_fewshot (preds_val.jsonl). TTC ve test okunmaz.
Koşum seçimi analiz_tur1.topla ile aynı: config.varyant TAM eşleşme, .done rc=0 + metrics_var, aşama 2–3.

Ek (mekanizma testi, OffE k≤4): k-shot örneklerinin ÖN-EĞİTİMLİ gömme uzaylarındaki geometrisi — mevcut train-havuzu önbellekleri
(`varyantlar/H02_kmeans/cache/*mmpnet*.npz`, `varyantlar/H06a_emrecan_emsec/cache/*emrecan*.npz`; yalnız train metni) salt-okunur.

Kullanım (WS kökü): OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/analiz_tur2.py
Çıktı: sonuclar/tur2_kosum.csv, tur2_eslesik.csv, tur2_hucre.csv, tur2_faktoriyel.csv, tur2_offe_kucukk.csv, tur2_ozet.json
"""
import csv, hashlib, json, math, sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analiz_tur1 as A  # noqa: E402  (yalnız yardımcılar; main çağrılmaz)

WS = A.WS
SETS, KS, SEEDS = A.SETS, A.KS, list(A.SEEDS)
KOLLAR = {"EB": "baseline_setfit_mmpnet", "H01": "H01_setfit_emrecan", "H02": "H02_setfit_mmpnet_kmeans",
          "H04": "H04_setfit_emrecan_h02sec"}
OUT = WS / "sonuclar"
KEYS = [(s, k, sd) for s in SETS for k in KS for sd in SEEDS]
rng = np.random.default_rng(20261002)


def kosum_satiri(kol, s, k, sd, d, data, feats, qcut, denetim):
    """analiz_tur1.main içindeki koşum-başı hesabın aynısı (+ birkaç ek ölçü ve tutarlılık denetimi)."""
    import re
    labs = SETS[s][1]; n = len(labs)
    met = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
    dn = json.loads((d / ".done").read_text(encoding="utf-8"))
    P = A.jl(d / "preds_val.jsonl")
    ks = json.loads((d / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    r = dict(kol=kol, run=d.name, set=s, k=k, seed=sd)
    for key in ["valfs_macro_f1", "val_macro_f1", "valfs_accuracy", "val_accuracy", "egitim_sure_sn", "toplam_sure_sn",
                "gpu_bellek_tepe_mb", "n_adim", "param_sayisi", "n_cift"]:
        r[key] = met.get(key)
    # --- tutarlılık denetimleri (S/D) ---
    bolmeler = Counter(p["bolme"] for p in P)
    denetim["bolme_disi"] += sum(v for b, v in bolmeler.items() if b not in ("val", "val_fewshot"))
    beklenen_n = {s_: (len(data[s_]["val"]), len(data[s_]["val_fewshot"])) for s_ in SETS}[s]
    denetim["n_uyumsuz"] += int((bolmeler.get("val", 0), bolmeler.get("val_fewshot", 0)) != beklenen_n)
    denetim["done_metrics_farki"] += int(abs(dn["metrics"]["valfs_macro_f1"] - met["valfs_macro_f1"]) > 1e-12)
    kar = json.loads((d / "karisiklik.json").read_text(encoding="utf-8")) if (d / "karisiklik.json").exists() else None
    cache = {}
    for b, tag in [("val", "val"), ("val_fewshot", "valfs")]:
        Q = [p for p in P if p["bolme"] == b]
        ids = [p["id"] for p in Q]
        y = np.array([p["y"] for p in Q]); yh = np.array([p["tahmin"] for p in Q])
        prob = np.array([p["olasilik"] for p in Q])
        # etiket val dosyasıyla aynı mı (preds y alanı veri dosyasından mı?)
        denetim["etiket_uyumsuz"] += int(sum(data[s][b][i]["label"] != yy for i, yy in zip(ids, y.tolist())))
        denetim["argmax_tahmin_uyumsuz"] += int((prob.argmax(1) != yh).sum())
        cache[b] = (ids, y, yh)
        pr, rc, f1, _ = A.precision_recall_fscore_support(y, yh, labels=list(range(n)), zero_division=0)
        for j, l in enumerate(labs):
            r[f"{tag}_f1_{l}"] = f1[j]; r[f"{tag}_P_{l}"] = pr[j]; r[f"{tag}_R_{l}"] = rc[j]
            r[f"{tag}_tahmin_{l}"] = float(np.mean(yh == j))
        enc = Counter(yh.tolist()).most_common(1)[0]
        r[f"{tag}_cokme"] = int(enc[1] / len(yh) > 0.9); r[f"{tag}_baskin_sinif"] = labs[enc[0]]; r[f"{tag}_baskin_pay"] = enc[1] / len(yh)
        r[f"{tag}_ece"] = A.ece(prob, y); r[f"{tag}_guven"] = float(prob.max(1).mean())
        fark = abs(A.mf1(y, yh, n) - met[f"{tag}_macro_f1"])
        denetim["metrik_max_fark"] = max(denetim["metrik_max_fark"], fark)
        if kar is not None:
            cm = np.zeros((n, n), int)
            for a_, b_ in zip(y, yh):
                cm[a_, b_] += 1
            denetim["karisiklik_uyumsuz"] += int(cm.tolist() != kar[tag])
        if s == "tsat":
            for gi, gn in enumerate(labs):
                for pj, pn in enumerate(labs):
                    if gi != pj:
                        r[f"{tag}_kar_{gn}->{pn}"] = float(np.mean(yh[y == gi] == pj))
    ids, y, yh = cache["val"]
    F = [feats[s][i] for i in ids]
    tr = data[s]["train"]
    if s == "tsat":
        url = np.array([f["url"] for f in F]); nonpos = y != 2
        r["Z1_fp_url_var"] = float(np.mean(yh[url & nonpos] == 2)); r["Z1_fp_url_yok"] = float(np.mean(yh[~url & nonpos] == 2))
        r["Z1_fp_fark"] = r["Z1_fp_url_var"] - r["Z1_fp_url_yok"]
        ci = np.array([f["checkin"] for f in F])
        r["Z1_checkin_tahmin_pos"] = float(np.mean(yh[ci] == 2)); r["Z1_checkin_mf1"] = A.mf1(y[ci], yh[ci], n)
        em = np.array([f["emoji"] for f in F])
        r["Z5_emoji_mf1"] = A.mf1(y[em], yh[em], n); r["Z5_emoji_fark"] = r["Z5_emoji_mf1"] - A.mf1(y[~em], yh[~em], n)
        us = np.array([f["user"] for f in F])
        r["user_tahmin_pos_fark"] = float(np.mean(yh[us] == 2) - np.mean(yh[~us] == 2))
        r["tsat_url_pos_recall"] = float(np.mean(yh[url & (y == 2)] == 2))
        pos = [i for i in ks if tr[i]["label"] == 2]
        r["ks_pos_url"] = float(np.mean([bool(re.search(r"\bURL\b", tr[i]["text"])) for i in pos]))
        r["ks_pos_checkin"] = float(np.mean([bool(re.search(r"\(@ |I'm at", tr[i]["text"])) for i in pos]))
    else:
        q = np.array([int(np.searchsorted(qcut[s], f["len"], side="right")) for f in F])
        for qi in range(4):
            r[f"Z4_offtahmin_Q{qi+1}"] = float(np.mean(yh[q == qi] == 1))
        r["Z4_offtahmin_Q4-Q1"] = r["Z4_offtahmin_Q4"] - r["Z4_offtahmin_Q1"]
        us = np.array([f["user"] for f in F])
        r["Z4_offtahmin_user_fark"] = float(np.mean(yh[us] == 1) - np.mean(yh[~us] == 1))
        r["Z4_Q4_mf1"] = A.mf1(y[q == 3], yh[q == 3], n); r["Z4_Q1_mf1"] = A.mf1(y[q == 0], yh[q == 0], n)
    r["ks_ort_uzunluk"] = float(np.mean([len(tr[i]["text"]) for i in ks]))
    for j, l in enumerate(labs):
        r[f"ks_ort_uzunluk_{l}"] = float(np.mean([len(tr[i]["text"]) for i in ks if tr[i]["label"] == j]))
    r["_ks"] = ks; r["_met"] = met; r["_val"] = cache["val"]; r["_valfs"] = cache["val_fewshot"]
    return r


def wil(d):
    d = np.asarray(d, float); d = d[~np.isnan(d)]
    return float(stats.wilcoxon(d, zero_method="wilcox").pvalue) if np.any(d != 0) else float("nan")


def boot_ci(d, B=10000):
    d = np.asarray(d, float); idx = rng.integers(0, len(d), (B, len(d)))
    m = d[idx].mean(1); return [float(np.quantile(m, 0.025)), float(np.quantile(m, 0.975))]


def main():
    import re
    data, feats, qcut = {}, {}, {}
    for s, (dn, labs) in SETS.items():
        d = {b: {r["id"]: r for r in A.jl(WS / "data" / dn / f"{b}.jsonl")} for b in ["train", "val", "val_fewshot"]}
        data[s] = d; f = {}
        for b in ["val", "val_fewshot"]:
            for i, r in d[b].items():
                t = r["text"]
                f[i] = dict(url=bool(re.search(r"\bURL\b", t)), user="@USER" in t, emoji="??" in t,
                            checkin=bool(re.search(r"\(@ |I'm at", t)), len=len(t))
        feats[s] = f
        qcut[s] = np.quantile([f[i]["len"] for i in d["val"]], [0.25, 0.5, 0.75])

    ozet = {"kollar": KOLLAR}
    R = {}
    for kol, onek in KOLLAR.items():
        runs = A.topla(onek)
        eksik = [x for x in KEYS if x not in runs]
        print(f"{kol} {onek}: {len(runs)} koşum, eksik {len(eksik)}")
        if eksik:
            sys.exit(f"HATA eksik üçlü {kol}: {eksik[:5]}")
        for key, d in runs.items():
            R[(kol,) + key] = d
    denetim = {kol: Counter(metrik_max_fark=0.0) for kol in KOLLAR}
    rows = {}
    for (kol, s, k, sd), d in R.items():
        rows[(kol, s, k, sd)] = kosum_satiri(kol, s, k, sd, d, data, feats, qcut, denetim[kol])
    ozet["denetim"] = {k_: dict(v) for k_, v in denetim.items()}

    # ---- H04 mekanik denetim (kart ön-koşulu; bağımsız: dosyalardan) ----
    md = Counter()
    for (s, k, sd) in KEYS:
        h4, h2, h1, eb = (rows[(c, s, k, sd)] for c in ("H04", "H02", "H01", "EB"))
        m4 = h4["_met"]
        md["kshot_ayni_H02_dosya"] += int(h4["_ks"] == h2["_ks"])
        md["kshot_ayni_EB_dosya"] += int(h4["_ks"] == eb["_ks"])
        md["h02_run_eslesir"] += int(m4.get("h02_run") == h2["run"])
        sf = WS / m4["secim_dosyasi"]
        md["secim_sha_dosya_eslesir"] += int(hashlib.sha256(sf.read_bytes()).hexdigest() == m4["secim_sha256"] == h2["_met"].get("secim_sha256"))
        md["secim_dosya_ids_eslesir"] += int(json.loads(sf.read_text(encoding="utf-8")).get("ids") == h4["_ks"])
        md["metrik_alan_kshot_ayni_H02"] += int(m4.get("kshot_ayni_H02") == 1)
        md["metrik_alan_secim_sha_H02_ayni"] += int(m4.get("secim_sha_H02_ayni") == 1)
        md["metrik_alan_metrik_ayni_H02_sifir"] += int(m4.get("metrik_ayni_H02") == 0)
        md["bitbit_valfs_H02"] += int(h4["valfs_macro_f1"] == h2["valfs_macro_f1"])
        md["bitbit_valfs_H01"] += int(h4["valfs_macro_f1"] == h1["valfs_macro_f1"])
        md["bitbit_tahmin_H02_valfs"] += int(np.array_equal(h4["_valfs"][2], h2["_valfs"][2]))
        md["param_aralikta"] += int(1.10e8 <= h4["param_sayisi"] <= 1.12e8)
        md["model_sha_emrecan"] += int(m4.get("model_sha") == "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe")
        md["n_adim_H02_ayni"] += int(h4["n_adim"] == h2["n_adim"]); md["n_cift_H02_ayni"] += int(h4["n_cift"] == h2["n_cift"])
        md["gpu_tasma_sifir"] += int(m4.get("gpu_tasma") == 0)
        md["govde_gomme_donuk"] += int(m4.get("govde_gomme_donuk") == 1)
        md["kshot_gecerli"] += int(m4.get("kshot_gecerli") == 1)
    ozet["H04_mekanik"] = dict(md)
    # kontrol satırı: --secim ilk_k → H01'in 181515 koşumunu bit-bit üretmeli
    kon = sorted((WS / "runs").glob("*_kontrol_H04_ilkk_offe_k8_s0"))
    ref = WS / "runs" / "20261001-181515_H01_setfit_emrecan_offe_k8_s0"
    if kon and ref.exists():
        a_ = json.loads((kon[-1] / "metrics.json").read_text(encoding="utf-8")); b_ = json.loads((ref / "metrics.json").read_text(encoding="utf-8"))
        pa = [p["tahmin"] for p in A.jl(kon[-1] / "preds_val.jsonl")]; pb = [p["tahmin"] for p in A.jl(ref / "preds_val.jsonl")]
        ozet["kontrol_ilkk"] = dict(run=kon[-1].name, valfs=a_["valfs_macro_f1"], H01_valfs=b_["valfs_macro_f1"],
                                    val=a_["val_macro_f1"], H01_val=b_["val_macro_f1"],
                                    valfs_bitbit=a_["valfs_macro_f1"] == b_["valfs_macro_f1"], tahmin_bitbit=pa == pb)

    # ---- koşum CSV ----
    skal = [k_ for k_ in dict.fromkeys(k_ for r in rows.values() for k_ in r) if not k_.startswith("_")]
    with open(OUT / "tur2_kosum.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=skal); w.writeheader()
        for key in sorted(rows):
            w.writerow({k_: rows[key].get(k_) for k_ in skal})

    # ---- eşleştirilmiş Δ: H04−H02 (kart), H04−H01, H04−EB, H01−EB, H02−EB ----
    def vec(kol, metr, sl):
        return np.array([rows[(kol, s, k, sd)].get(metr, np.nan) if rows[(kol, s, k, sd)].get(metr) is not None else np.nan
                         for s in sl for k in KS for sd in SEEDS], float)
    metr_listesi = sorted({k_ for r in rows.values() for k_ in r if not k_.startswith("_") and k_ not in
                           ("kol", "run", "set", "k", "seed", "valfs_baskin_sinif", "val_baskin_sinif")})
    E = []
    for a, b in [("H04", "H02"), ("H04", "H01"), ("H04", "EB"), ("H01", "EB"), ("H02", "EB")]:
        for sl, tag in [(["offe"], "offe"), (["tsat"], "tsat"), (["offe", "tsat"], "ikisi")]:
            for metr in metr_listesi:
                x, y_ = vec(a, metr, sl), vec(b, metr, sl)
                ok = ~(np.isnan(x) | np.isnan(y_))
                if not ok.any():
                    continue
                d = x[ok] - y_[ok]
                E.append(dict(kol=f"{a}-{b}", setler=tag, metrik=metr, n=int(ok.sum()), ref=round(float(y_[ok].mean()), 5),
                              varyant=round(float(x[ok].mean()), 5), delta=round(float(d.mean()), 5), arti=int((d > 0).sum()),
                              eksi=int((d < 0).sum()), p_iki_yonlu=round(wil(d), 6) if np.any(d != 0) else None))
    with open(OUT / "tur2_eslesik.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(E[0])); w.writeheader(); w.writerows(E)

    # ---- hücre tablosu ----
    H = []
    for kol in KOLLAR:
        for s in SETS:
            for k in KS:
                rr = [rows[(kol, s, k, sd)] for sd in SEEDS]
                h = dict(kol=kol, set=s, k=k)
                ml = ["valfs_macro_f1", "val_macro_f1", "valfs_cokme", "val_cokme", "val_ece", "valfs_ece", "val_guven",
                      "egitim_sure_sn", "gpu_bellek_tepe_mb"]
                ml += (["val_f1_notr", "valfs_f1_notr", "val_kar_notr->positive", "Z1_fp_url_var", "Z1_fp_url_yok",
                        "Z1_checkin_tahmin_pos", "Z1_checkin_mf1", "valfs_tahmin_positive"] if s == "tsat" else
                       ["val_tahmin_OFF", "val_P_OFF", "val_f1_OFF", "val_f1_NOT", "valfs_tahmin_OFF", "valfs_f1_OFF", "valfs_f1_NOT",
                        "Z4_offtahmin_Q4-Q1", "Z4_offtahmin_Q4", "Z4_Q4_mf1"])
                for metr in ml:
                    xs = np.array([x[metr] for x in rr], float)
                    h[metr + "_ort"] = round(float(np.nanmean(xs)), 4)
                    if metr in ("valfs_macro_f1", "val_macro_f1"):
                        h[metr + "_std"] = round(float(np.std(xs, ddof=1)), 4)
                    if metr.endswith("cokme"):
                        h[metr + "_n"] = int(xs.sum())
                H.append(h)
    with open(OUT / "tur2_hucre.csv", "w", newline="", encoding="utf-8") as f:
        keys = list(dict.fromkeys(k_ for h in H for k_ in h))
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(H)
    Hd = {(h["kol"], h["set"], h["k"]): h for h in H}
    for ref in ("H02", "EB", "H01"):
        oran = {f"{s}_k{k}": round(Hd[("H04", s, k)]["valfs_macro_f1_std"] / Hd[(ref, s, k)]["valfs_macro_f1_std"], 3) for s in SETS for k in (2, 4, 8)}
        ozet[f"H04_std_orani_vs_{ref}_k<=8"] = oran; ozet[f"H04_std_orani_vs_{ref}_k<=8_ortanca"] = float(np.median(list(oran.values())))
        ozet[f"H04_std_orani_vs_{ref}_k>=16"] = {f"{s}_k{k}": round(Hd[("H04", s, k)]["valfs_macro_f1_std"] / Hd[(ref, s, k)]["valfs_macro_f1_std"], 3) for s in SETS for k in (16, 32)}
    for kol in KOLLAR:
        ozet[f"{kol}_ana"] = float(np.mean([rows[(kol,) + x]["valfs_macro_f1"] for x in KEYS]))
        ozet[f"{kol}_ana_val"] = float(np.mean([rows[(kol,) + x]["val_macro_f1"] for x in KEYS]))
        ozet[f"{kol}_cokme_valfs"] = sum(rows[(kol,) + x]["valfs_cokme"] for x in KEYS)
        ozet[f"{kol}_cokme_val"] = sum(rows[(kol,) + x]["val_cokme"] for x in KEYS)
        ozet[f"{kol}_cokme_listesi"] = [f"{s}_k{k}_s{sd}:{rows[(kol, s, k, sd)]['valfs_baskin_sinif']}" for (s, k, sd) in KEYS if rows[(kol, s, k, sd)]["valfs_cokme"]]
        ozet[f"{kol}_std_ort_k<=8"] = float(np.mean([Hd[(kol, s, k)]["valfs_macro_f1_std"] for s in SETS for k in (2, 4, 8)]))
        xs = [rows[(kol, "tsat", k, sd)]["ks_pos_url"] for k in KS for sd in SEEDS]
        ys = [rows[(kol, "tsat", k, sd)]["Z1_fp_fark"] for k in KS for sd in SEEDS]
        rr = stats.spearmanr(xs, ys); ozet[f"{kol}_Z1_spearman_ksURL_vs_fpfark"] = dict(rho=float(rr.statistic), p=float(rr.pvalue))

    # ---- kart istatistiği yeniden (bağımsız) + sağlamlık + MDE ----
    v = {kol: np.array([rows[(kol,) + x]["valfs_macro_f1"] for x in KEYS]) for kol in KOLLAR}
    d42 = v["H04"] - v["H02"]
    ozet["kart_yeniden"] = dict(delta=float(d42.mean()), arti=int((d42 > 0).sum()), eksi=int((d42 < 0).sum()),
                                p_tek=float(stats.wilcoxon(d42, alternative="greater", zero_method="wilcox").pvalue),
                                ci95_boot=boot_ci(d42), en_buyuk_hucre=float(max(d42[i:i+5].mean() for i in range(0, 50, 5))))
    # dağılım çarpık (OffE k=2 çöküşleri) → ortalama için hücre-tabakalı bootstrap, t-GA ve Hodges–Lehmann (Wilcoxon'un konum tahmini)
    Bs = 10000; tab = np.stack([d42[i:i+5][rng.integers(0, 5, (Bs, 5))].mean(1) for i in range(0, 50, 5)], 1).mean(1)
    w_ = np.add.outer(d42, d42)[np.triu_indices(50)] / 2
    ozet["kart_yeniden"].update(ci95_tabakali_boot=[float(np.quantile(tab, 0.025)), float(np.quantile(tab, 0.975))],
                                ci95_t=[float(d42.mean() - stats.t.ppf(0.975, 49) * d42.std(ddof=1) / math.sqrt(50)),
                                        float(d42.mean() + stats.t.ppf(0.975, 49) * d42.std(ddof=1) / math.sqrt(50))],
                                hodges_lehmann=float(np.median(w_)), medyan_d=float(np.median(d42)),
                                set_offe=dict(delta=float(d42[:25].mean()), p_iki=wil(d42[:25])),
                                set_tsat=dict(delta=float(d42[25:].mean()), p_iki=wil(d42[25:])))
    loco = []
    for ci in range(10):
        m = np.ones(50, bool); m[ci*5:(ci+1)*5] = False
        loco.append(dict(cikan=f"{KEYS[ci*5][0]}_k{KEYS[ci*5][1]}", delta=float(d42[m].mean()),
                         p=float(stats.wilcoxon(d42[m], alternative="greater").pvalue)))
    ozet["loco_H04_H02"] = loco
    m_ = np.array([not (x[0] == "offe" and x[1] <= 4) for x in KEYS])
    ozet["H04_H02_offe_k<=4_haric"] = dict(n=int(m_.sum()), delta=float(d42[m_].mean()), p_tek=float(stats.wilcoxon(d42[m_], alternative="greater").pvalue))
    cok = np.array([rows[("H04",) + x]["valfs_cokme"] == 1 for x in KEYS])
    ozet["H04_H02_H04cokme_haric"] = dict(n=int((~cok).sum()), delta=float(d42[~cok].mean()), p_tek=float(stats.wilcoxon(d42[~cok], alternative="greater").pvalue))
    rho_cell = [stats.spearmanr(v["H04"][i:i+5], v["H02"][i:i+5]).statistic for i in range(0, 50, 5)]
    r_cell = [np.corrcoef(v["H04"][i:i+5], v["H02"][i:i+5])[0, 1] for i in range(0, 50, 5)]
    sd_d = float(np.std(d42, ddof=1))
    # hücre-içi merkezlenmiş fark std'si (hücre ortalama farkları çıkarılmış) → MDE (tek yönlü α=.05, güç .8)
    dc = np.concatenate([d42[i:i+5] - d42[i:i+5].mean() for i in range(0, 50, 5)])
    sd_dc = float(np.sqrt((dc ** 2).sum() / (50 - 10)))
    ozet["MDE_H04_H02"] = dict(hucre_ici_spearman_ort=float(np.nanmean(rho_cell)), hucre_ici_pearson_ort=float(np.nanmean(r_cell)),
                               sd_d=sd_d, sd_d_hucre_ici=sd_dc, MDE_puan=float((1.645 + 0.842) * sd_dc / math.sqrt(50) * 100))

    # ---- 2×2 faktöriyel ----
    gR = v["H01"] - v["EB"]; gK = v["H04"] - v["H02"]; sM = v["H02"] - v["EB"]; sE = v["H04"] - v["H01"]
    I = gK - gR
    FT = []
    def satir(ad, mask):
        ii = I[mask]
        return dict(kapsam=ad, n=int(mask.sum()), EB=v["EB"][mask].mean(), H01=v["H01"][mask].mean(), H02=v["H02"][mask].mean(),
                    H04=v["H04"][mask].mean(), govde_rastgele=gR[mask].mean(), govde_kmeans=gK[mask].mean(),
                    secim_mmpnet=sM[mask].mean(), secim_emrecan=sE[mask].mean(),
                    govde_ana=(gR[mask].mean() + gK[mask].mean()) / 2, secim_ana=(sM[mask].mean() + sE[mask].mean()) / 2,
                    etkilesim=ii.mean(), etkilesim_arti=int((ii > 0).sum()), etkilesim_eksi=int((ii < 0).sum()),
                    etkilesim_p_iki=wil(ii), etkilesim_ci95=boot_ci(ii) if mask.sum() >= 10 else None,
                    toplamsal_tahmin_H04=(v["EB"][mask] + gR[mask] + sM[mask]).mean(),
                    H04_vs_EB=(v["H04"] - v["EB"])[mask].mean())
    FT.append(satir("tumu", np.ones(50, bool)))
    for s in SETS:
        FT.append(satir(s, np.array([x[0] == s for x in KEYS])))
    for s in SETS:
        for nm, kk in [("k<=4", (2, 4)), ("k8", (8,)), ("k>=16", (16, 32))]:
            FT.append(satir(f"{s}_{nm}", np.array([x[0] == s and x[1] in kk for x in KEYS])))
    for s in SETS:
        for k in KS:
            FT.append(satir(f"{s}_k{k}", np.array([x[0] == s and x[1] == k for x in KEYS])))
    eb_cok = np.array([rows[("EB",) + x]["valfs_cokme"] == 1 for x in KEYS])
    FT.append(satir("tumu_EBcokme_haric", ~eb_cok))
    FT.append(satir("tumu_herhangi_cokme_haric", ~(eb_cok | cok)))
    FT.append(satir("tumu_offe_k<=4_haric", m_))
    lo = v["EB"] <= np.quantile(v["EB"], 0.25)
    FT.append(satir("EB_kotu_ceyrek", lo)); FT.append(satir("EB_kalan", ~lo))
    with open(OUT / "tur2_faktoriyel.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(FT[0])); w.writeheader()
        for r in FT:
            w.writerow({k_: (round(x, 5) if isinstance(x, float) else x) for k_, x in r.items()})
    ozet["faktoriyel"] = {r["kapsam"]: {k_: (round(x, 5) if isinstance(x, float) else x) for k_, x in r.items() if k_ != "kapsam"} for r in FT}
    ozet["kahin_max_H01_H02_vs_EB"] = float(np.maximum(gR, sM).mean())
    ozet["H04_ustu_kahin_pay"] = float(np.mean(v["H04"] >= np.maximum(v["H01"], v["H02"])))

    # ---- OffE k≤4 teşhisi + ön-eğitimli uzayda k-shot geometrisi ----
    emb = {}
    for s, (dn, labs) in SETS.items():
        for sp, p in [("mmpnet", WS / f"varyantlar/H02_kmeans/cache/{dn}_mmpnet4328cf26_L256.npz"),
                      ("emrecan", WS / f"varyantlar/H06a_emrecan_emsec/cache/{dn}_emrecan7e10e2fb_L256.npz")]:
            z = np.load(p, allow_pickle=False); emb[(s, sp)] = (dict(zip([str(i) for i in z["ids"]], range(len(z["ids"])))), z["emb"].astype(np.float64))
    def geometri(s, ks_ids, sp):
        idx, E_ = emb[(s, sp)]
        if not all(i in idx for i in ks_ids):
            return None
        tr = data[s]["train"]; X = E_[[idx[i] for i in ks_ids]]; y = np.array([tr[i]["label"] for i in ks_ids])
        S = X @ X.T; n = len(y); same = (y[:, None] == y[None, :]) & ~np.eye(n, dtype=bool); diff = y[:, None] != y[None, :]
        # havuz (önbellekteki tüm train metinleri) üzerinde k-shot merkez sınıflandırıcısı (yalnız train; val'e bakmaz)
        ids_all = list(idx); Y = np.array([tr[i]["label"] for i in ids_all]); Xa = E_[[idx[i] for i in ids_all]]
        C = np.stack([X[y == c].mean(0) for c in range(len(SETS[s][1]))]); C /= np.linalg.norm(C, axis=1, keepdims=True)
        ph = (Xa @ C.T).argmax(1)
        return dict(ic=float(S[same].mean()), ara=float(S[diff].mean()), marj=float(S[same].mean() - S[diff].mean()),
                    merkez_cos=float(C[0] @ C[1]) if len(C) == 2 else float(np.mean([C[a] @ C[b] for a in range(len(C)) for b in range(a+1, len(C))])),
                    havuz_mf1=A.mf1(Y, ph, len(C)), havuz_tahmin_1=float(np.mean(ph == 1)))
    TK = []
    for s in SETS:
        for k in KS:
            for sd in SEEDS:
                rr = {c: rows[(c, s, k, sd)] for c in KOLLAR}
                t = dict(set=s, k=k, seed=sd)
                for c in KOLLAR:
                    t[f"{c}_valfs"] = rr[c]["valfs_macro_f1"]; t[f"{c}_val"] = rr[c]["val_macro_f1"]
                    t[f"{c}_cokme"] = rr[c]["valfs_cokme"]; t[f"{c}_baskin"] = rr[c]["valfs_baskin_sinif"]
                    if s == "offe":
                        t[f"{c}_valfs_tahminOFF"] = rr[c]["valfs_tahmin_OFF"]; t[f"{c}_val_tahminOFF"] = rr[c]["val_tahmin_OFF"]
                        t[f"{c}_valfs_f1_NOT"] = rr[c]["valfs_f1_NOT"]; t[f"{c}_valfs_f1_OFF"] = rr[c]["valfs_f1_OFF"]
                    else:
                        for l in SETS[s][1]:
                            t[f"{c}_valfs_tahmin_{l}"] = rr[c][f"valfs_tahmin_{l}"]
                for grup, ids_ in [("rastgele", rr["EB"]["_ks"]), ("kmeans", rr["H02"]["_ks"])]:
                    for sp in ("mmpnet", "emrecan"):
                        g = geometri(s, ids_, sp)
                        if g:
                            for k_, x in g.items():
                                t[f"geo_{grup}_{sp}_{k_}"] = x
                if s == "offe":
                    tr = data[s]["train"]
                    for grup, ids_ in [("rastgele", rr["EB"]["_ks"]), ("kmeans", rr["H02"]["_ks"])]:
                        t[f"ks_{grup}_OFF_uzunluk"] = float(np.mean([len(tr[i]["text"]) for i in ids_ if tr[i]["label"] == 1]))
                        t[f"ks_{grup}_NOT_uzunluk"] = float(np.mean([len(tr[i]["text"]) for i in ids_ if tr[i]["label"] == 0]))
                        t[f"ks_{grup}_OFF_user"] = float(np.mean(["@USER" in tr[i]["text"] for i in ids_ if tr[i]["label"] == 1]))
                        t[f"ks_{grup}_NOT_user"] = float(np.mean(["@USER" in tr[i]["text"] for i in ids_ if tr[i]["label"] == 0]))
                TK.append(t)
    with open(OUT / "tur2_offe_kucukk.csv", "w", newline="", encoding="utf-8") as f:
        keys = list(dict.fromkeys(k_ for t in TK for k_ in t))
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader()
        for t in TK:
            w.writerow({k_: (round(x, 5) if isinstance(x, float) else x) for k_, x in t.items()})
    # özet: geometri ↔ sonuç ilişkileri
    G = {}
    for s in SETS:
        for band, kk in [("k<=4", (2, 4)), ("k8", (8,)), ("k>=16", (16, 32)), ("tum", tuple(KS))]:
            sub = [t for t in TK if t["set"] == s and t["k"] in kk and "geo_kmeans_emrecan_marj" in t]
            if not sub:
                continue
            g = dict(n=len(sub))
            for grup in ("rastgele", "kmeans"):
                for sp in ("mmpnet", "emrecan"):
                    for m in ("marj", "merkez_cos", "havuz_mf1", "havuz_tahmin_1"):
                        g[f"{grup}_{sp}_{m}"] = float(np.mean([t[f"geo_{grup}_{sp}_{m}"] for t in sub]))
            # H04−H01 (seçim etkisi emrecan'da) ↔ emrecan-uzayı havuz mf1 farkı (kmeans − rastgele)
            a_ = [t["H04_valfs"] - t["H01_valfs"] for t in sub]; b_ = [t["geo_kmeans_emrecan_havuz_mf1"] - t["geo_rastgele_emrecan_havuz_mf1"] for t in sub]
            rr = stats.spearmanr(a_, b_); g["sp_secimEtkisiEmrecan_vs_havuzmf1farki"] = dict(rho=float(rr.statistic), p=float(rr.pvalue))
            a_ = [t["H04_valfs"] for t in sub]; b_ = [t["geo_kmeans_emrecan_havuz_mf1"] for t in sub]
            rr = stats.spearmanr(a_, b_); g["sp_H04valfs_vs_emrecanHavuzMf1"] = dict(rho=float(rr.statistic), p=float(rr.pvalue))
            a_ = [t["H02_valfs"] for t in sub]; b_ = [t["geo_kmeans_mmpnet_havuz_mf1"] for t in sub]
            rr = stats.spearmanr(a_, b_); g["sp_H02valfs_vs_mmpnetHavuzMf1"] = dict(rho=float(rr.statistic), p=float(rr.pvalue))
            a_ = [t["H01_valfs"] for t in sub]; b_ = [t["geo_rastgele_emrecan_havuz_mf1"] for t in sub]
            rr = stats.spearmanr(a_, b_); g["sp_H01valfs_vs_emrecanHavuzMf1_rastgele"] = dict(rho=float(rr.statistic), p=float(rr.pvalue))
            G[f"{s}_{band}"] = g
    # ön-eğitimli uzay vekili ↔ gözlenen tahmin-OFF, dört kol birlikte (her kol kendi gövdesinin uzayı + kendi k-shot'u)
    kol_uzay = {"EB": ("rastgele", "mmpnet"), "H01": ("rastgele", "emrecan"), "H02": ("kmeans", "mmpnet"), "H04": ("kmeans", "emrecan")}
    for band, kk in [("offe_k2", (2,)), ("offe_k<=4", (2, 4)), ("offe_tum", tuple(KS))]:
        xs, ys, zs = [], [], []
        for t in TK:
            if t["set"] == "offe" and t["k"] in kk:
                for c, (gr, sp) in kol_uzay.items():
                    xs.append(t[f"geo_{gr}_{sp}_havuz_tahmin_1"]); ys.append(t[f"{c}_valfs_tahminOFF"]); zs.append(t[f"{c}_cokme"])
        rr = stats.spearmanr(xs, ys)
        xs_, zs_ = np.array(xs), np.array(zs)
        G[f"vekil_{band}_4kol"] = dict(n=len(xs), rho_havuzOFF_vs_valfsOFF=float(rr.statistic), p=float(rr.pvalue),
                                       cokme_n=int(zs_.sum()), cokmelerde_vekil=[round(float(x), 3) for x in xs_[zs_ == 1]],
                                       vekil_esik_0_68_ustu_n=int((xs_ > 0.68).sum()),
                                       vekil_esik_0_68_ustu_cokme=int(zs_[xs_ > 0.68].sum()))
    ozet["geometri"] = G

    # örnek düzeyi: H04 vs H02 (aynı örnekler) düzeltme/bozma; H04 vs H01
    ox = {}
    for s in SETS:
        jac, uy42, uy41 = [], [], []
        for k in KS:
            for sd in SEEDS:
                ids, y, y2 = rows[("H02", s, k, sd)]["_val"]; _, _, y4 = rows[("H04", s, k, sd)]["_val"]; _, _, y1 = rows[("H01", s, k, sd)]["_val"]
                _, _, y0 = rows[("EB", s, k, sd)]["_val"]
                F1 = (y0 != y) & (y1 == y); F2 = (y0 != y) & (y2 == y); F4 = (y0 != y) & (y4 == y)
                jac.append(((F4 & (F1 | F2)).sum() / max(1, F4.sum()), (F1 & F2).sum() / max(1, (F1 | F2).sum())))
                uy42.append(np.mean(y4 == y2)); uy41.append(np.mean(y4 == y1))
        ox[s] = dict(H04_duzeltmelerinin_H01_veya_H02de_olan_payi=float(np.mean([j[0] for j in jac])),
                     tahmin_uyum_H04_H02=float(np.mean(uy42)), tahmin_uyum_H04_H01=float(np.mean(uy41)))
    ozet["ornek_duzeyi"] = ox

    (OUT / "tur2_ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k_: x for k_, x in ozet.items() if k_ not in ("faktoriyel", "geometri")}, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
