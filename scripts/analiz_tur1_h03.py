#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
analiz_tur1_h03.py — K4 tur-1 tahlili ek: H03 (meta-belirteç silme) mekanik denetim, ön-kayıtlı alt-grup öngörüleri,
"neden ana metrikte etki yok" ayrıştırması. CPU; model çalıştırmaz, torch import etmez.

Kapsam kilitleri: yalnız OffE + TSAT, bölmeler val / val_fewshot (preds_val.jsonl). TTC ve test okunmaz.
Koşum seçimi analiz_tur1.py ile aynı (`topla`: config.varyant TAM eşleşme, .done rc=0 + metrics_var, aşama 2–3).
Alt gruplar ÖZGÜN (önişlenmemiş) metinden tanımlanır (kart). Önişleme fonksiyonu varyantın kendi `onisle.metasil`'idir.

Kullanım (WS kökü): PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/analiz_tur1_h03.py
Çıktı: sonuclar/tur1_h03_ek.json, sonuclar/tur1_h03_altgrup.csv (koşum başına alt-grup ölçüleri, EB + H03)
"""
import csv, json, re, sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats
from sklearn.metrics import f1_score

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts")); sys.path.insert(0, str(WS / "varyantlar" / "H03_metasil"))
from analiz_tur1 import SETS, KS, SEEDS, EBEVEYN, jl, topla  # noqa: E402
from onisle import metasil  # noqa: E402

KOL = {"EB": EBEVEYN, "H03": "H03_setfit_mmpnet_metasil"}


def mf1(y, p, n):
    return f1_score(y, p, labels=list(range(n)), average="macro", zero_division=0)


def w(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float); d = a - b
    return dict(ebeveyn=round(float(b.mean()), 4), h03=round(float(a.mean()), 4), delta_puan=round(float(d.mean()) * 100, 2),
                arti=int((d > 0).sum()), eksi=int((d < 0).sum()),
                p=(float(stats.wilcoxon(a, b, zero_method="wilcox").pvalue) if np.any(d != 0) else None))


def main():
    data, meta = {}, {}
    for s, (dn, _) in SETS.items():
        data[s] = {b: {r["id"]: r for r in jl(WS / "data" / dn / f"{b}.jsonl")} for b in ["train", "val", "val_fewshot"]}
        for b in ["val", "val_fewshot"]:
            for i, r in data[s][b].items():
                t = r["text"]; t2, c, bos = metasil(t)
                meta[i] = dict(url=bool(re.search(r"\bURL\b", t)), user="@USER" in t, checkin=bool(re.search(r"\(@ |I'm at", t)),
                               degisti=(t2 != t), n_user=t.count("@USER"), len2=len(t2), bos=bos)
    R = {kol: topla(onek) for kol, onek in KOL.items()}
    for kol in R:
        assert len(R[kol]) == 50, (kol, len(R[kol]))
    out = {"kollar": KOL}

    # ---- 1. mekanik denetim: önişleme sayaçları (metrics.json) ----
    mek = defaultdict(list)
    for (s, k, sd), d in R["H03"].items():
        m = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
        for key in ["onisleme_silinen_belirtec_val", "onisleme_silinen_url_val", "onisleme_silinen_user_val", "onisleme_silinen_checkin_val",
                    "onisleme_degisen_metin_val", "onisleme_bos_kalan", "onisleme_n_val", "onisleme_silinen_belirtec_valfs",
                    "onisleme_degisen_metin_valfs", "onisleme_bos_kalan_valfs", "onisleme_silinen_belirtec_train",
                    "onisleme_degisen_metin_train", "onisleme_n_train", "kshot_ayni_ebeveyn"]:
            mek[(s, key)].append(m.get(key))
        mek[(s, "onisleme")].append(m.get("onisleme"))
    out["mekanik"] = {s: {key: (dict(min=min(v), max=max(v)) if key != "onisleme" else sorted(set(v)))
                          for (s2, key), v in mek.items() if s2 == s} for s in SETS}
    # bağımsız yeniden hesap: val'de değişen metin sayısı (veri + onisle) — metrics.json ile eşleşmeli
    out["mekanik_yeniden_hesap"] = {s: dict(val_degisen=sum(meta[i]["degisti"] for i in data[s]["val"]),
                                            valfs_degisen=sum(meta[i]["degisti"] for i in data[s]["val_fewshot"]),
                                            val_bos=sum(meta[i]["bos"] for i in data[s]["val"]),
                                            val_n=len(data[s]["val"]),
                                            val_url=sum(meta[i]["url"] for i in data[s]["val"]),
                                            val_user=sum(meta[i]["user"] for i in data[s]["val"]),
                                            val_checkin=sum(meta[i]["checkin"] for i in data[s]["val"]),
                                            valfs_url=sum(meta[i]["url"] for i in data[s]["val_fewshot"]),
                                            valfs_user=sum(meta[i]["user"] for i in data[s]["val_fewshot"])) for s in SETS}
    # önsel: alt grupta sınıf payı (val ve valfs) — "kısayol gerçek sinyal mi"
    pri = {}
    for s, (_, labs) in SETS.items():
        for b in ["val", "val_fewshot"]:
            for g in ["url", "user", "checkin"]:
                ids = list(data[s][b]); y = np.array([data[s][b][i]["label"] for i in ids]); m_ = np.array([meta[i][g] for i in ids])
                if m_.sum():
                    pri[f"{s}_{b}_{g}"] = {"n_var": int(m_.sum()), "n_yok": int((~m_).sum()),
                                           **{f"{l}_var": round(float(np.mean(y[m_] == j)), 3) for j, l in enumerate(labs)},
                                           **{f"{l}_yok": round(float(np.mean(y[~m_] == j)), 3) for j, l in enumerate(labs)}}
    out["onsel_altgrup"] = pri

    # ---- 2. koşum başına alt-grup ölçüleri ----
    rows = {}
    for kol in R:
        for (s, k, sd), d in R[kol].items():
            P = jl(d / "preds_val.jsonl"); labs = SETS[s][1]; n = len(labs)
            r = dict(kol=kol, set=s, k=k, seed=sd, run=d.name)
            for b, tag in [("val", "val"), ("val_fewshot", "valfs")]:
                Q = [p for p in P if p["bolme"] == b]
                ids = [p["id"] for p in Q]; y = np.array([p["y"] for p in Q]); yh = np.array([p["tahmin"] for p in Q])
                M = {g: np.array([meta[i][g] for i in ids]) for g in ["url", "user", "checkin", "degisti"]}
                r[f"_{tag}"] = (ids, y, yh)
                r[f"{tag}_dogru_degisen"] = int((y[M["degisti"]] == yh[M["degisti"]]).sum())
                r[f"{tag}_dogru_degismeyen"] = int((y[~M["degisti"]] == yh[~M["degisti"]]).sum())
                if s == "tsat":
                    pos = y == 2; url = M["url"]; ci = M["checkin"]
                    r[f"{tag}_R_pos_url"] = float(np.mean(yh[pos & url] == 2))
                    r[f"{tag}_R_pos_urlsiz"] = float(np.mean(yh[pos & ~url] == 2))
                    r[f"{tag}_R_pos_checkin"] = float(np.mean(yh[pos & ci] == 2)) if (pos & ci).any() else np.nan
                    r[f"{tag}_fp_url_var"] = float(np.mean(yh[url & ~pos] == 2))
                    r[f"{tag}_fp_url_yok"] = float(np.mean(yh[~url & ~pos] == 2))
                    r[f"{tag}_fp_fark"] = r[f"{tag}_fp_url_var"] - r[f"{tag}_fp_url_yok"]
                    r[f"{tag}_checkin_tahmin_pos"] = float(np.mean(yh[ci] == 2))
                    if tag == "val":
                        uo = url & ~ci  # yalnız URL (check-in eki yok)
                        r["val_fp_yalniz_url"] = float(np.mean(yh[uo & ~pos] == 2))
                        r["val_fp_checkin"] = float(np.mean(yh[ci & ~pos] == 2))
                        r["val_mf1_meta_var"] = mf1(y[M["degisti"]], yh[M["degisti"]], n)
                        r["val_mf1_meta_yok"] = mf1(y[~M["degisti"]], yh[~M["degisti"]], n)
                        for j, l in enumerate(labs):
                            r[f"val_tahmin_{l}_meta_yok"] = float(np.mean(yh[~M["degisti"]] == j))
                else:
                    us = M["user"]
                    r[f"{tag}_off_user"] = float(np.mean(yh[us] == 1)); r[f"{tag}_off_usersiz"] = float(np.mean(yh[~us] == 1))
                    r[f"{tag}_off_user_fark"] = r[f"{tag}_off_user"] - r[f"{tag}_off_usersiz"]
                    r[f"{tag}_mf1_user"] = mf1(y[us], yh[us], n); r[f"{tag}_mf1_usersiz"] = mf1(y[~us], yh[~us], n)
            rows[(kol, s, k, sd)] = r

    # ---- 3. eşleştirilmiş Δ (H03 − EB) ----
    E = {}
    metr = sorted({m_ for r in rows.values() for m_ in r if not m_.startswith("_") and m_ not in ("kol", "set", "k", "seed", "run")})
    for s in SETS:
        for m_ in metr:
            a = [rows[("H03", s, k, sd)].get(m_) for k in KS for sd in SEEDS]
            b = [rows[("EB", s, k, sd)].get(m_) for k in KS for sd in SEEDS]
            pr = [(x, y_) for x, y_ in zip(a, b) if x is not None and y_ is not None and not np.isnan(x) and not np.isnan(y_)]
            if pr:
                E[f"{s}:{m_}"] = dict(n=len(pr), **w([p[0] for p in pr], [p[1] for p in pr]))
    out["eslesik"] = E
    # hücre (k) düzeyi — ön-kayıtlı öngörülerin hücre bandı
    hk = {}
    for s, mlist in [("tsat", ["val_fp_url_var", "val_fp_fark", "val_checkin_tahmin_pos", "val_R_pos_url"]),
                     ("offe", ["val_off_user_fark", "val_off_user", "val_off_usersiz"])]:
        for m_ in mlist:
            for k in KS:
                hk[f"{s}:{m_}:k{k}"] = dict(EB=round(float(np.mean([rows[("EB", s, k, sd)][m_] for sd in SEEDS])), 3),
                                            H03=round(float(np.mean([rows[("H03", s, k, sd)][m_] for sd in SEEDS])), 3))
    out["hucre"] = hk

    # ---- 4. örnek düzeyi: doğru sayısındaki değişim nereden (valfs = ana metrik bölmesi; val = tam) ----
    dek = {}
    for s, (_, labs) in SETS.items():
        for tag in ["valfs", "val"]:
            acc = defaultdict(list)
            for k in KS:
                for sd in SEEDS:
                    ids, y, y0 = rows[("EB", s, k, sd)][f"_{tag}"]; ids1, y1_, y1 = rows[("H03", s, k, sd)][f"_{tag}"]
                    assert ids == ids1
                    dg = np.array([meta[i]["degisti"] for i in ids]); c0 = y0 == y; c1 = y1 == y
                    for grp, gm in [("meta_var", dg), ("meta_yok", ~dg)]:
                        acc[f"{grp}_n"].append(int(gm.sum()))
                        acc[f"{grp}_tahmin_degisen_pay"].append(float(np.mean(y0[gm] != y1[gm])))
                        acc[f"{grp}_net_dogru"].append(int(c1[gm].sum() - c0[gm].sum()))
                        for j, l in enumerate(labs):
                            g2 = gm & (y == j)
                            acc[f"{grp}_{l}_net_dogru"].append(int(c1[g2].sum() - c0[g2].sum()))
            dek[f"{s}_{tag}"] = {kk: (round(float(np.mean(v)), 3) if "pay" in kk else round(float(np.mean(v)), 2)) for kk, v in acc.items()}
            # meta_yok tahmin değişimi: train-tarafı etkisinin bütün val'e yayılması (girdisi bit-bit aynı metinler)
    out["ornek_duzeyi_ayristirma"] = dek

    # ---- 5. eğitim metninde silme olmayan koşumlar: meta-yok val metinlerinde tahmin ebeveynle bit-bit aynı mı? ----
    sifir = []
    for (s, k, sd), d in R["H03"].items():
        m = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
        if m.get("onisleme_degisen_metin_train") == 0:
            ids, y, y0 = rows[("EB", s, k, sd)]["_val"]; _, _, y1 = rows[("H03", s, k, sd)]["_val"]
            dg = np.array([meta[i]["degisti"] for i in ids])
            sifir.append(dict(set=s, k=k, seed=sd, meta_yok_tahmin_degisen=int((y0[~dg] != y1[~dg]).sum()), meta_yok_n=int((~dg).sum()),
                              meta_var_tahmin_degisen=int((y0[dg] != y1[dg]).sum()), meta_var_n=int(dg.sum())))
    out["egitimde_silme_olmayan_kosumlar"] = sifir

    # Z1 Spearman (n=25) — analiz_tur1 ile aynı tanım, H03
    for kol in R:
        xs, ys = [], []
        for k in KS:
            for sd in SEEDS:
                d = R[kol][("tsat", k, sd)]; ks = json.loads((d / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
                tr = data["tsat"]["train"]; pos = [i for i in ks if tr[i]["label"] == 2]
                xs.append(np.mean([bool(re.search(r"\bURL\b", tr[i]["text"])) for i in pos])); ys.append(rows[(kol, "tsat", k, sd)]["val_fp_fark"])
        rr = stats.spearmanr(xs, ys); out[f"{kol}_Z1_spearman"] = dict(rho=round(float(rr.statistic), 3), p=round(float(rr.pvalue), 4))

    # ---- CSV ----
    skal = [m_ for m_ in dict.fromkeys(m_ for r in rows.values() for m_ in r) if not m_.startswith("_")]
    with open(WS / "sonuclar" / "tur1_h03_altgrup.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=skal); wr.writeheader()
        for key in sorted(rows):
            wr.writerow({m_: rows[key].get(m_) for m_ in skal})
    (WS / "sonuclar" / "tur1_h03_ek.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
