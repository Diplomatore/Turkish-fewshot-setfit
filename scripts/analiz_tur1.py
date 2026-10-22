#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
analiz_tur1.py — K4 tur-1 tahlili (deney-tahlilci mod 2): H01/H02 vs ebeveyn `baseline_setfit_mmpnet`
ikincil metrikleri, hata-analizi Z1–Z6 etkisi ve H01–H02 tamamlayıcılık. CPU; model çalıştırmaz, torch import etmez.

Kapsam kilitleri: yalnız OffE + TSAT, bölmeler val / val_fewshot (preds_val.jsonl). TTC ve test okunmaz.
Koşum seçimi: config.varyant TAM eşleşme `<onek>_<offe|tsat>_k<k>`, .done rc=0 + metrics_var, aşama 2–3
(duman_/kontrol_ önekli varyantlar kalıpla eşleşmez). Aynı (set,k,seed) için ikinci geçerli koşum → HATA.

Kullanım (WS kökü): PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/analiz_tur1.py
  [--varyant H01=H01_setfit_emrecan --varyant H02=H02_setfit_mmpnet_kmeans]  (H03 eklenince: --varyant H03=H03_setfit_mmpnet_metasil)
Çıktı: sonuclar/tur1_kosum.csv (koşum başına tüm türetilmiş ölçüler), tur1_eslesik.csv (Δ + Wilcoxon),
       tur1_hucre.csv (hücre ort/std), tur1_tamamlayici.json, tur1_ozet.json
