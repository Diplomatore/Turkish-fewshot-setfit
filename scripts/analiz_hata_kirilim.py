#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
analiz_hata_kirilim.py — K3.5 hata analizi (CPU, model çalıştırmaz).

Girdi : WS/runs/*_<varyant-onek>_*/{.done,config.json,metrics.json,preds_val.jsonl,kshot_ids.json}
        WS/data/{offenseval_tr,tsatweets}/{train,val,val_fewshot}.jsonl
Çıktı : WS/sonuclar/hata_kirilim_{hucre,eslesik,sinif,karisiklik,kisayol,valvs,kshot,onsel}.csv
        WS/sonuclar/hata_kirilim_ozet.json (rapor için sayılar)
Kurallar: yalnız rc=0 + metrics_var damgalı koşumlar; TTC'ye bakılmaz; test okunmaz.

Kullanım (WS kökünden):
  PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/analiz_hata_kirilim.py [--onek baseline]
K5'te kazanan varyant için:  --onek H03_xxx  (varyant adı <onek>_<setfit_mmpnet|...>_<offe|tsat>_k<k> kalıbı;
  yöntem alanı serbest: <onek>_<yontem>_<set>_k<k>) → aynı CSV'ler --cikti-onek ile ayrı adla yazılır.
"""
import argparse, csv, json, math, re, sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats
from sklearn.metrics import f1_score, precision_recall_fscore_support, confusion_matrix

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
SETS = {"offe": ("offenseval_tr", ["NOT", "OFF"]), "tsat": ("tsatweets", ["negative", "notr", "positive"])}
KS = [2, 4, 8, 16, 32]
RNG = np.random.default_rng(12345)


def jl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def wcsv(rows, name):
    if not rows:
        return
    keys = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    p = WS / "sonuclar" / name
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    print("yazıldı", p.relative_to(WS), len(rows))


def r4(x):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else round(float(x), 4)


def ece(prob, y, nb=15):
    prob = np.asarray(prob); y = np.asarray(y)
    conf = prob.max(1); pred = prob.argmax(1); acc = (pred == y).astype(float)
    bins = np.linspace(0, 1, nb + 1); e = 0.0
    for i in range(nb):
        m = (conf > bins[i]) & (conf <= bins[i + 1])
        if m.any():
            e += m.mean() * abs(acc[m].mean() - conf[m].mean())
    return e, conf.mean(), acc.mean()


def mf1(y, p, n):
    return f1_score(y, p, labels=list(range(n)), average="macro", zero_division=0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--onek", default="baseline")
    ap.add_argument("--cikti-onek", default="hata_kirilim")
    a = ap.parse_args()
    global wcsv_name
    pat = re.compile(rf"^{re.escape(a.onek)}_(.+)_(offe|tsat)_k(\d+)$")

    # ---- veri ----
    data, feats = {}, {}
    for s, (dn, labs) in SETS.items():
        d = {}
        for b in ["train", "val", "val_fewshot"]:
            d[b] = {r["id"]: r for r in jl(WS / "data" / dn / f"{b}.jsonl")}
        data[s] = d
        f = {}
        for b in ["val", "val_fewshot"]:
            for i, r in d[b].items():
                t = r["text"]
                f[i] = {"url": bool(re.search(r"\bURL\b", t)), "user": "@USER" in t,
                        "emoji_kayip": "??" in t, "checkin": bool(re.search(r"\(@ |I'm at", t)),
                        "len": len(t)}
        feats[s] = f
    # uzunluk çeyrekleri: her set için val üzerinden
    qcut = {s: np.quantile([feats[s][i]["len"] for i in data[s]["val"]], [0.25, 0.5, 0.75]) for s in SETS}

    # ---- koşumlar ----
    runs = []
    for d in sorted((WS / "runs").glob("*/")):
        done, cfg = d / ".done", d / "config.json"
        if not (done.exists() and cfg.exists()):
            continue
        dj = json.loads(done.read_text(encoding="utf-8"))
        if dj.get("rc") != 0 or not dj.get("metrics_var"):
            continue
        c = json.loads(cfg.read_text(encoding="utf-8"))
        m = pat.match(c["varyant"])
        if not m:
            continue
        yon, s, k = m.group(1), m.group(2), int(m.group(3))
        met = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
        preds = jl(d / "preds_val.jsonl")
        ks = json.loads((d / "kshot_ids.json").read_text(encoding="utf-8"))
        runs.append(dict(run=d.name, yontem=yon, set=s, k=k, seed=int(c["seed"]), m=met, preds=preds, kshot=ks["ids"]))
    print("koşum:", len(runs))
    R = {(r["set"], r["k"], r["yontem"], r["seed"]): r for r in runs}
    yontemler = sorted({r["yontem"] for r in runs})
    if len(R) != len(runs):
        print("UYARI: aynı (set,k,yöntem,seed) için birden fazla geçerli koşum!")

    ozet = {"n_kosum": len(runs), "yontemler": yontemler}

    # ---- per-run türetilmiş ölçümler ----
    for r in runs:
        s = r["set"]; labs = SETS[s][1]; n = len(labs)
        for b in ["val", "val_fewshot"]:
            P = [p for p in r["preds"] if p["bolme"] == b]
            y = np.array([p["y"] for p in P]); yh = np.array([p["tahmin"] for p in P])
            prob = np.array([p["olasilik"] for p in P])
            r[b] = dict(P=P, y=y, yh=yh, prob=prob)
        # tutarlılık: metrics.json ile yeniden hesap
        v = r["val_fewshot"]
        r["chk"] = abs(mf1(v["y"], v["yh"], n) - r["m"]["valfs_macro_f1"])

    ozet["max_metrik_yeniden_hesap_farki"] = max(r["chk"] for r in runs)

    # ---- 1) hücre tablosu ----
    hucre = []
    for s in SETS:
        labs = SETS[s][1]; n = len(labs)
        for k in KS:
            for yon in yontemler:
                rr = [R[(s, k, yon, sd)] for sd in range(5) if (s, k, yon, sd) in R]
                if not rr:
                    continue
                row = dict(set=s, k=k, yontem=yon, n=len(rr))
                for key in ["valfs_macro_f1", "val_macro_f1", "valfs_accuracy", "val_accuracy", "egitim_sure_sn", "toplam_sure_sn", "n_adim"]:
                    xs = [x["m"][key] for x in rr]
                    row[key + "_ort"] = r4(np.mean(xs)); row[key + "_std"] = r4(np.std(xs, ddof=1) if len(xs) > 1 else 0)
                    if key == "valfs_macro_f1":
                        row["valfs_macro_f1_min"] = r4(min(xs)); row["valfs_macro_f1_max"] = r4(max(xs))
                for b, tag in [("val_fewshot", "valfs"), ("val", "val")]:
                    pf = np.mean([precision_recall_fscore_support(x[b]["y"], x[b]["yh"], labels=list(range(n)), zero_division=0)[2] for x in rr], 0)
                    for j, l in enumerate(labs):
                        row[f"{tag}_f1_{l}"] = r4(pf[j])
                    # çökme: tahminlerin >%90'ı tek sınıf
                    col = [Counter(x[b]["yh"].tolist()).most_common(1)[0][1] / len(x[b]["yh"]) for x in rr]
                    row[f"{tag}_cokme_n"] = sum(c > 0.9 for c in col)
                    row[f"{tag}_baskin_sinif_orani_ort"] = r4(np.mean(col))
                    es = [ece(x[b]["prob"], x[b]["y"]) for x in rr]
                    row[f"{tag}_ece_ort"] = r4(np.mean([e[0] for e in es]))
                    row[f"{tag}_guven_ort"] = r4(np.mean([e[1] for e in es]))
                row["bitbit_ayni_seed_cifti"] = sum(
                    1 for i in range(len(rr)) for j in range(i + 1, len(rr))
                    if rr[i]["m"]["valfs_macro_f1"] == rr[j]["m"]["valfs_macro_f1"] and np.array_equal(rr[i]["val"]["yh"], rr[j]["val"]["yh"]))
                hucre.append(row)
    wcsv(hucre, f"{a.cikti_onek}_hucre.csv")

    # ---- k-shot örnek denetimi ----
    kshot = []
    for s in SETS:
        for k in KS:
            for sd in range(5):
                ids = {yon: R[(s, k, yon, sd)]["kshot"] for yon in yontemler if (s, k, yon, sd) in R}
                vals = list(ids.values())
                ayni = all(sorted(v) == sorted(vals[0]) for v in vals) if vals else None
                sira_ayni = all(v == vals[0] for v in vals) if vals else None
                y0 = vals[0]
                lab = Counter(data[s]["train"][i]["label_text"] for i in y0)
                row = dict(set=s, k=k, seed=sd, n=len(y0), yontemler_ayni_ornek=ayni, yontemler_ayni_sira=sira_ayni,
                           sinif_dagilimi=";".join(f"{l}:{c}" for l, c in sorted(lab.items())))
                if k > 2 and (s, k // 2, yontemler[0], sd) in R:
                    prev = set(R[(s, k // 2, yontemler[0], sd)]["kshot"])
                    row["onceki_k_kumesini_kapsar"] = prev <= set(y0)
                    row["onceki_k_ortak"] = len(prev & set(y0))
                if s == "tsat":
                    for l in SETS[s][1]:
                        ii = [i for i in y0 if data[s]["train"][i]["label_text"] == l]
                        row[f"url_orani_{l}"] = r4(np.mean([bool(re.search(r"\bURL\b", data[s]["train"][i]["text"])) for i in ii]))
                kshot.append(row)
    # seed'ler arası örtüşme
    for s in SETS:
        for k in KS:
            sets_ = [set(R[(s, k, yontemler[0], sd)]["kshot"]) for sd in range(5)]
            ov = [len(sets_[i] & sets_[j]) for i in range(5) for j in range(i + 1, 5)]
            ozet.setdefault("seedler_arasi_kshot_ortusme_max", {})[f"{s}_k{k}"] = max(ov)
    wcsv(kshot, f"{a.cikti_onek}_kshot.csv")
    ozet["kshot_yontemler_ayni_ornek_hepsi"] = all(r["yontemler_ayni_ornek"] for r in kshot)
    ozet["kshot_ic_ice_hepsi"] = all(r.get("onceki_k_kumesini_kapsar", True) for r in kshot)

    # ---- 2) eşleştirilmiş fark (SetFit − FT) + yöntemler arası korelasyon ----
    A, B = "setfit_mmpnet", "ft_berturk"
    esl = []
    for s in SETS:
        pool = defaultdict(list)
        for k in KS:
            for metric in ["valfs_macro_f1", "val_macro_f1"]:
                a_ = [R[(s, k, A, sd)]["m"][metric] for sd in range(5)]
                b_ = [R[(s, k, B, sd)]["m"][metric] for sd in range(5)]
                d = np.array(a_) - np.array(b_)
                pool[metric] += list(d)
                w = stats.wilcoxon(a_, b_, zero_method="wilcox", alternative="two-sided") if np.any(d != 0) else None
                sg = stats.binomtest(int((d > 0).sum()), int((d != 0).sum()), 0.5) if np.any(d != 0) else None
                rho = stats.pearsonr(a_, b_)[0] if np.std(a_) > 0 and np.std(b_) > 0 else float("nan")
                esl.append(dict(set=s, k=k, metrik=metric, setfit_ort=r4(np.mean(a_)), ft_ort=r4(np.mean(b_)),
                                fark_ort=r4(d.mean()), fark_std=r4(d.std(ddof=1)), setfit_onde_seed=int((d > 0).sum()),
                                wilcoxon_p=r4(w.pvalue) if w else None, isaret_p=r4(sg.pvalue) if sg else None,
                                yontemler_arasi_pearson=r4(rho),
                                fark_seedler=";".join(f"{x:+.3f}" for x in d)))
        for metric, d in pool.items():
            d = np.array(d)
            w = stats.wilcoxon(d); sg = stats.binomtest(int((d > 0).sum()), int((d != 0).sum()), 0.5)
            esl.append(dict(set=s, k="tum(25)", metrik=metric, fark_ort=r4(d.mean()), fark_std=r4(d.std(ddof=1)),
                            setfit_onde_seed=int((d > 0).sum()), wilcoxon_p=r4(w.pvalue), isaret_p=r4(sg.pvalue)))
    wcsv(esl, f"{a.cikti_onek}_eslesik.csv")

    # ---- 3) sınıf bazlı + karışıklık ----
    sinif, kar = [], []
    for s in SETS:
        labs = SETS[s][1]; n = len(labs)
        for k in KS:
            for yon in yontemler:
                rr = [R[(s, k, yon, sd)] for sd in range(5)]
                for b in ["val_fewshot", "val"]:
                    pr = np.array([precision_recall_fscore_support(x[b]["y"], x[b]["yh"], labels=list(range(n)), zero_division=0)[:3] for x in rr])
                    predfrac = np.mean([np.bincount(x[b]["yh"], minlength=n) / len(x[b]["yh"]) for x in rr], 0)
                    for j, l in enumerate(labs):
                        sinif.append(dict(set=s, k=k, yontem=yon, bolme=b, sinif=l,
                                          precision_ort=r4(pr[:, 0, j].mean()), recall_ort=r4(pr[:, 1, j].mean()),
                                          recall_std=r4(pr[:, 1, j].std(ddof=1)), f1_ort=r4(pr[:, 2, j].mean()),
                                          f1_std=r4(pr[:, 2, j].std(ddof=1)), tahmin_orani=r4(predfrac[j]),
                                          gercek_orani=r4(np.mean(rr[0][b]["y"] == j))))
                    cm = sum(confusion_matrix(x[b]["y"], x[b]["yh"], labels=list(range(n))) for x in rr)
                    cmn = cm / cm.sum(1, keepdims=True)
                    for i, li in enumerate(labs):
                        kar.append(dict(set=s, k=k, yontem=yon, bolme=b, gercek=li,
                                        **{f"tahmin_{lj}": int(cm[i, j]) for j, lj in enumerate(labs)},
                                        **{f"oran_{lj}": r4(cmn[i, j]) for j, lj in enumerate(labs)}))
    wcsv(sinif, f"{a.cikti_onek}_sinif.csv")
    wcsv(kar, f"{a.cikti_onek}_karisiklik.csv")

    # ---- 4) kısayol / alt-grup kırılımı (bolme = val, tam; n büyük) ----
    def grup(s, i):
        f = feats[s][i]; g = []
        g.append(("url", "var" if f["url"] else "yok"))
        g.append(("user", "var" if f["user"] else "yok"))
        if s == "tsat":
            g.append(("emoji_kayip", "var" if f["emoji_kayip"] else "yok"))
            g.append(("checkin", "var" if f["checkin"] else "yok"))
        q = int(np.searchsorted(qcut[s], f["len"], side="right"))
        g.append(("uzunluk_ceyrek", f"Q{q + 1}"))
        return g

    kis = []
    for s in SETS:
        labs = SETS[s][1]; n = len(labs)
        for k in KS:
            for yon in yontemler:
                rr = [R[(s, k, yon, sd)] for sd in range(5)]
                for b in ["val", "val_fewshot"]:
                    acc = defaultdict(lambda: defaultdict(list))
                    for x in rr:
                        P = x[b]["P"]
                        G = defaultdict(list)
                        for p in P:
                            for g in grup(s, p["id"]):
                                G[g].append(p)
                        for g, ps in G.items():
                            y = np.array([p["y"] for p in ps]); yh = np.array([p["tahmin"] for p in ps])
                            acc[g]["n"].append(len(ps)); acc[g]["acc"].append((y == yh).mean())
                            acc[g]["mf1"].append(mf1(y, yh, n))
                            acc[g]["pred"].append(np.bincount(yh, minlength=n) / len(yh))
                            acc[g]["true"].append(np.bincount(y, minlength=n) / len(y))
                            for j in range(n):
                                m_ = y == j
                                acc[g][f"rec{j}"].append((yh[m_] == j).mean() if m_.any() else np.nan)
                    for g, d in sorted(acc.items()):
                        row = dict(set=s, k=k, yontem=yon, bolme=b, ozellik=g[0], deger=g[1], n=d["n"][0],
                                   acc_ort=r4(np.mean(d["acc"])), macro_f1_ort=r4(np.mean(d["mf1"])))
                        pm = np.mean(d["pred"], 0); tm = np.mean(d["true"], 0)
                        for j, l in enumerate(labs):
                            row[f"gercek_{l}"] = r4(tm[j]); row[f"tahmin_{l}"] = r4(pm[j])
                            row[f"recall_{l}"] = r4(np.nanmean(d[f"rec{j}"]))
                        kis.append(row)
    wcsv(kis, f"{a.cikti_onek}_kisayol.csv")

    # URL kısayolu: k-shot positive'lerdeki URL oranı ile val'de URL'li notr/negatif → positive tahmini arasındaki ilişki
    urlrel = []
    for yon in yontemler:
        for k in KS:
            for sd in range(5):
                x = R[("tsat", k, yon, sd)]
                P = x["val"]["P"]
                nonpos_url = [p for p in P if feats["tsat"][p["id"]]["url"] and p["y"] != 2]
                nonpos_nourl = [p for p in P if not feats["tsat"][p["id"]]["url"] and p["y"] != 2]
                ids = x["kshot"]
                pos = [i for i in ids if data["tsat"]["train"][i]["label"] == 2]
                urlrel.append((yon, k, sd, np.mean([bool(re.search(r"\bURL\b", data["tsat"]["train"][i]["text"])) for i in pos]),
                               np.mean([p["tahmin"] == 2 for p in nonpos_url]), np.mean([p["tahmin"] == 2 for p in nonpos_nourl])))
    ur = {}
    for yon in yontemler:
        u = [t for t in urlrel if t[0] == yon]
        fp_url = np.mean([t[4] for t in u]); fp_no = np.mean([t[5] for t in u])
        rho = stats.spearmanr([t[3] for t in u], [t[4] - t[5] for t in u])
        ur[yon] = dict(yanlis_positive_url_var=r4(fp_url), yanlis_positive_url_yok=r4(fp_no),
                       spearman_kshotURL_vs_fark=r4(rho.statistic), p=r4(rho.pvalue), n=len(u))
    ozet["tsat_url_kisayolu"] = ur

    # ---- 5) val vs val_fewshot ----
    vv = []
    for s in SETS:
        xs = [r for r in runs if r["set"] == s]
        rho_all = stats.spearmanr([r["m"]["valfs_macro_f1"] for r in xs], [r["m"]["val_macro_f1"] for r in xs])
        vv.append(dict(set=s, duzey="tum_kosumlar", n=len(xs), spearman=r4(rho_all.statistic), p=r4(rho_all.pvalue)))
        cm_ = [h for h in hucre if h["set"] == s]
        rc = stats.spearmanr([h["valfs_macro_f1_ort"] for h in cm_], [h["val_macro_f1_ort"] for h in cm_])
        vv.append(dict(set=s, duzey="hucre_ortalamalari", n=len(cm_), spearman=r4(rc.statistic), p=r4(rc.pvalue)))
        for yon in yontemler:
            within = []
            for k in KS:
                a_ = [R[(s, k, yon, sd)]["m"]["valfs_macro_f1"] for sd in range(5)]
                b_ = [R[(s, k, yon, sd)]["m"]["val_macro_f1"] for sd in range(5)]
                rr_ = stats.spearmanr(a_, b_).statistic
                within.append(rr_)
                vv.append(dict(set=s, duzey=f"hucre_ici_seedler_{yon}_k{k}", n=5, spearman=r4(rr_)))
            vv.append(dict(set=s, duzey=f"hucre_ici_ortalama_{yon}", n=5 * len(KS), spearman=r4(np.nanmean(within))))
        # SetFit−FT fark işareti iki bölmede aynı mı
        agree = 0; tot = 0
        for k in KS:
            for sd in range(5):
                d1 = R[(s, k, A, sd)]["m"]["valfs_macro_f1"] - R[(s, k, B, sd)]["m"]["valfs_macro_f1"]
                d2 = R[(s, k, A, sd)]["m"]["val_macro_f1"] - R[(s, k, B, sd)]["m"]["val_macro_f1"]
                agree += (np.sign(d1) == np.sign(d2)); tot += 1
        vv.append(dict(set=s, duzey="setfit-ft_fark_isareti_uyumu", n=tot, spearman=r4(agree / tot)))
    # 1 örnek kaç puan: her koşumda rastgele 1 yanlışı doğruya çevir → Δ makro-F1 (val_fewshot)
    one = {}
    for s in SETS:
        n = len(SETS[s][1]); ds = []
        for r in [x for x in runs if x["set"] == s]:
            v = r["val_fewshot"]; wrong = np.where(v["y"] != v["yh"])[0]
            base = mf1(v["y"], v["yh"], n)
            for i in RNG.choice(wrong, min(20, len(wrong)), replace=False):
                yh = v["yh"].copy(); yh[i] = v["y"][i]; ds.append(mf1(v["y"], yh, n) - base)
        one[s] = dict(n_valfs=len(data[s]["val_fewshot"]), acc_puan=r4(100 / len(data[s]["val_fewshot"])),
                      mf1_puan_ort=r4(100 * np.mean(ds)), mf1_puan_p90=r4(100 * np.quantile(ds, 0.9)))
    ozet["bir_ornek"] = one
    # değerlendirme örneklem gürültüsü: valfs makro-F1'in örnek-bootstrap SE'si (koşum başına, 500 tekrar) ve
    # aynı seed SetFit−FT farkının bootstrap SE'si (örnekler eşleşik)
    boot = {}
    for s in SETS:
        n = len(SETS[s][1]); se1, se2 = [], []
        for k in KS:
            for sd in range(5):
                va = R[(s, k, A, sd)]["val_fewshot"]; vb = R[(s, k, B, sd)]["val_fewshot"]
                assert np.array_equal(va["y"], vb["y"])
                N = len(va["y"]); bs1, bs2 = [], []
                for _ in range(300):
                    ii = RNG.integers(0, N, N)
                    fa = mf1(va["y"][ii], va["yh"][ii], n); fb = mf1(vb["y"][ii], vb["yh"][ii], n)
                    bs1.append(fa); bs2.append(fa - fb)
                se1.append(np.std(bs1)); se2.append(np.std(bs2))
        boot[s] = dict(valfs_mf1_bootstrap_se_ort=r4(np.mean(se1)), setfit_ft_fark_bootstrap_se_ort=r4(np.mean(se2)))
    ozet["bootstrap"] = boot
    # MDE: eşleştirilmiş, 5 seed, iki yönlü α=.05, güç .8 → (t_{.975,4}+t_{.8,4})·σ_d/√5 ;
    # σ_d = σ_hücre·√(2(1−ρ)), ρ ∈ {0, 0.5, gözlenen yöntemler-arası}; ana metrik (10 hücre ort., 50 üçlü) için σ_d/√50
    t4 = stats.t.ppf(0.975, 4) + stats.t.ppf(0.8, 4)
    t49 = stats.t.ppf(0.975, 49) + stats.t.ppf(0.8, 49)
    mde = []
    for yon in yontemler:
        sig = {(h["set"], h["k"]): h["valfs_macro_f1_std"] for h in hucre if h["yontem"] == yon}
        for rho in [0.0, 0.5, 0.8]:
            per = {f"{s}_k{k}": r4(100 * t4 * v * math.sqrt(2 * (1 - rho)) / math.sqrt(5)) for (s, k), v in sig.items()}
            sd_all = math.sqrt(np.mean([v ** 2 for v in sig.values()])) * math.sqrt(2 * (1 - rho))
            mde.append(dict(yontem=yon, rho=rho, ana_metrik_mde_puan=r4(100 * t49 * sd_all / math.sqrt(50)), **per))
    wcsv(mde, f"{a.cikti_onek}_mde.csv")
    wcsv(vv, f"{a.cikti_onek}_valvs.csv")

    # ---- 6) önsel tanısı: dengeli k-shot → doğal öncelli val; train önseliyle olasılık düzeltmesi (val'e bakmadan) ----
    on = []
    for s in SETS:
        labs = SETS[s][1]; n = len(labs)
        prior = np.bincount([r["label"] for r in data[s]["train"].values()], minlength=n).astype(float)
        prior /= prior.sum()
        for k in KS:
            for yon in yontemler:
                f0, f1_, a0, a1, g0, g1 = [], [], [], [], [], []
                for sd in range(5):
                    w = R[(s, k, yon, sd)]["val_fewshot"]
                    g0.append(mf1(w["y"], w["yh"], n)); g1.append(mf1(w["y"], (w["prob"] * prior[None, :]).argmax(1), n))
                    v = R[(s, k, yon, sd)]["val"]
                    adj = v["prob"] * prior[None, :] * n  # dengeli eğitim önseli (1/n) → train önseli
                    yh2 = adj.argmax(1)
                    f0.append(mf1(v["y"], v["yh"], n)); f1_.append(mf1(v["y"], yh2, n))
                    a0.append((v["y"] == v["yh"]).mean()); a1.append((v["y"] == yh2).mean())
                on.append(dict(set=s, k=k, yontem=yon, val_mf1=r4(np.mean(f0)), val_mf1_onsel_duzeltme=r4(np.mean(f1_)),
                               delta_mf1=r4(np.mean(f1_) - np.mean(f0)), val_acc=r4(np.mean(a0)),
                               val_acc_onsel_duzeltme=r4(np.mean(a1)), valfs_mf1=r4(np.mean(g0)),
                               valfs_mf1_onsel_duzeltme=r4(np.mean(g1)), valfs_delta_mf1=r4(np.mean(g1) - np.mean(g0)), train_onsel=";".join(f"{p:.3f}" for p in prior)))
    wcsv(on, f"{a.cikti_onek}_onsel.csv")

    (WS / "sonuclar" / f"{a.cikti_onek}_ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(ozet, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
