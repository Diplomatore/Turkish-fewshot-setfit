#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
analiz_tur3_h05a.py — K4 tur-3 tahlili, kart H05a (gövde emrecan → multilingual-e5-base; ebeveyn H04). deney-tahlilci mod 2.
CPU; model çalıştırmaz, torch import etmez. `analiz_tur2.kosum_satiri` ve `analiz_tur1` yardımcılarını AYNEN kullanır (aynı tanımlar);
analiz_tur1/analiz_tur2 dosyalarına ve tur1_*/tur2_* çıktılarına dokunulmaz. H06a koşumlarına BAKILMAZ (yalnız EB/H01/H02/H04/H05a).

Kapsam kilitleri: yalnız OffE + TSAT, bölmeler val / val_fewshot. TTC ve test okunmaz.
Koşum seçimi analiz_tur1.topla ile aynı: config.varyant TAM eşleşme, .done rc=0 + metrics_var, aşama 2–3.

Kullanım (WS kökü): OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/analiz_tur3_h05a.py
Çıktı: sonuclar/tur3_h05a_kosum.csv, tur3_h05a_eslesik.csv, tur3_h05a_hucre.csv, tur3_h05a_ozet.json
"""
import csv, hashlib, json, re, sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analiz_tur1 as A  # noqa: E402
import analiz_tur2 as T2  # noqa: E402

WS = A.WS
SETS, KS, SEEDS = A.SETS, A.KS, list(A.SEEDS)
KOLLAR = {"EB": "baseline_setfit_mmpnet", "H01": "H01_setfit_emrecan", "H02": "H02_setfit_mmpnet_kmeans",
          "H04": "H04_setfit_emrecan_h02sec", "H05a": "H05a_setfit_e5_h02sec"}
OUT = WS / "sonuclar"
KEYS = [(s, k, sd) for s in SETS for k in KS for sd in SEEDS]
KOTU5 = [("offe", 2, 2), ("offe", 2, 3), ("offe", 2, 4), ("offe", 4, 2), ("offe", 4, 4)]   # tahlil-tur2 §6 madde 1
rng = np.random.default_rng(20261002)
E5_SHA = "d128750597153bb5987e10b1c3493a34e5a4502a"


def kayiplar(d):
    t = (d / "stdout.log").read_text(encoding="utf-8", errors="replace")
    el = [float(x) for x in re.findall(r"'embedding_loss': ([0-9.eE+-]+)", t)]
    tl = re.findall(r"'train_loss': ([0-9.eE+-]+)", t)
    return (el[0] if el else np.nan, el[-1] if el else np.nan, float(tl[-1]) if tl else np.nan)


def hl(d):
    d = np.asarray(d, float); w = (d[:, None] + d[None, :]) / 2
    return float(np.median(w[np.triu_indices(len(d))]))


def ozet_d(d):
    d = np.asarray(d, float)
    return dict(n=len(d), delta=float(d.mean()), medyan=float(np.median(d)), HL=hl(d), arti=int((d > 0).sum()), eksi=int((d < 0).sum()),
                p_tek_greater=float(stats.wilcoxon(d, alternative="greater", zero_method="wilcox").pvalue),
                p_iki=float(stats.wilcoxon(d, zero_method="wilcox").pvalue), GA95=T2.boot_ci(d))


def main():
    import re as _re
    data, feats, qcut = {}, {}, {}
    for s, (dn, labs) in SETS.items():
        d = {b: {r["id"]: r for r in A.jl(WS / "data" / dn / f"{b}.jsonl")} for b in ["train", "val", "val_fewshot"]}
        data[s] = d; f = {}
        for b in ["val", "val_fewshot"]:
            for i, r in d[b].items():
                t = r["text"]
                f[i] = dict(url=bool(_re.search(r"\bURL\b", t)), user="@USER" in t, emoji="??" in t,
                            checkin=bool(_re.search(r"\(@ |I'm at", t)), len=len(t))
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
        rows[(kol, s, k, sd)] = T2.kosum_satiri(kol, s, k, sd, d, data, feats, qcut, denetim[kol])
        if kol in ("H04", "H05a"):
            l0, l1, tl = kayiplar(d)
            rows[(kol, s, k, sd)].update(kayip_ilk=l0, kayip_son=l1, kayip_ort=tl)
    ozet["denetim"] = {k_: dict(v) for k_, v in denetim.items()}

    # ---- H05a mekanik denetim (bağımsız: dosyalardan) ----
    md = Counter()
    for (s, k, sd) in KEYS:
        h5, h4, h2 = (rows[(c, s, k, sd)] for c in ("H05a", "H04", "H02"))
        m5 = h5["_met"]
        md["kshot_ayni_H02_dosya"] += int(h5["_ks"] == h2["_ks"])
        md["kshot_ayni_H04_dosya"] += int(h5["_ks"] == h4["_ks"])
        sf = WS / m5["secim_dosyasi"]
        md["secim_sha_dosya_eslesir"] += int(hashlib.sha256(sf.read_bytes()).hexdigest() == m5["secim_sha256"] == h2["_met"].get("secim_sha256"))
        md["h02_run_eslesir"] += int(m5.get("h02_run") == h2["run"]); md["h04_run_eslesir"] += int(m5.get("h04_run") == h4["run"])
        md["onek_uygulandi"] += int(m5.get("onek_uygulandi") == 1); md["onek_cift_sifir"] += int(m5.get("onek_cift") == 0)
        md["onek_egitim_tam"] += int(m5.get("onek_n_egitim_onekli") == m5.get("onek_n_egitim_metin") == len(h5["_ks"]))
        nb = len(data[s]["val"]) + len(data[s]["val_fewshot"])
        md["onek_cikarim_tam"] += int(m5.get("onek_n_cikarim_onekli") == m5.get("onek_n_cikarim_metin") == nb)
        md["govde_normalize"] += int(m5.get("govde_normalize") == 1)
        md["govde_moduller_TPN"] += int(m5.get("govde_moduller") == "Transformer,Pooling,Normalize")
        md["sozluk_250002"] += int(m5.get("govde_sozluk") == 250002)
        md["havuzlama_mean"] += int(str(m5.get("govde_havuzlama")) in ("mean", "['mean']") or "mean" in str(m5.get("govde_havuzlama")))
        md["model_sha_e5"] += int(m5.get("model_sha") == E5_SHA)
        md["param_aralikta"] += int(2.70e8 <= h5["param_sayisi"] <= 2.85e8)
        md["n_adim_H04_ayni"] += int(h5["n_adim"] == h4["n_adim"]); md["n_cift_H04_ayni"] += int(h5["n_cift"] == h4["n_cift"])
        md["gpu_tasma_sifir"] += int(m5.get("gpu_tasma") == 0); md["gomme_donuk"] += int(m5.get("govde_gomme_donuk") == 1)
        md["max_seq_256"] += int(m5.get("govde_max_seq_length") == 256)
        md["bitbit_valfs_H04"] += int(h5["valfs_macro_f1"] == h4["valfs_macro_f1"])
        md["bitbit_tahmin_H04_valfs"] += int(np.array_equal(h5["_valfs"][2], h4["_valfs"][2]))
        md["plasebo_alan_sifir"] += int(m5.get("plasebo_metrik_ayni_H04") == 0)
    ozet["H05a_mekanik"] = dict(md)
    # preds uzunluk alanı özgün metinle mi (önek eklenmemiş uzunluk)
    ornek = R[("H05a", "offe", 8, 0)]
    P = A.jl(ornek / "preds_val.jsonl")
    ozet["preds_uzunluk_ozgun"] = int(all(p["uzunluk_kar"] == len(data["offe"][p["bolme"]][p["id"]]["text"]) for p in P))
    ozet["preds_uzunluk_girdi_7fazla"] = int(all(p.get("uzunluk_kar_girdi") == p["uzunluk_kar"] + 7 for p in P))
    # kontrol satırı
    kon = sorted((WS / "runs").glob("*_kontrol_H05a_emrecan_onekyok_offe_k8_s0"))
    ref = R[("H04", "offe", 8, 0)]
    if kon:
        a_ = json.loads((kon[-1] / "metrics.json").read_text(encoding="utf-8")); b_ = json.loads((ref / "metrics.json").read_text(encoding="utf-8"))
        pa = [p["tahmin"] for p in A.jl(kon[-1] / "preds_val.jsonl")]; pb = [p["tahmin"] for p in A.jl(ref / "preds_val.jsonl")]
        oa = [p["olasilik"] for p in A.jl(kon[-1] / "preds_val.jsonl")]; ob = [p["olasilik"] for p in A.jl(ref / "preds_val.jsonl")]
        ozet["kontrol"] = dict(run=kon[-1].name, ref=ref.name, valfs=a_["valfs_macro_f1"], ref_valfs=b_["valfs_macro_f1"],
                               val=a_["val_macro_f1"], ref_val=b_["val_macro_f1"], tahmin_bitbit=pa == pb, olasilik_bitbit=oa == ob,
                               n=len(pa))

    # ---- koşum CSV (yalnız H04 + H05a) ----
    skal = [k_ for k_ in dict.fromkeys(k_ for r in rows.values() for k_ in r) if not k_.startswith("_")]
    with open(OUT / "tur3_h05a_kosum.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=skal); w.writeheader()
        for key in sorted(rows):
            if key[0] in ("H04", "H05a"):
                w.writerow({k_: rows[key].get(k_) for k_ in skal})

    # ---- ana Δ: tümü, kötü-5 hariç, set, k-bandı ----
    def d_vec(a, b, keys, metr="valfs_macro_f1"):
        return np.array([rows[(a,) + x][metr] - rows[(b,) + x][metr] for x in keys], float)
    D = {}
    D["tum_50"] = ozet_d(d_vec("H05a", "H04", KEYS))
    D["kotu5_haric_45"] = ozet_d(d_vec("H05a", "H04", [x for x in KEYS if x not in KOTU5]))
    D["kotu5_yalniz"] = dict(d=[float(v) for v in d_vec("H05a", "H04", KOTU5)], ort=float(d_vec("H05a", "H04", KOTU5).mean()),
                             H04=[rows[("H04",) + x]["valfs_macro_f1"] for x in KOTU5], H05a=[rows[("H05a",) + x]["valfs_macro_f1"] for x in KOTU5],
                             H02=[rows[("H02",) + x]["valfs_macro_f1"] for x in KOTU5])
    for s in SETS:
        D[f"set_{s}"] = ozet_d(d_vec("H05a", "H04", [x for x in KEYS if x[0] == s]))
        D[f"set_{s}_kotu5_haric"] = ozet_d(d_vec("H05a", "H04", [x for x in KEYS if x[0] == s and x not in KOTU5]))
    for band, kk in (("k<=4", (2, 4)), ("k=8", (8,)), ("k>=16", (16, 32))):
        D[f"band_{band}"] = ozet_d(d_vec("H05a", "H04", [x for x in KEYS if x[1] in kk]))
    D["tam_val_50"] = ozet_d(d_vec("H05a", "H04", KEYS, "val_macro_f1"))
    for ref in ("H02", "H01", "EB"):
        D[f"H05a-{ref}_50"] = ozet_d(d_vec("H05a", ref, KEYS))
    ozet["delta"] = D
    # seed korelasyonu (hücre-içi) H05a vs H04
    cors = []
    for s in SETS:
        for k in KS:
            x = [rows[("H05a", s, k, sd)]["valfs_macro_f1"] for sd in SEEDS]; y = [rows[("H04", s, k, sd)]["valfs_macro_f1"] for sd in SEEDS]
            cors.append(float(np.corrcoef(x, y)[0, 1]))
    ozet["hucre_ici_seed_kor_ort"] = float(np.nanmean(cors))

    # ---- ikincil metrikler Δ (H05a − H04), iki yönlü, tanımlayıcı ----
    metr_listesi = sorted({k_ for r in rows.values() for k_ in r if not k_.startswith("_") and k_ not in
                           ("kol", "run", "set", "k", "seed", "valfs_baskin_sinif", "val_baskin_sinif")})
    E = []
    for a, b in [("H05a", "H04"), ("H05a", "H02"), ("H05a", "H01")]:
        for sl, tag in [(["offe"], "offe"), (["tsat"], "tsat"), (["offe", "tsat"], "ikisi")]:
            for metr in metr_listesi:
                x = np.array([rows[(a, s, k, sd)].get(metr) if rows[(a, s, k, sd)].get(metr) is not None else np.nan for s in sl for k in KS for sd in SEEDS], float)
                y_ = np.array([rows[(b, s, k, sd)].get(metr) if rows[(b, s, k, sd)].get(metr) is not None else np.nan for s in sl for k in KS for sd in SEEDS], float)
                ok = ~(np.isnan(x) | np.isnan(y_))
                if not ok.any():
                    continue
                d = x[ok] - y_[ok]
                E.append(dict(kol=f"{a}-{b}", setler=tag, metrik=metr, n=int(ok.sum()), ref=round(float(y_[ok].mean()), 5),
                              varyant=round(float(x[ok].mean()), 5), delta=round(float(d.mean()), 5), arti=int((d > 0).sum()),
                              eksi=int((d < 0).sum()), p_iki_yonlu=round(T2.wil(d), 6) if np.any(d != 0) else None))
    with open(OUT / "tur3_h05a_eslesik.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(E[0])); w.writeheader(); w.writerows(E)

    # ---- hücre tablosu ----
    H = []
    for kol in KOLLAR:
        for s in SETS:
            for k in KS:
                rr = [rows[(kol, s, k, sd)] for sd in SEEDS]
                h = dict(kol=kol, set=s, k=k)
                ml = ["valfs_macro_f1", "val_macro_f1", "valfs_cokme", "val_ece", "valfs_ece", "val_guven", "valfs_guven"]
                ml += (["val_f1_notr", "valfs_f1_notr", "Z1_fp_url_var", "Z1_fp_url_yok", "valfs_tahmin_positive", "valfs_tahmin_notr"]
                       if s == "tsat" else ["val_tahmin_OFF", "valfs_tahmin_OFF", "valfs_f1_OFF", "valfs_f1_NOT", "Z4_offtahmin_Q4-Q1"])
                for metr in ml:
                    xs = np.array([x[metr] for x in rr], float)
                    h[metr + "_ort"] = round(float(np.nanmean(xs)), 4)
                    if metr in ("valfs_macro_f1", "val_macro_f1"):
                        h[metr + "_std"] = round(float(np.std(xs, ddof=1)), 4)
                    if metr.endswith("cokme"):
                        h[metr + "_n"] = int(xs.sum())
                if kol in ("H04", "H05a"):
                    h["kayip_ilk_ort"] = round(float(np.mean([x["kayip_ilk"] for x in rr])), 4)
                    h["kayip_son_ort"] = round(float(np.mean([x["kayip_son"] for x in rr])), 5)
                H.append(h)
    with open(OUT / "tur3_h05a_hucre.csv", "w", newline="", encoding="utf-8") as f:
        keys = list(dict.fromkeys(k_ for h in H for k_ in h))
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(H)
    Hd = {(h["kol"], h["set"], h["k"]): h for h in H}
    oran = {f"{s}_k{k}": round(Hd[("H05a", s, k)]["valfs_macro_f1_std"] / Hd[("H04", s, k)]["valfs_macro_f1_std"], 3) for s in SETS for k in (2, 4, 8)}
    ozet["ong1_std_orani_k<=8"] = oran; ozet["ong1_std_orani_ortanca"] = float(np.median(list(oran.values())))
    for kol in KOLLAR:
        ozet[f"{kol}_ana"] = float(np.mean([rows[(kol,) + x]["valfs_macro_f1"] for x in KEYS]))
        ozet[f"{kol}_ana_val"] = float(np.mean([rows[(kol,) + x]["val_macro_f1"] for x in KEYS]))
        for s in SETS:
            ozet[f"{kol}_ana_{s}"] = float(np.mean([rows[(kol,) + x]["valfs_macro_f1"] for x in KEYS if x[0] == s]))
        ozet[f"{kol}_cokme_valfs"] = sum(rows[(kol,) + x]["valfs_cokme"] for x in KEYS)
        ozet[f"{kol}_cokme_listesi"] = [f"{s}_k{k}_s{sd}:{rows[(kol, s, k, sd)]['valfs_baskin_sinif']}" for (s, k, sd) in KEYS if rows[(kol, s, k, sd)]["valfs_cokme"]]
    for kol in ("H04", "H05a"):
        for metr in ("kayip_ilk", "kayip_son", "kayip_ort", "egitim_sure_sn", "gpu_bellek_tepe_mb", "val_guven", "valfs_guven", "val_ece", "valfs_ece"):
            ozet[f"{kol}_{metr}_ort"] = float(np.mean([rows[(kol,) + x][metr] for x in KEYS]))
        # kayıp: son kayıp < 0.01 olan koşum oranı (eğitim çiftlerine uyum)
        ozet[f"{kol}_kayip_son<0.01"] = int(sum(rows[(kol,) + x]["kayip_son"] < 0.01 for x in KEYS))

    # ---- vekil ön-kaydı K1/K2 (OffE k=2, k=4) ----
    V = {(int(r["k"]), int(r["seed"])): r for r in csv.DictReader(open(OUT / "onkayit-vekil-tur3.csv", encoding="utf-8"))}
    vk = []
    for k in (2, 4):
        for sd in SEEDS:
            v = V[(k, sd)]; dv = float(v["H05a_vekil"]) - float(v["H04_vekil"])
            t5 = rows[("H05a", "offe", k, sd)]["valfs_tahmin_OFF"]; t4 = rows[("H04", "offe", k, sd)]["valfs_tahmin_OFF"]
            ong = None if abs(dv) < 0.05 else int(np.sign(dv))
            vk.append(dict(k=k, seed=sd, H04_vekil=float(v["H04_vekil"]), H05a_vekil=float(v["H05a_vekil"]), dvekil=round(dv, 4),
                           ongoru_yon=ong, H04_tahminOFF=t4, H05a_tahminOFF=t5, gozlenen_yon=int(np.sign(t5 - t4)),
                           dogru=None if ong is None else int(np.sign(t5 - t4) == ong),
                           H05a_cokme=rows[("H05a", "offe", k, sd)]["valfs_cokme"], H05a_baskin_pay=rows[("H05a", "offe", k, sd)]["valfs_baskin_pay"],
                           H05a_valfs=rows[("H05a", "offe", k, sd)]["valfs_macro_f1"], H04_valfs=rows[("H04", "offe", k, sd)]["valfs_macro_f1"],
                           H05a_val_tahminOFF=rows[("H05a", "offe", k, sd)]["val_tahmin_OFF"]))
    ozet["vekil_K"] = vk
    for k in (2, 4):
        q = [x for x in vk if x["k"] == k]
        ozet[f"vekil_hucre_k{k}"] = dict(dvekil_ort=float(np.mean([x["dvekil"] for x in q])),
                                         tahminOFF_H04=float(np.mean([x["H04_tahminOFF"] for x in q])),
                                         tahminOFF_H05a=float(np.mean([x["H05a_tahminOFF"] for x in q])),
                                         seed_dogru=sum(x["dogru"] == 1 for x in q), seed_karar=sum(x["dogru"] is not None for x in q))
    # vekil ↔ gözlenen tahmin-OFF Spearman (H05a, k≤4, n=10) ve tüm k
    xs = [x["H05a_vekil"] for x in vk]; ys = [x["H05a_tahminOFF"] for x in vk]
    rr = stats.spearmanr(xs, ys); ozet["vekil_H05a_spearman_k<=4"] = dict(rho=float(rr.statistic), p=float(rr.pvalue), n=len(xs))
    (OUT / "tur3_h05a_ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k_: v for k_, v in ozet.items() if k_ not in ("vekil_K",)}, ensure_ascii=False, indent=1, default=float))


if __name__ == "__main__":
    main()