"""
import argparse, csv, json, math, re, sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats
from sklearn.metrics import f1_score, precision_recall_fscore_support

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
SETS = {"offe": ("offenseval_tr", ["NOT", "OFF"]), "tsat": ("tsatweets", ["negative", "notr", "positive"])}
KS = [2, 4, 8, 16, 32]
SEEDS = range(5)
EBEVEYN = "baseline_setfit_mmpnet"


def jl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def mf1(y, p, n):
    return f1_score(y, p, labels=list(range(n)), average="macro", zero_division=0) if len(y) else float("nan")


def ece(prob, y, nb=15):
    conf = prob.max(1); acc = (prob.argmax(1) == y).astype(float); e = 0.0
    bins = np.linspace(0, 1, nb + 1)
    for i in range(nb):
        m = (conf > bins[i]) & (conf <= bins[i + 1])
        if m.any():
            e += m.mean() * abs(acc[m].mean() - conf[m].mean())
    return e


def topla(onek):
    out = {}
    for d in sorted((WS / "runs").iterdir()):
        cp, dp = d / "config.json", d / ".done"
        if not (cp.exists() and dp.exists()):
            continue
        c = json.loads(cp.read_text(encoding="utf-8")); dn = json.loads(dp.read_text(encoding="utf-8"))
        if dn.get("rc") != 0 or not dn.get("metrics_var") or c.get("asama") not in (2, 3):
            continue
        m = re.fullmatch(rf"{re.escape(onek)}_(offe|tsat)_k(\d+)", c.get("varyant", ""))
        if not m:
            continue
        key = (m.group(1), int(m.group(2)), int(c["seed"]))
        if key in out:
            sys.exit(f"HATA çift koşum {onek} {key}: {out[key]} / {d.name}")
        out[key] = d
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--varyant", action="append", default=None)
    a = ap.parse_args()
    VAR = dict(x.split("=", 1) for x in (a.varyant or ["H01=H01_setfit_emrecan", "H02=H02_setfit_mmpnet_kmeans"]))
    KOLLAR = {"EB": EBEVEYN, **VAR}

    # ---- veri (yalnız train metni k-shot için, val/val_fewshot) ----
    data, feats, qcut = {}, {}, {}
    for s, (dn, labs) in SETS.items():
        d = {b: {r["id"]: r for r in jl(WS / "data" / dn / f"{b}.jsonl")} for b in ["train", "val", "val_fewshot"]}
        data[s] = d
        f = {}
        for b in ["val", "val_fewshot"]:
            for i, r in d[b].items():
                t = r["text"]
                f[i] = dict(url=bool(re.search(r"\bURL\b", t)), user="@USER" in t, emoji="??" in t,
                            checkin=bool(re.search(r"\(@ |I'm at", t)), len=len(t))
        feats[s] = f
        qcut[s] = np.quantile([f[i]["len"] for i in d["val"]], [0.25, 0.5, 0.75])

    # ---- koşumlar ----
    R = {}
    for kol, onek in KOLLAR.items():
        runs = topla(onek)
        eksik = [(s, k, sd) for s in SETS for k in KS for sd in SEEDS if (s, k, sd) not in runs]
        print(f"{kol} {onek}: {len(runs)} koşum, eksik {len(eksik)}")
        if eksik:
            sys.exit(f"HATA eksik üçlü {kol}: {eksik[:5]}")
        for key, d in runs.items():
            R[(kol,) + key] = d

    rows = {}
    for (kol, s, k, sd), d in R.items():
        labs = SETS[s][1]; n = len(labs)
        met = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
        P = jl(d / "preds_val.jsonl")
        ks = json.loads((d / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
        r = dict(kol=kol, run=d.name, set=s, k=k, seed=sd)
        for key in ["valfs_macro_f1", "val_macro_f1", "valfs_accuracy", "val_accuracy", "egitim_sure_sn", "toplam_sure_sn",
                    "gpu_bellek_tepe_mb", "n_adim", "param_sayisi", "n_cift"]:
            r[key] = met.get(key)
        cache = {}
        for b, tag in [("val", "val"), ("val_fewshot", "valfs")]:
            Q = [p for p in P if p["bolme"] == b]
            y = np.array([p["y"] for p in Q]); yh = np.array([p["tahmin"] for p in Q])
            prob = np.array([p["olasilik"] for p in Q]); ids = [p["id"] for p in Q]
            cache[b] = (ids, y, yh)
            pr, rc, f1, _ = precision_recall_fscore_support(y, yh, labels=list(range(n)), zero_division=0)
            for j, l in enumerate(labs):
                r[f"{tag}_f1_{l}"] = f1[j]; r[f"{tag}_P_{l}"] = pr[j]; r[f"{tag}_R_{l}"] = rc[j]
                r[f"{tag}_tahmin_{l}"] = float(np.mean(yh == j))
            r[f"{tag}_cokme"] = int(Counter(yh.tolist()).most_common(1)[0][1] / len(yh) > 0.9)
            r[f"{tag}_ece"] = ece(prob, y)
            r[f"{tag}_guven"] = float(prob.max(1).mean())
            if abs(mf1(y, yh, n) - met[f"{tag}_macro_f1"]) > 1e-9:
                sys.exit(f"HATA metrik yeniden hesap {d.name} {tag}")
            if s == "tsat":
                for gi, gn in enumerate(labs):
                    for pj, pn in enumerate(labs):
                        if gi != pj:
                            r[f"{tag}_kar_{gn}->{pn}"] = float(np.mean(yh[y == gi] == pj))
        # alt-grup (tam val; n büyük)
        ids, y, yh = cache["val"]
        F = [feats[s][i] for i in ids]
        def g(mask):
            mask = np.array(mask); return y[mask], yh[mask]
        if s == "tsat":
            url = np.array([f["url"] for f in F]); nonpos = y != 2
            r["Z1_fp_url_var"] = float(np.mean(yh[url & nonpos] == 2))
            r["Z1_fp_url_yok"] = float(np.mean(yh[~url & nonpos] == 2))
            r["Z1_fp_fark"] = r["Z1_fp_url_var"] - r["Z1_fp_url_yok"]
            ci = np.array([f["checkin"] for f in F])
            r["Z1_checkin_tahmin_pos"] = float(np.mean(yh[ci] == 2)); r["Z1_checkin_mf1"] = mf1(y[ci], yh[ci], n)
            r["Z1_checkin_n"] = int(ci.sum())
            em = np.array([f["emoji"] for f in F])
            r["Z5_emoji_mf1"] = mf1(y[em], yh[em], n); r["Z5_emojisiz_mf1"] = mf1(y[~em], yh[~em], n)
            r["Z5_emoji_fark"] = r["Z5_emoji_mf1"] - r["Z5_emojisiz_mf1"]
            us = np.array([f["user"] for f in F])
            r["user_tahmin_pos_fark"] = float(np.mean(yh[us] == 2) - np.mean(yh[~us] == 2))
            r["tsat_url_mf1"] = mf1(y[url], yh[url], n); r["tsat_urlsiz_mf1"] = mf1(y[~url], yh[~url], n)
            # k-shot (train) bileşimi
            tr = data[s]["train"]
            pos = [i for i in ks if tr[i]["label"] == 2]
            r["ks_pos_url"] = float(np.mean([bool(re.search(r"\bURL\b", tr[i]["text"])) for i in pos]))
            r["ks_pos_checkin"] = float(np.mean([bool(re.search(r"\(@ |I'm at", tr[i]["text"])) for i in pos]))
            r["ks_url_hepsi"] = float(np.mean([bool(re.search(r"\bURL\b", tr[i]["text"])) for i in ks]))
        else:
            q = np.array([int(np.searchsorted(qcut[s], f["len"], side="right")) for f in F])
            for qi in range(4):
                r[f"Z4_offtahmin_Q{qi+1}"] = float(np.mean(yh[q == qi] == 1))
            r["Z4_offtahmin_Q4-Q1"] = r["Z4_offtahmin_Q4"] - r["Z4_offtahmin_Q1"]
            us = np.array([f["user"] for f in F])
            r["Z4_offtahmin_user_fark"] = float(np.mean(yh[us] == 1) - np.mean(yh[~us] == 1))
            r["Z4_Q4_mf1"] = mf1(y[q == 3], yh[q == 3], n); r["Z4_Q1_mf1"] = mf1(y[q == 0], yh[q == 0], n)
            tr = data[s]["train"]
        r["ks_ort_uzunluk"] = float(np.mean([len(tr[i]["text"]) for i in ks]))
        for j, l in enumerate(SETS[s][1]):
            r[f"ks_ort_uzunluk_{l}"] = float(np.mean([len(tr[i]["text"]) for i in ks if tr[i]["label"] == j]))
        r["_ks"] = ks; r["_val"] = cache["val"]; r["_valfs"] = cache["val_fewshot"]
        rows[(kol, s, k, sd)] = r

    # ---- koşum CSV ----
    skal = [k_ for k_ in dict.fromkeys(k_ for r in rows.values() for k_ in r) if not k_.startswith("_")]
    with open(WS / "sonuclar" / "tur1_kosum.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=skal); w.writeheader()
        for key in sorted(rows):
            w.writerow({k_: rows[key].get(k_) for k_ in skal})

    ozet = {"kollar": KOLLAR}
    # ---- kimlik denetimi: H01 k-shot = ebeveyn; H02 farklı ----
    for kol in VAR:
        ozet[f"{kol}_kshot_ebeveynle_ayni"] = sum(rows[(kol, s, k, sd)]["_ks"] == rows[("EB", s, k, sd)]["_ks"]
                                                  for s in SETS for k in KS for sd in SEEDS)
        ozet[f"{kol}_bitbit_ayni_valfs"] = sum(rows[(kol, s, k, sd)]["valfs_macro_f1"] == rows[("EB", s, k, sd)]["valfs_macro_f1"]
                                               for s in SETS for k in KS for sd in SEEDS)

    # ---- eşleştirilmiş Δ ----
    def esles(kol, metr, s_list, ref="EB"):
        a_ = [rows[(kol, s, k, sd)].get(metr) for s in s_list for k in KS for sd in SEEDS]
        b_ = [rows[(ref, s, k, sd)].get(metr) for s in s_list for k in KS for sd in SEEDS]
        pr = [(x, y_) for x, y_ in zip(a_, b_) if x is not None and y_ is not None and not (isinstance(x, float) and math.isnan(x)) and not (isinstance(y_, float) and math.isnan(y_))]
        if not pr:
            return None
        A = np.array([p[0] for p in pr], float); B = np.array([p[1] for p in pr], float); d = A - B
        p = stats.wilcoxon(A, B, zero_method="wilcox").pvalue if np.any(d != 0) else float("nan")
        return dict(n=len(d), ebeveyn=B.mean(), varyant=A.mean(), delta=d.mean(), arti=int((d > 0).sum()), eksi=int((d < 0).sum()), p_iki_yonlu=p)

    E = []
    metr_listesi = sorted({k_ for r in rows.values() for k_ in r if not k_.startswith("_") and k_ not in
                           ("kol", "run", "set", "k", "seed")})
    for kol in list(VAR) + ["H02-H01"]:
        for s_list, tag in [(["offe"], "offe"), (["tsat"], "tsat"), (["offe", "tsat"], "ikisi")]:
            for metr in metr_listesi:
                if kol == "H02-H01":
                    if "H01" not in VAR or "H02" not in VAR:
                        continue
                    res = esles("H02", metr, s_list, ref="H01")
                else:
                    res = esles(kol, metr, s_list)
                if res:
                    E.append(dict(kol=kol, setler=tag, metrik=metr, **{k_: (round(v, 5) if isinstance(v, float) else v) for k_, v in res.items()}))
    with open(WS / "sonuclar" / "tur1_eslesik.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(E[0])); w.writeheader(); w.writerows(E)

    # ---- hücre tablosu + k≤8 std oranı + çökme ----
    H = []
    for kol in KOLLAR:
        for s in SETS:
            for k in KS:
                rr = [rows[(kol, s, k, sd)] for sd in SEEDS]
                h = dict(kol=kol, set=s, k=k)
                for metr in ["valfs_macro_f1", "val_macro_f1", "valfs_cokme", "val_cokme", "val_ece",
                             "egitim_sure_sn", "gpu_bellek_tepe_mb", "ks_ort_uzunluk"] + \
                            ([f"val_f1_notr", "valfs_f1_notr", "val_kar_notr->positive", "val_kar_notr->negative", "val_kar_negative->notr",
                              "Z1_fp_url_var", "Z1_fp_url_yok", "Z1_checkin_tahmin_pos", "Z1_checkin_mf1", "ks_pos_url", "ks_pos_checkin", "Z5_emoji_fark"]
                             if s == "tsat" else ["val_tahmin_OFF", "val_P_OFF", "val_f1_OFF", "valfs_tahmin_OFF", "Z4_offtahmin_Q4-Q1", "Z4_offtahmin_user_fark"]):
                    xs = np.array([x[metr] for x in rr], float)
                    h[metr + "_ort"] = round(float(np.nanmean(xs)), 4)
                    if metr in ("valfs_macro_f1", "val_macro_f1"):
                        h[metr + "_std"] = round(float(np.std(xs, ddof=1)), 4)
                    if metr.endswith("cokme"):
                        h[metr + "_n"] = int(xs.sum())
                H.append(h)
    with open(WS / "sonuclar" / "tur1_hucre.csv", "w", newline="", encoding="utf-8") as f:
        keys = list(dict.fromkeys(k_ for h in H for k_ in h))
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(H)
    Hd = {(h["kol"], h["set"], h["k"]): h for h in H}
    for kol in VAR:
        oran = {f"{s}_k{k}": round(Hd[(kol, s, k)]["valfs_macro_f1_std"] / Hd[("EB", s, k)]["valfs_macro_f1_std"], 3) for s in SETS for k in (2, 4, 8)}
        ozet[f"{kol}_std_orani_k<=8"] = oran; ozet[f"{kol}_std_orani_k<=8_ortanca"] = float(np.median(list(oran.values())))
        oran16 = {f"{s}_k{k}": round(Hd[(kol, s, k)]["valfs_macro_f1_std"] / Hd[("EB", s, k)]["valfs_macro_f1_std"], 3) for s in SETS for k in (16, 32)}
        ozet[f"{kol}_std_orani_k>=16"] = oran16
    for kol in KOLLAR:
        ozet[f"{kol}_cokme_valfs"] = sum(rows[(kol, s, k, sd)]["valfs_cokme"] for s in SETS for k in KS for sd in SEEDS)
        ozet[f"{kol}_cokme_val"] = sum(rows[(kol, s, k, sd)]["val_cokme"] for s in SETS for k in KS for sd in SEEDS)
        ozet[f"{kol}_cokme_listesi"] = [f"{s}_k{k}_s{sd}" for s in SETS for k in KS for sd in SEEDS if rows[(kol, s, k, sd)]["valfs_cokme"]]
        ozet[f"{kol}_ana"] = float(np.mean([rows[(kol, s, k, sd)]["valfs_macro_f1"] for s in SETS for k in KS for sd in SEEDS]))
        ozet[f"{kol}_ana_val"] = float(np.mean([rows[(kol, s, k, sd)]["val_macro_f1"] for s in SETS for k in KS for sd in SEEDS]))
        # seed-içi hücre std ortalaması (k≤8)
        ozet[f"{kol}_std_ort_k<=8"] = float(np.mean([Hd[(kol, s, k)]["valfs_macro_f1_std"] for s in SETS for k in (2, 4, 8)]))

    # URL kısayol nedensellik izi: k-shot positive URL oranı vs (URL'li − URL'siz) FP farkı, Spearman (n=25)
    for kol in KOLLAR:
        xs = [rows[(kol, "tsat", k, sd)]["ks_pos_url"] for k in KS for sd in SEEDS]
        ys = [rows[(kol, "tsat", k, sd)]["Z1_fp_fark"] for k in KS for sd in SEEDS]
        rr = stats.spearmanr(xs, ys)
        ozet[f"{kol}_Z1_spearman_ksURL_vs_fpfark"] = dict(rho=float(rr.statistic), p=float(rr.pvalue))

    # ---- tamamlayıcılık ----
    T = {}
    if "H01" in VAR and "H02" in VAR:
        keys = [(s, k, sd) for s in SETS for k in KS for sd in SEEDS]
        d1 = np.array([rows[("H01",) + x]["valfs_macro_f1"] - rows[("EB",) + x]["valfs_macro_f1"] for x in keys])
        d2 = np.array([rows[("H02",) + x]["valfs_macro_f1"] - rows[("EB",) + x]["valfs_macro_f1"] for x in keys])
        eb = np.array([rows[("EB",) + x]["valfs_macro_f1"] for x in keys])
        T["spearman_d1_d2"] = dict(zip(["rho", "p"], map(float, stats.spearmanr(d1, d2))))
        T["pearson_d1_d2"] = dict(zip(["r", "p"], map(float, stats.pearsonr(d1, d2))))
        # ebeveyn değerine regresyon-ortalamaya-dönüş kontrolü: d ile ebeveyn korelasyonu
        T["spearman_d1_ebeveyn"] = float(stats.spearmanr(d1, eb).statistic)
        T["spearman_d2_ebeveyn"] = float(stats.spearmanr(d2, eb).statistic)
        # artıklar üzerinden (ebeveyn gürültüsü ortak terimi çıkarılmış) korelasyon: varyantların kendi değerleri
        v1 = eb + d1; v2 = eb + d2
        T["spearman_v1_v2_hucre_ici"] = float(np.nanmean([stats.spearmanr(v1[i:i+5], v2[i:i+5]).statistic for i in range(0, 50, 5)]))
        T["dort_ceyrek"] = dict(ikisi_arti=int(((d1 > 0) & (d2 > 0)).sum()), yalniz_H01=int(((d1 > 0) & (d2 <= 0)).sum()),
                                yalniz_H02=int(((d1 <= 0) & (d2 > 0)).sum()), ikisi_eksi=int(((d1 <= 0) & (d2 <= 0)).sum()))
        T["kahin_max_delta"] = float(np.maximum(d1, d2).mean()); T["toplamsal_delta"] = float(d1.mean() + d2.mean())
        T["H02_eksi_H01"] = dict(delta=float((d2 - d1).mean()), p_iki_yonlu=float(stats.wilcoxon(d2, d1).pvalue),
                                 H02_onde=int((d2 > d1).sum()))
        # set × k-bandı ayrışması
        band = {}
        for s in SETS:
            for nm, kk in [("k<=4", (2, 4)), ("k8", (8,)), ("k>=16", (16, 32))]:
                idx = [i for i, x in enumerate(keys) if x[0] == s and x[1] in kk]
                band[f"{s}_{nm}"] = dict(H01=round(float(d1[idx].mean()) * 100, 2), H02=round(float(d2[idx].mean()) * 100, 2))
        T["band_delta_puan"] = band
        # ebeveyn düşük olduğunda (ebeveynin alt çeyreği) hangisi kurtarıyor
        lo = eb <= np.quantile(eb, 0.25)
        T["ebeveyn_alt_ceyrek"] = dict(n=int(lo.sum()), H01=float(d1[lo].mean()), H02=float(d2[lo].mean()),
                                       H01_ust=float(d1[~lo].mean()), H02_ust=float(d2[~lo].mean()))
        # örnek düzeyi (tam val): ebeveyn hatalarını hangisi düzeltiyor; düzeltmelerin örtüşmesi
        fx = defaultdict(list)
        for x in keys:
            ids, y, y0 = rows[("EB",) + x]["_val"]; _, _, y1 = rows[("H01",) + x]["_val"]; _, _, y2 = rows[("H02",) + x]["_val"]
            c0, c1, c2 = y0 == y, y1 == y, y2 == y
            F1 = ~c0 & c1; F2 = ~c0 & c2; B1 = c0 & ~c1; B2 = c0 & ~c2
            fx["duzelt_H01"].append(F1.sum()); fx["duzelt_H02"].append(F2.sum())
            fx["duzelt_jaccard"].append((F1 & F2).sum() / max(1, (F1 | F2).sum()))
            fx["boz_jaccard"].append((B1 & B2).sum() / max(1, (B1 | B2).sum()))
            fx["H01_H02_tahmin_uyum"].append(np.mean(y1 == y2)); fx["EB_H01_uyum"].append(np.mean(y0 == y1)); fx["EB_H02_uyum"].append(np.mean(y0 == y2))
            fx["hata_ortak_H01_H02"].append(((~c1) & (~c2)).sum() / max(1, ((~c1) | (~c2)).sum()))
            fx["ikisi_de_dogru_eb_yanlis_pay"].append((F1 & F2).sum() / max(1, (~c0).sum()))
            # aynı hatayı yapan ikili: korelasyon (phi) H01 vs H02 doğruluk göstergesi
            fx["phi_dogruluk_H01_H02"].append(np.corrcoef(c1, c2)[0, 1])
            fx["phi_dogruluk_EB_H01"].append(np.corrcoef(c0, c1)[0, 1]); fx["phi_dogruluk_EB_H02"].append(np.corrcoef(c0, c2)[0, 1])
        T["ornek_duzeyi_val"] = {k_: float(np.nanmean(v)) for k_, v in fx.items()}
        for s in SETS:
            sub = [i for i, x in enumerate(keys) if x[0] == s]
            T[f"ornek_duzeyi_val_{s}"] = {k_: float(np.nanmean(np.array(v)[sub])) for k_, v in fx.items()}
    (WS / "sonuclar" / "tur1_tamamlayici.json").write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8")
    (WS / "sonuclar" / "tur1_ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(ozet, ensure_ascii=False, indent=1, default=str))
    print(json.dumps(T, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
