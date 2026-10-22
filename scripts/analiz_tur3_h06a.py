#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
analiz_tur3_h06a.py — K4 tur-3 tahlili + İNCELE teşhisi, kart H06a (k-means seçim gömmesi mmpnet → emrecan; ebeveyn H04).
deney-tahlilci mod 2 (+1b). CPU; model çalıştırmaz, torch import etmez. `analiz_tur2.kosum_satiri` ve `analiz_tur1` yardımcılarını
AYNEN kullanır (aynı tanımlar: çöküş = valfs tahminlerinin > %90'ı tek sınıfta). Önceki analiz dosyalarına/çıktılarına dokunulmaz.

Kapsam kilitleri: yalnız OffE + TSAT, bölmeler val / val_fewshot. TTC ve test OKUNMAZ (test dosyası açılmaz).
Koşum seçimi analiz_tur1.topla ile aynı: config.varyant TAM eşleşme, .done rc=0 + metrics_var, aşama 2–3.

Kullanım (WS kökü): OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/analiz_tur3_h06a.py
Çıktı: sonuclar/tur3_h06a_kosum.csv, tur3_h06a_eslesik.csv, tur3_h06a_hucre.csv, tur3_h06a_ozet.json
"""
import csv, hashlib, json, re, sys, unicodedata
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
          "H04": "H04_setfit_emrecan_h02sec", "H06a": "H06a_setfit_emrecan_emsec"}
OUT = WS / "sonuclar"
KEYS = [(s, k, sd) for s in SETS for k in KS for sd in SEEDS]
KOTU5 = [("offe", 2, 2), ("offe", 2, 3), ("offe", 2, 4), ("offe", 4, 2), ("offe", 4, 4)]   # tahlil-tur2 §6 madde 1
rng = np.random.default_rng(20261002)


def hl(d):
    d = np.asarray(d, float); w = (d[:, None] + d[None, :]) / 2
    return float(np.median(w[np.triu_indices(len(d))]))


def ozet_d(d):
    d = np.asarray(d, float)
    o = dict(n=len(d), delta=float(d.mean()), medyan=float(np.median(d)), HL=hl(d), arti=int((d > 0).sum()), eksi=int((d < 0).sum()))
    if np.any(d != 0):
        o["p_tek_greater"] = float(stats.wilcoxon(d, alternative="greater", zero_method="wilcox").pvalue)
        o["p_iki"] = float(stats.wilcoxon(d, zero_method="wilcox").pvalue)
    o["GA95"] = T2.boot_ci(d)
    return o


def norm_metin(t):
    t = unicodedata.normalize("NFKC", t).casefold()
    t = re.sub(r"@user|\burl\b", " ", t)
    t = re.sub(r"[^\w]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def main():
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
        rows[(kol, s, k, sd)] = T2.kosum_satiri(kol, s, k, sd, d, data, feats, qcut, denetim[kol])
    ozet["denetim"] = {k_: dict(v) for k_, v in denetim.items()}

    # ================= 1. İNCELE teşhisi — mekanik (dosyalardan, bağımsız) =================
    V = WS / "varyantlar" / "H06a_emrecan_emsec" / "kshot"
    oz = {r["dosya"]: r for r in json.loads((V / "_ozet.json").read_text(encoding="utf-8"))}
    md = Counter()
    norm_val = {s: {} for s in SETS}
    for s in SETS:
        for b in ("val", "val_fewshot"):
            for i, r in data[s][b].items():
                norm_val[s].setdefault(norm_metin(r["text"]), []).append((b, i))
    dup = {kol: Counter() for kol in ("H06a", "H04")}
    for (s, k, sd) in KEYS:
        h6, h4, h2 = (rows[(c, s, k, sd)] for c in ("H06a", "H04", "H02"))
        m6 = h6["_met"]; dn = SETS[s][0]
        f = V / f"{dn}_k{k}_s{sd}.json"; ham = f.read_bytes(); kay = json.loads(ham.decode("utf-8"))
        sha = hashlib.sha256(ham).hexdigest()
        md["secim_sha_dosya=ozet=metrics"] += int(sha == oz[f.name]["sha256"] == m6.get("secim_sha256"))
        md["secim_dosyasi_dogru_yol"] += int(m6.get("secim_dosyasi") == f"varyantlar/H06a_emrecan_emsec/kshot/{dn}_k{k}_s{sd}.json")
        md["run_kshot=dosya_kume"] += int(set(h6["_ks"]) == set(kay["ids"]))
        md["run_kshot=dosya_sira"] += int(h6["_ks"] == kay["ids"])
        tr = data[s]["train"]
        md["kshot_alt_train"] += int(all(i in tr for i in h6["_ks"]))
        md["kshot_kesisim_val_0"] += int(not set(h6["_ks"]) & set(data[s]["val"]))
        md["kshot_kesisim_valfs_0"] += int(not set(h6["_ks"]) & set(data[s]["val_fewshot"]))
        md["kshot_yinelenen_yok"] += int(len(h6["_ks"]) == len(set(h6["_ks"])))
        nsin = len(SETS[s][1])
        md["kshot_sinif_basi_k"] += int(all(sum(tr[i]["label"] == c for i in h6["_ks"]) == k for c in range(nsin)))
        md["kshot_etiket_dosya=train"] += int(all(tr[i]["label"] == int(c) for c in kay["ids_sinif"] for i in kay["ids_sinif"][c]))
        md["kshot_ayni_H04_0"] += int(h6["_ks"] != h4["_ks"])
        md["kshot_ayni_H02_0"] += int(h6["_ks"] != h2["_ks"])
        md["ortak_H02_id"] += len(set(h6["_ks"]) & set(h2["_ks"])); md["n_kshot"] += len(h6["_ks"])
        md["secim_gomme_emrecan"] += int(m6.get("secim_gomme") == "emrecan@7e10e2fb" and m6.get("secim_gomme_emrecan") == 1)
        md["kshot_gecerli"] += int(m6.get("kshot_gecerli") == 1); md["n_train_tutarli"] += int(m6.get("n_train_tutarli") == 1)
        md["h04_run_eslesir"] += int(m6.get("h04_run") == h4["run"]); md["h02_run_eslesir"] += int(m6.get("h02_run") == h2["run"])
        md["config_ebeveyn=H04_run"] += int(json.loads((R[("H06a", s, k, sd)] / "config.json").read_text(encoding="utf-8")).get("ebeveyn") == h4["run"])
        md["model_sha_emrecan"] += int(m6.get("model_sha") == "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe")
        md["param_aralikta"] += int(1.10e8 <= h6["param_sayisi"] <= 1.12e8)
        md["n_adim_H04_ayni"] += int(h6["n_adim"] == h4["n_adim"]); md["n_cift_H04_ayni"] += int(h6["n_cift"] == h4["n_cift"])
        md["gpu_tasma_0"] += int(m6.get("gpu_tasma") == 0); md["max_len_256"] += int(m6.get("max_len") == 256)
        md["dondur_gomme_1"] += int(m6.get("dondur_gomme") == 1)
        for kk in ("num_iterations", "lr", "batch_size", "optim", "amp", "grad_ckpt", "govde_moduller", "govde_normalize"):
            md[f"ayni_H04_{kk}"] += int(m6.get(kk) == h4["_met"].get(kk))
        md["bitbit_valfs_H04"] += int(h6["valfs_macro_f1"] == h4["valfs_macro_f1"])
        md["bitbit_tahmin_H04_valfs"] += int(np.array_equal(h6["_valfs"][2], h4["_valfs"][2]))
        md["plasebo_alan_0"] += int(m6.get("plasebo_metrik_ayni_H04") == 0)
        # değerlendirme kümesi H04 ile aynı (id ve sıra; etiketler)
        md["valfs_id_sira_H04_ayni"] += int(h6["_valfs"][0] == h4["_valfs"][0])
        md["val_id_sira_H04_ayni"] += int(h6["_val"][0] == h4["_val"][0])
        md["valfs_id=veri_valfs"] += int(set(h6["_valfs"][0]) == set(data[s]["val_fewshot"]))
        # metin düzeyinde yakın-kopya (normalize): k-shot ↔ val/valfs
        for kol, rr in (("H06a", h6), ("H04", h4)):
            for i in rr["_ks"]:
                hit = norm_val[s].get(norm_metin(tr[i]["text"]), [])
                if hit:
                    dup[kol]["kshot_satir_eslesen"] += 1
                    dup[kol]["valfs_eslesme"] += sum(b == "val_fewshot" for b, _ in hit)
                    dup[kol]["etiket_ayni"] += sum(data[s][b][j]["label"] == tr[i]["label"] for b, j in hit)
                    dup[kol]["n_eslesme"] += len(hit)
                    if len(norm_metin(tr[i]["text"])) > 15:
                        dup[kol]["uzun_eslesme(>15kar)"] += 1
                dup[kol]["kshot_satir"] += 1
    ozet["H06a_mekanik"] = dict(md)
    ozet["yakin_kopya"] = {k_: dict(v) for k_, v in dup.items()}
    # farklı seed'ler farklı (R5)
    ozet["seed_bagli"] = int(all(len({rows[("H06a", s, k, sd)]["valfs_macro_f1"] for sd in SEEDS}) == 5 for s in SETS for k in KS))
    # kontrol satırı
    kon = sorted((WS / "runs").glob("*_kontrol_H06a_h02kshot_offe_k8_s0"))
    ref = R[("H04", "offe", 8, 0)]
    if kon:
        a_ = json.loads((kon[-1] / "metrics.json").read_text(encoding="utf-8")); b_ = json.loads((ref / "metrics.json").read_text(encoding="utf-8"))
        Pa, Pb = A.jl(kon[-1] / "preds_val.jsonl"), A.jl(ref / "preds_val.jsonl")
        ka = json.loads((kon[-1] / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
        ozet["kontrol"] = dict(run=kon[-1].name, ref=ref.name, valfs=a_["valfs_macro_f1"], ref_valfs=b_["valfs_macro_f1"],
                               val=a_["val_macro_f1"], ref_val=b_["val_macro_f1"],
                               tahmin_bitbit=[p["tahmin"] for p in Pa] == [p["tahmin"] for p in Pb],
                               olasilik_bitbit=[p["olasilik"] for p in Pa] == [p["olasilik"] for p in Pb], n=len(Pa),
                               kshot_ayni_H04=ka == rows[("H04", "offe", 8, 0)]["_ks"], metrik_ayni_H04=a_.get("metrik_ayni_H04"),
                               secim_gomme=a_.get("secim_gomme"))

    # ================= koşum CSV (H04 + H06a) =================
    skal = [k_ for k_ in dict.fromkeys(k_ for r in rows.values() for k_ in r) if not k_.startswith("_")]
    with open(OUT / "tur3_h06a_kosum.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=skal); w.writeheader()
        for key in sorted(rows):
            if key[0] in ("H04", "H06a"):
                w.writerow({k_: rows[key].get(k_) for k_ in skal})

    def d_vec(a, b, keys, metr="valfs_macro_f1"):
        return np.array([rows[(a,) + x][metr] - rows[(b,) + x][metr] for x in keys], float)

    # ================= 1b. Mekanizma: OffE k=2 seed tablosu =================
    k2 = []
    for sd in SEEDS:
        x = ("offe", 2, sd)
        k2.append(dict(seed=sd, **{f"{c}_valfs": rows[(c,) + x]["valfs_macro_f1"] for c in KOLLAR},
                       **{f"{c}_tahminOFF": rows[(c,) + x]["valfs_tahmin_OFF"] for c in KOLLAR},
                       **{f"{c}_cokme": rows[(c,) + x]["valfs_cokme"] for c in KOLLAR},
                       **{f"{c}_val": rows[(c,) + x]["val_macro_f1"] for c in ("H04", "H06a", "H02")},
                       d_H04=rows[("H06a",) + x]["valfs_macro_f1"] - rows[("H04",) + x]["valfs_macro_f1"],
                       d_H02=rows[("H06a",) + x]["valfs_macro_f1"] - rows[("H02",) + x]["valfs_macro_f1"],
                       H06a_f1_NOT=rows[("H06a",) + x]["valfs_f1_NOT"], H04_f1_NOT=rows[("H04",) + x]["valfs_f1_NOT"],
                       ortak_H04_id=len(set(rows[("H06a",) + x]["_ks"]) & set(rows[("H04",) + x]["_ks"]))))
    ozet["offe_k2_seed"] = k2
    dk = np.array([r["d_H04"] for r in k2]); cok = np.array([r["H04_cokme"] for r in k2], bool)
    h4v = np.array([r["H04_valfs"] for r in k2]); h6v = np.array([r["H06a_valfs"] for r in k2])
    mech = dict(hucre_delta=float(dk.mean()), toplam_d=float(dk.sum()),
                cokme_seedleri=[int(s) for s in np.where(cok)[0]],
                cokme_seed_payi_toplam_d=float(dk[cok].sum() / dk.sum()),
                cokme_seed_katkisi_hucre=float(dk[cok].sum() / 5), diger_seed_katkisi_hucre=float(dk[~cok].sum() / 5),
                delta_cokmesiz_seedler=float(dk[~cok].mean()),
                # karşı-olgusal: H04'ün çöken seed'leri H04'ün çöküşsüz seed ortalamasıyla değiştirilirse
                H04_cokmesiz_ort=float(h4v[~cok].mean()),
                delta_H04_cokme_impute=float(h6v.mean() - np.where(cok, h4v[~cok].mean(), h4v).mean()),
                # karşı-olgusal 2: H04'ün çöken seed'leri aynı seed'deki H02 değeriyle değiştirilirse (kök onarım düzeyi)
                delta_H04_cokme_H02ile=float(h6v.mean() - np.where(cok, [r["H02_valfs"] for r in k2], h4v).mean()),
                kotu3_haric_delta=float(dk[[0, 1]].mean()))
    for c in ("EB", "H01", "H02", "H04"):
        mech[f"H06a-{c}_hucre"] = float(np.mean([rows[("H06a", "offe", 2, sd)]["valfs_macro_f1"] - rows[(c, "offe", 2, sd)]["valfs_macro_f1"] for sd in SEEDS]))
        mech[f"{c}_hucre"] = float(np.mean([rows[(c, "offe", 2, sd)]["valfs_macro_f1"] for sd in SEEDS]))
        mech[f"{c}_hucre_std"] = float(np.std([rows[(c, "offe", 2, sd)]["valfs_macro_f1"] for sd in SEEDS], ddof=1))
    mech["H06a_hucre"] = float(h6v.mean()); mech["H06a_hucre_std"] = float(np.std(h6v, ddof=1))
    # H06a'nın tüm hücrelerdeki fark H02'ye ve H01'e göre (sağlıklı referanslarla tavan sınaması — tanımlayıcı)
    for c in ("H02", "H01", "EB"):
        mx = max(((s, k, float(np.mean([rows[("H06a", s, k, sd)]["valfs_macro_f1"] - rows[(c, s, k, sd)]["valfs_macro_f1"] for sd in SEEDS])))
                  for s in SETS for k in KS), key=lambda t: t[2])
        mech[f"en_buyuk_hucre_farki_vs_{c}"] = mx
    # Tarihsel emsal: önceki kartlarda aynı hücre farkları (karar dosyalarından)
    mech["emsal"] = {"H02_vs_EB_offe_k2": float(np.mean([rows[("H02", "offe", 2, sd)]["valfs_macro_f1"] - rows[("EB", "offe", 2, sd)]["valfs_macro_f1"] for sd in SEEDS])),
                     "H01_vs_EB_offe_k2": float(np.mean([rows[("H01", "offe", 2, sd)]["valfs_macro_f1"] - rows[("EB", "offe", 2, sd)]["valfs_macro_f1"] for sd in SEEDS]))}
    mech["tam_val_k2_delta"] = float(np.mean([r["H06a_val"] - r["H04_val"] for r in k2]))
    # H06a'nın kendi OffE çöküşleri
    mech["H06a_cokme_tum"] = [f"{s}_k{k}_s{sd}:{rows[('H06a', s, k, sd)]['valfs_baskin_sinif']}" for (s, k, sd) in KEYS if rows[("H06a", s, k, sd)]["valfs_cokme"]]
    mech["H04_cokme_tum"] = [f"{s}_k{k}_s{sd}:{rows[('H04', s, k, sd)]['valfs_baskin_sinif']}" for (s, k, sd) in KEYS if rows[("H04", s, k, sd)]["valfs_cokme"]]
    ozet["mekanizma_k2"] = mech

    # ================= 2. Δ dilimleri =================
    D = {}
    D["tum_50"] = ozet_d(d_vec("H06a", "H04", KEYS))
    D["kotu5_haric_45"] = ozet_d(d_vec("H06a", "H04", [x for x in KEYS if x not in KOTU5]))
    D["cokme2_haric_48"] = ozet_d(d_vec("H06a", "H04", [x for x in KEYS if x not in KOTU5[:2]]))
    D["offe_k2_hucresi_haric_45"] = ozet_d(d_vec("H06a", "H04", [x for x in KEYS if not (x[0] == "offe" and x[1] == 2)]))
    D["kotu5_yalniz"] = dict(d=[float(v) for v in d_vec("H06a", "H04", KOTU5)], ort=float(d_vec("H06a", "H04", KOTU5).mean()),
                             H04=[rows[("H04",) + x]["valfs_macro_f1"] for x in KOTU5], H06a=[rows[("H06a",) + x]["valfs_macro_f1"] for x in KOTU5],
                             H02=[rows[("H02",) + x]["valfs_macro_f1"] for x in KOTU5])
    D["kotu5_katki_delta_ana"] = float(d_vec("H06a", "H04", KOTU5).sum() / 50)
    for s in SETS:
        D[f"set_{s}"] = ozet_d(d_vec("H06a", "H04", [x for x in KEYS if x[0] == s]))
        D[f"set_{s}_kotu5_haric"] = ozet_d(d_vec("H06a", "H04", [x for x in KEYS if x[0] == s and x not in KOTU5]))
    for band, kk in (("k<=4", (2, 4)), ("k=8", (8,)), ("k>=16", (16, 32))):
        D[f"band_{band}"] = ozet_d(d_vec("H06a", "H04", [x for x in KEYS if x[1] in kk]))
    D["tam_val_50"] = ozet_d(d_vec("H06a", "H04", KEYS, "val_macro_f1"))
    D["tam_val_kotu5_haric"] = ozet_d(d_vec("H06a", "H04", [x for x in KEYS if x not in KOTU5], "val_macro_f1"))
    for ref in ("H02", "H01", "EB"):
        D[f"H06a-{ref}_50"] = ozet_d(d_vec("H06a", ref, KEYS))
    # hücre bazında (n=5, tanımlayıcı)
    D["hucre"] = {}
    for s in SETS:
        for k in KS:
            dd = d_vec("H06a", "H04", [(s, k, sd) for sd in SEEDS])
            D["hucre"][f"{s}_k{k}"] = dict(delta=float(dd.mean()), d=[round(float(v), 4) for v in dd], arti=int((dd > 0).sum()),
                                           p_iki=float(stats.wilcoxon(dd).pvalue) if np.any(dd != 0) else None,
                                           se=float(np.std(dd, ddof=1) / np.sqrt(5)))
    ozet["delta"] = D
    cors = []
    for s in SETS:
        for k in KS:
            x = [rows[("H06a", s, k, sd)]["valfs_macro_f1"] for sd in SEEDS]; y = [rows[("H04", s, k, sd)]["valfs_macro_f1"] for sd in SEEDS]
            cors.append(float(np.corrcoef(x, y)[0, 1]))
    ozet["hucre_ici_seed_kor_ort"] = float(np.nanmean(cors))

    # ================= ikincil metrikler Δ =================
    metr_listesi = sorted({k_ for r in rows.values() for k_ in r if not k_.startswith("_") and k_ not in
                           ("kol", "run", "set", "k", "seed", "valfs_baskin_sinif", "val_baskin_sinif")})
    E = []
    for a, b in [("H06a", "H04"), ("H06a", "H02"), ("H06a", "H01")]:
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
    with open(OUT / "tur3_h06a_eslesik.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(E[0])); w.writeheader(); w.writerows(E)
    Ed = {(e["kol"], e["setler"], e["metrik"]): e for e in E}
    sec = {}
    for (kol, st, mt) in [("H06a-H04", "ikisi", "val_ece"), ("H06a-H04", "ikisi", "valfs_ece"), ("H06a-H04", "ikisi", "val_guven"),
                          ("H06a-H04", "ikisi", "val_macro_f1"), ("H06a-H04", "tsat", "val_f1_notr"), ("H06a-H04", "tsat", "valfs_f1_notr"),
                          ("H06a-H04", "tsat", "val_f1_negative"), ("H06a-H04", "tsat", "val_f1_positive"),
                          ("H06a-H04", "tsat", "Z1_fp_url_var"), ("H06a-H04", "tsat", "Z1_fp_url_yok"), ("H06a-H04", "tsat", "Z1_fp_fark"),
                          ("H06a-H04", "tsat", "Z1_checkin_tahmin_pos"), ("H06a-H04", "tsat", "tsat_url_pos_recall"),
                          ("H06a-H04", "tsat", "ks_pos_url"), ("H06a-H04", "tsat", "ks_pos_checkin"),
                          ("H06a-H04", "offe", "val_tahmin_OFF"), ("H06a-H04", "offe", "valfs_tahmin_OFF"), ("H06a-H04", "offe", "Z4_offtahmin_Q4"),
                          ("H06a-H04", "offe", "Z4_offtahmin_Q4-Q1"), ("H06a-H04", "offe", "Z4_offtahmin_user_fark"), ("H06a-H04", "offe", "ks_ort_uzunluk_OFF"),
                          ("H06a-H04", "offe", "val_f1_NOT"), ("H06a-H04", "offe", "val_f1_OFF"),
                          ("H06a-H04", "ikisi", "egitim_sure_sn"), ("H06a-H04", "ikisi", "gpu_bellek_tepe_mb"),
                          ("H06a-H04", "offe", "val_ece"), ("H06a-H04", "tsat", "val_ece"),
                          ("H06a-H02", "ikisi", "val_ece"), ("H06a-H01", "ikisi", "val_ece"),
                          ("H06a-H02", "offe", "Z4_offtahmin_Q4"), ("H06a-H02", "tsat", "val_f1_notr")]:
        e = Ed.get((kol, st, mt))
        if e:
            sec[f"{kol}|{st}|{mt}"] = e
    ozet["ikincil"] = sec

    # ================= hücre tablosu =================
    H = []
    for kol in KOLLAR:
        for s in SETS:
            for k in KS:
                rr = [rows[(kol, s, k, sd)] for sd in SEEDS]
                h = dict(kol=kol, set=s, k=k)
                ml = ["valfs_macro_f1", "val_macro_f1", "valfs_cokme", "val_ece", "valfs_ece", "val_guven", "valfs_guven"]
                ml += (["val_f1_notr", "valfs_f1_notr", "val_f1_negative", "val_f1_positive", "Z1_fp_url_var", "Z1_fp_url_yok",
                        "valfs_tahmin_positive", "valfs_tahmin_notr", "valfs_tahmin_negative", "ks_pos_url", "ks_pos_checkin"]
                       if s == "tsat" else ["val_tahmin_OFF", "valfs_tahmin_OFF", "valfs_f1_OFF", "valfs_f1_NOT", "Z4_offtahmin_Q4",
                                            "Z4_offtahmin_Q4-Q1", "ks_ort_uzunluk_OFF"])
                for metr in ml:
                    xs = np.array([x[metr] for x in rr], float)
                    h[metr + "_ort"] = round(float(np.nanmean(xs)), 4)
                    if metr in ("valfs_macro_f1", "val_macro_f1"):
                        h[metr + "_std"] = round(float(np.std(xs, ddof=1)), 4)
                    if metr.endswith("cokme"):
                        h[metr + "_n"] = int(xs.sum())
                H.append(h)
    with open(OUT / "tur3_h06a_hucre.csv", "w", newline="", encoding="utf-8") as f:
        keys = list(dict.fromkeys(k_ for h in H for k_ in h))
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(H)
    Hd = {(h["kol"], h["set"], h["k"]): h for h in H}
    ozet["hucre_tablo"] = {f"{kol}|{s}|{k}": {kk: v for kk, v in Hd[(kol, s, k)].items() if kk not in ("kol", "set", "k")}
                           for kol in ("H04", "H06a", "H02") for s in SETS for k in KS}
    oran = {f"{s}_k{k}": round(Hd[("H06a", s, k)]["valfs_macro_f1_std"] / Hd[("H04", s, k)]["valfs_macro_f1_std"], 3) for s in SETS for k in (2, 4, 8)}
    ozet["ong3_std_orani_k<=8"] = oran; ozet["ong3_std_orani_ortanca"] = float(np.median(list(oran.values())))
    oran2 = {f"{s}_k{k}": round(Hd[("H06a", s, k)]["valfs_macro_f1_std"] / Hd[("H02", s, k)]["valfs_macro_f1_std"], 3) for s in SETS for k in (2, 4, 8)}
    ozet["std_orani_vs_H02_k<=8"] = oran2; ozet["std_orani_vs_H02_ortanca"] = float(np.median(list(oran2.values())))
    for kol in KOLLAR:
        ozet[f"{kol}_ana"] = float(np.mean([rows[(kol,) + x]["valfs_macro_f1"] for x in KEYS]))
        ozet[f"{kol}_ana_val"] = float(np.mean([rows[(kol,) + x]["val_macro_f1"] for x in KEYS]))
        for s in SETS:
            ozet[f"{kol}_ana_{s}"] = float(np.mean([rows[(kol,) + x]["valfs_macro_f1"] for x in KEYS if x[0] == s]))
        ozet[f"{kol}_cokme_valfs"] = sum(rows[(kol,) + x]["valfs_cokme"] for x in KEYS)
    for kol in ("H04", "H06a"):
        for metr in ("egitim_sure_sn", "gpu_bellek_tepe_mb", "val_guven", "valfs_guven", "val_ece", "valfs_ece"):
            ozet[f"{kol}_{metr}_ort"] = float(np.mean([rows[(kol,) + x][metr] for x in KEYS]))
    # öngörü (4): OffE k=8
    ozet["ong4"] = dict(H06a=Hd[("H06a", "offe", 8)]["valfs_macro_f1_ort"], H04=Hd[("H04", "offe", 8)]["valfs_macro_f1_ort"],
                        H06a_tahminOFF_lt040=sum(rows[("H06a", "offe", 8, sd)]["valfs_tahmin_OFF"] < 0.40 for sd in SEEDS),
                        H04_tahminOFF_lt040=sum(rows[("H04", "offe", 8, sd)]["valfs_tahmin_OFF"] < 0.40 for sd in SEEDS),
                        H06a_tahminOFF=[rows[("H06a", "offe", 8, sd)]["valfs_tahmin_OFF"] for sd in SEEDS],
                        H04_tahminOFF=[rows[("H04", "offe", 8, sd)]["valfs_tahmin_OFF"] for sd in SEEDS])
    # öngörü (1): bileşim (koşum kshot'larından)
    ozet["ong1"] = dict(offe_OFF_uzunluk_H06a=float(np.mean([rows[("H06a", "offe", k, sd)]["ks_ort_uzunluk_OFF"] for k in KS for sd in SEEDS])),
                        offe_OFF_uzunluk_H04=float(np.mean([rows[("H04", "offe", k, sd)]["ks_ort_uzunluk_OFF"] for k in KS for sd in SEEDS])),
                        tsat_pos_url_H06a=float(np.mean([rows[("H06a", "tsat", k, sd)]["ks_pos_url"] for k in KS for sd in SEEDS])),
                        tsat_pos_url_H04=float(np.mean([rows[("H04", "tsat", k, sd)]["ks_pos_url"] for k in KS for sd in SEEDS])),
                        tsat_pos_checkin_H06a=float(np.mean([rows[("H06a", "tsat", k, sd)]["ks_pos_checkin"] for k in KS for sd in SEEDS])),
                        tsat_pos_checkin_H04=float(np.mean([rows[("H04", "tsat", k, sd)]["ks_pos_checkin"] for k in KS for sd in SEEDS])))
    # TSAT k=8/16 negatif hücreler: seed düzeyi ayrıntı
    ts = []
    for k in (8, 16):
        for sd in SEEDS:
            a, b = rows[("H06a", "tsat", k, sd)], rows[("H04", "tsat", k, sd)]
            ts.append(dict(k=k, seed=sd, H06a=a["valfs_macro_f1"], H04=b["valfs_macro_f1"], H02=rows[("H02", "tsat", k, sd)]["valfs_macro_f1"],
                           H01=rows[("H01", "tsat", k, sd)]["valfs_macro_f1"], d=a["valfs_macro_f1"] - b["valfs_macro_f1"],
                           d_val=a["val_macro_f1"] - b["val_macro_f1"],
                           dF1_neg=a["valfs_f1_negative"] - b["valfs_f1_negative"], dF1_notr=a["valfs_f1_notr"] - b["valfs_f1_notr"],
                           dF1_pos=a["valfs_f1_positive"] - b["valfs_f1_positive"],
                           tahmin_pos=(a["valfs_tahmin_positive"], b["valfs_tahmin_positive"]), tahmin_notr=(a["valfs_tahmin_notr"], b["valfs_tahmin_notr"]),
                           ks_pos_url=(a["ks_pos_url"], b["ks_pos_url"]), Z1_url_var=(a["Z1_fp_url_var"], b["Z1_fp_url_var"]),
                           ortak_id=len(set(a["_ks"]) & set(b["_ks"]))))
    ozet["tsat_k8_k16"] = ts
    # TSAT tüm k: ks_pos_url farkı ↔ d (Spearman, 25)
    xx = [rows[("H06a", "tsat", k, sd)]["ks_pos_url"] - rows[("H04", "tsat", k, sd)]["ks_pos_url"] for k in KS for sd in SEEDS]
    yy = [rows[("H06a", "tsat", k, sd)]["valfs_macro_f1"] - rows[("H04", "tsat", k, sd)]["valfs_macro_f1"] for k in KS for sd in SEEDS]
    r_ = stats.spearmanr(xx, yy); ozet["tsat_dURL_vs_d_spearman"] = dict(rho=float(r_.statistic), p=float(r_.pvalue))
    # TSAT 25 üçlü: emrecan k-shot uzunluğu farkı ↔ d
    xx = [rows[("H06a", "tsat", k, sd)]["ks_ort_uzunluk"] - rows[("H04", "tsat", k, sd)]["ks_ort_uzunluk"] for k in KS for sd in SEEDS]
    r_ = stats.spearmanr(xx, yy); ozet["tsat_dUzunluk_vs_d_spearman"] = dict(rho=float(r_.statistic), p=float(r_.pvalue))

    # ================= 3b. Vekil ön-kaydı K1/K2 =================
    Vk = {(int(r["k"]), int(r["seed"])): r for r in csv.DictReader(open(OUT / "onkayit-vekil-tur3.csv", encoding="utf-8"))}
    vk = []
    for k in (2, 4):
        for sd in SEEDS:
            v = Vk[(k, sd)]; dv = float(v["H06a_vekil"]) - float(v["H04_vekil"])
            t6 = rows[("H06a", "offe", k, sd)]["valfs_tahmin_OFF"]; t4 = rows[("H04", "offe", k, sd)]["valfs_tahmin_OFF"]
            ong = None if abs(dv) < 0.05 else int(np.sign(dv))
            vk.append(dict(k=k, seed=sd, H04_vekil=float(v["H04_vekil"]), H06a_vekil=float(v["H06a_vekil"]), dvekil=round(dv, 4),
                           ongoru_yon=ong, H04_tahminOFF=t4, H06a_tahminOFF=t6, gozlenen_yon=int(np.sign(t6 - t4)),
                           dogru=None if ong is None else int(np.sign(t6 - t4) == ong),
                           H06a_cokme=rows[("H06a", "offe", k, sd)]["valfs_cokme"], H06a_baskin_pay=rows[("H06a", "offe", k, sd)]["valfs_baskin_pay"],
                           H06a_valfs=rows[("H06a", "offe", k, sd)]["valfs_macro_f1"], H04_valfs=rows[("H04", "offe", k, sd)]["valfs_macro_f1"]))
    ozet["vekil_K"] = vk
    for k in (2, 4):
        q = [x for x in vk if x["k"] == k]
        ozet[f"vekil_hucre_k{k}"] = dict(dvekil_ort=float(np.mean([x["dvekil"] for x in q])),
                                         tahminOFF_H04=float(np.mean([x["H04_tahminOFF"] for x in q])),
                                         tahminOFF_H06a=float(np.mean([x["H06a_tahminOFF"] for x in q])),
                                         seed_dogru=sum(x["dogru"] == 1 for x in q), seed_karar=sum(x["dogru"] is not None for x in q))
    xs = [x["H06a_vekil"] for x in vk]; ys = [x["H06a_tahminOFF"] for x in vk]
    rr = stats.spearmanr(xs, ys); ozet["vekil_H06a_spearman_k<=4"] = dict(rho=float(rr.statistic), p=float(rr.pvalue), n=len(xs))
    xs2 = [x["H06a_vekil"] for x in vk if x["k"] == 2]; ys2 = [x["H06a_tahminOFF"] for x in vk if x["k"] == 2]
    rr = stats.spearmanr(xs2, ys2); ozet["vekil_H06a_spearman_k2"] = dict(rho=float(rr.statistic), p=float(rr.pvalue), n=5)
    (OUT / "tur3_h06a_ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    print(json.dumps(ozet, ensure_ascii=False, indent=1, default=float))


if __name__ == "__main__":
    main()
