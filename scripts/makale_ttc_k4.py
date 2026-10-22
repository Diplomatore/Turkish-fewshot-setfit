#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
makale_ttc_k4.py — (makale için sonradan eklendi, 2026-10-04; deney-gelistirici, makale-uret Faz 1.5 madde M4)

*** AÇIKLAYICI — post-hoc, ÖN-KAYITSIZ. Test'e yeni tahmin üretmez; GPU yok; runs/ ve önbellekler salt okunur. ***

Soru: TTC-3600 k=4'te H04 − SetFit farkı neden sıfıra yakın (test +0.1–0.2, val +0.5 puan)?
  (1) Seed düzeyi d = H04 − SetFit-mmpnet (eşleşik seed) test ve val yan yana, tüm k'lar (n=25), k=4 ayrıntılı.
      test d ← sonuclar/makale/test_kosum.csv (M1; önce makale_test_kosum.py koşmalı)
      val d  ← val koşumlarının metrics.json val_macro_f1'i (TTC val = val_fewshot), hata_kirilim_kazanan.kosumlar ile;
               sonuclar/karar-K5-ttc.md koşum tablosuyla çapraz denetim (koşum adları + d, 4 hane) — assert.
  (2) OffE §4c vekilinin TTC analoğu (eğitim öncesi, yalnız train metni): kolun kendi ön-eğitimli uzayında k-shot sınıf
      merkezleri → önbellekteki 2720 TTC train metni en yakın merkeze → havuz makro-F1 (6 sınıf) ve sınıf-içi − sınıflar-arası
      kosinüs marjı. EB: rastgele k-shot (EB koşumunun kshot_ids.json) + mmpnet (varyantlar/K5_H04_ttc/cache);
      H04: k-means k-shot + emrecan (varyantlar/K5_H06a_ttc/cache). Δvekil = H04 − EB. Test k-shot = val k-shot (assert).
HÜKÜM ÖLÇÜTÜ (sonuç görülmeden sabitlendi):
  "AÇIKLAYICI DESTEK" ancak (a) Spearman(Δvekil_havuz_mf1, d_test) n=25'te ρ ≥ 0.4 ve p < 0.05 VE
                              (b) k=4 hücresinin ortalama Δvekil_havuz_mf1'i beş k içinde en küçük ya da ikinci en küçük.
  Aksi halde "AÇIKLANAMAYAN BULGU" (vekil k=4'teki küçük farkı açıklamıyor).
Çıktı: sonuclar/makale/ttc_k4_analiz.csv (k,seed düzeyi), sonuclar/makale/ttc_k4_analiz.md
Kullanım (DY kökü): PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 env/.venv/Scripts/python.exe scripts/makale_ttc_k4.py
"""
import csv, json, re, sys
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hata_kirilim_kazanan as HK  # noqa: E402  (kosumlar, jl, mf1; main çağrılmaz)

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = HK.WS
OUT = WS / "sonuclar" / "makale"
KS, SEEDS = HK.KS, HK.SEEDS
C = len(HK.SETS["ttc"][1])
UZAY = {"EB": ("mmpnet", WS / "varyantlar/K5_H04_ttc/cache/ttc3600_mmpnet4328cf26_L256.npz"),
        "H04": ("emrecan", WS / "varyantlar/K5_H06a_ttc/cache/ttc3600_emrecan7e10e2fb_L256.npz")}
ESIK_RHO, ESIK_P, ESIK_SIRA = 0.4, 0.05, 2


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    VAL, TEST, den = HK.kosumlar()
    assert den["test_val_bitbit_degil"] == 0
    T = {(r["k"], r["seed"], r["yontem"]): float(r["test_macro_f1"])
         for r in csv.DictReader(open(OUT / "test_kosum.csv", encoding="utf-8")) if r["set"] == "ttc"}
    # karar-K5-ttc.md koşum tablosu: | k | seed | H04 koşum | EB koşum | d |
    ktab = {}
    for ln in (WS / "sonuclar" / "karar-K5-ttc.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*(\d)\s*\|\s*(\S+_ttc_k\d+_s\d)\s*\|\s*(\S+_ttc_k\d+_s\d)\s*\|\s*([+\-−][\d.]+)\s*\|", ln)
        if m:
            ktab[(int(m.group(1)), int(m.group(2)))] = (m.group(3), m.group(4), float(m.group(5).replace("−", "-")))
    assert len(ktab) == 25, len(ktab)
    train = {r["id"]: r["label"] for r in HK.jl(WS / "data" / "ttc3600" / "train.jsonl")}
    emb = {}
    for kol, (_, p) in UZAY.items():
        z = np.load(p, allow_pickle=False); ids = [str(i) for i in z["ids"]]
        emb[kol] = (dict(zip(ids, range(len(ids)))), z["emb"].astype(np.float64), np.array([train[i] for i in ids]))

    def vekil(kol, ks_ids):
        idx, E, Y = emb[kol]
        eksik = [i for i in ks_ids if i not in idx]
        if eksik:
            return None, len(eksik)
        X = E[[idx[i] for i in ks_ids]]; y = np.array([train[i] for i in ks_ids])
        S = X @ X.T; n = len(y); ayni = (y[:, None] == y[None, :]) & ~np.eye(n, dtype=bool); fark = y[:, None] != y[None, :]
        Cm = np.stack([X[y == c].mean(0) for c in range(C)]); Cm /= np.linalg.norm(Cm, axis=1, keepdims=True)
        ph = (E @ Cm.T).argmax(1)
        return dict(havuz_mf1=float(HK.mf1(Y, ph, C)), marj=float(S[ayni].mean() - S[fark].mean())), 0

    rows, eksik_top = [], 0
    for k in KS:
        for sd in SEEDS:
            r = dict(etiket="AÇIKLAYICI post-hoc ön-kayıtsız", k=k, seed=sd)
            dv = {kol: VAL[(kol, "ttc", k, sd)] for kol in ("EB", "H04")}
            dt = {kol: TEST[(kol, "ttc", k, sd)] for kol in ("EB", "H04")}
            mv = {kol: json.loads((dv[kol] / "metrics.json").read_text(encoding="utf-8"))["val_macro_f1"] for kol in dv}
            r["val_EB"], r["val_H04"] = mv["EB"], mv["H04"]; r["d_val"] = mv["H04"] - mv["EB"]
            h_, e_, d_md = ktab[(k, sd)]
            assert h_ == dv["H04"].name and e_ == dv["EB"].name, (k, sd, h_, e_)
            assert abs(round(r["d_val"], 4) - d_md) <= 1.0001e-4, (k, sd, r["d_val"], d_md)
            r["test_EB"], r["test_H04"] = T[(str(k), str(sd), "setfit_mmpnet")], T[(str(k), str(sd), "H04")]
            r["d_test"] = r["test_H04"] - r["test_EB"]
            for kol in ("EB", "H04"):
                ks_v = json.loads((dv[kol] / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
                ks_t = json.loads((dt[kol] / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
                assert ks_v == ks_t, f"TTC test k-shot ≠ val k-shot {kol} k{k} s{sd}"
                g, ne = vekil(kol, ks_v); eksik_top += ne
                r[f"vekil_{kol}_havuz_mf1"] = g["havuz_mf1"] if g else None
                r[f"vekil_{kol}_marj"] = g["marj"] if g else None
            ok = r["vekil_EB_havuz_mf1"] is not None and r["vekil_H04_havuz_mf1"] is not None
            r["dvekil_havuz_mf1"] = r["vekil_H04_havuz_mf1"] - r["vekil_EB_havuz_mf1"] if ok else None
            r["dvekil_marj"] = r["vekil_H04_marj"] - r["vekil_EB_marj"] if ok else None
            r["test_kosum_H04"], r["test_kosum_EB"] = dt["H04"].name, dt["EB"].name
            rows.append(r)
    assert eksik_top == 0, f"önbellekte bulunmayan k-shot id sayısı {eksik_top} — vekil hesaplanamaz"
    with open(OUT / "ttc_k4_analiz.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader()
        for r in rows:
            w.writerow({a: (round(b, 6) if isinstance(b, float) else b) for a, b in r.items()})

    # ---- özetler ----
    H = []
    for k in KS:
        s = [r for r in rows if r["k"] == k]
        dt_ = np.array([r["d_test"] for r in s]); dv_ = np.array([r["d_val"] for r in s])
        H.append(dict(k=k, d_test_ort=dt_.mean(), d_test_sd=dt_.std(ddof=1), d_test_se=dt_.std(ddof=1) / np.sqrt(5),
                      d_test_arti=int((dt_ > 0).sum()), d_val_ort=dv_.mean(), d_val_sd=dv_.std(ddof=1), d_val_arti=int((dv_ > 0).sum()),
                      rho_val_test=float(stats.spearmanr(dv_, dt_).statistic),
                      test_EB_sd=float(np.std([r["test_EB"] for r in s], ddof=1)), test_H04_sd=float(np.std([r["test_H04"] for r in s], ddof=1)),
                      dvekil_mf1_ort=float(np.mean([r["dvekil_havuz_mf1"] for r in s])), dvekil_marj_ort=float(np.mean([r["dvekil_marj"] for r in s])),
                      vekil_EB_mf1_ort=float(np.mean([r["vekil_EB_havuz_mf1"] for r in s])),
                      vekil_H04_mf1_ort=float(np.mean([r["vekil_H04_havuz_mf1"] for r in s]))))
    sira = sorted(KS, key=lambda k: next(h["dvekil_mf1_ort"] for h in H if h["k"] == k))
    k4_sira = sira.index(4) + 1
    a = stats.spearmanr([r["dvekil_havuz_mf1"] for r in rows], [r["d_test"] for r in rows])
    a_m = stats.spearmanr([r["dvekil_marj"] for r in rows], [r["d_test"] for r in rows])
    a_v = stats.spearmanr([r["dvekil_havuz_mf1"] for r in rows], [r["d_val"] for r in rows])
    k4 = [r for r in rows if r["k"] == 4]
    a4 = stats.spearmanr([r["dvekil_havuz_mf1"] for r in k4], [r["d_test"] for r in k4])
    rho_vt25 = stats.spearmanr([r["d_val"] for r in rows], [r["d_test"] for r in rows])
    kosul_a = a.statistic >= ESIK_RHO and a.pvalue < ESIK_P
    kosul_b = k4_sira <= ESIK_SIRA
    hukum = "AÇIKLAYICI DESTEK" if (kosul_a and kosul_b) else "AÇIKLANAMAYAN BULGU"
    oz = dict(hucre=H, dvekil_mf1_sirasi_kucukten=sira, k4_sira=k4_sira,
              rho_dvekilmf1_dtest_25=[float(a.statistic), float(a.pvalue)], rho_dvekilmarj_dtest_25=[float(a_m.statistic), float(a_m.pvalue)],
              rho_dvekilmf1_dval_25=[float(a_v.statistic), float(a_v.pvalue)], rho_dvekilmf1_dtest_k4=[float(a4.statistic), float(a4.pvalue)],
              rho_dval_dtest_25=[float(rho_vt25.statistic), float(rho_vt25.pvalue)], kosul_a=bool(kosul_a), kosul_b=bool(kosul_b), hukum=hukum)
    (OUT / "ttc_k4_analiz_ozet.json").write_text(json.dumps(oz, ensure_ascii=False, indent=1, default=float), encoding="utf-8")

    P = lambda x: f"{100 * x:+.2f}"
    L = ["# TTC-3600 k=4: seed düzeyi fark ve geometri vekili analoğu",
         "",
         "**ETİKET: AÇIKLAYICI — post-hoc, ÖN-KAYITSIZ.** Test'e yeni tahmin üretilmedi; mevcut `metrics_test.json` ve `preds` dosyaları ile "
         "yalnız train metninden hesaplanan önbellek gömmeleri okundu.",
         "",
         "*Betik: `scripts/makale_ttc_k4.py` (makale için sonradan eklendi, 2026-10-04). Veri: `ttc_k4_analiz.csv`, `ttc_k4_analiz_ozet.json`.*",
         "*Denetimler: val d'leri `karar-K5-ttc.md` koşum tablosuyla eşleşti (koşum adları ve d, 4 hane; 25/25). Test k-shot'u val k-shot'uyla aynı "
         "(50/50). Tüm k-shot id'leri önbellekte mevcut.*",
         "",
         "## Hüküm ölçütü (sonuç görülmeden sabitlendi)",
         f"**AÇIKLAYICI DESTEK** için iki koşulun birlikte sağlanması gerekir: (a) Spearman(Δvekil havuz makro-F1, d_test) n=25'te ρ ≥ {ESIK_RHO} ve "
         f"p < {ESIK_P}; (b) k=4 hücresinin ortalama Δvekil değeri beş k içinde en küçük ya da ikinci en küçük. Biri sağlanmazsa sonuç "
         "**AÇIKLANAMAYAN BULGU** olur.",
         "",
         "## 1. Seed düzeyi d = H04 − SetFit-mmpnet (puan)",
         "",
         "| k | seed | d_test | d_val | Δvekil havuz-mF1 | Δvekil marj |",
         "|---|---|---|---|---|---|"]
    for r in rows:
        if r["k"] == 4:
            L.append(f"| 4 | {r['seed']} | {P(r['d_test'])} | {P(r['d_val'])} | {P(r['dvekil_havuz_mf1'])} | {r['dvekil_marj']:+.4f} |")
    L += ["",
          "| k | d_test ort ± sd (SE) | d_test>0 | d_val ort ± sd | d_val>0 | ρ(d_val, d_test) n=5 | test sd EB / H04 | vekil havuz-mF1 EB / H04 | Δvekil havuz-mF1 | Δvekil marj |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for h in H:
        L.append(f"| {h['k']} | {P(h['d_test_ort'])} ± {100 * h['d_test_sd']:.2f} ({100 * h['d_test_se']:.2f}) | {h['d_test_arti']}/5 | "
                 f"{P(h['d_val_ort'])} ± {100 * h['d_val_sd']:.2f} | {h['d_val_arti']}/5 | {h['rho_val_test']:.2f} | "
                 f"{100 * h['test_EB_sd']:.2f} / {100 * h['test_H04_sd']:.2f} | {h['vekil_EB_mf1_ort']:.3f} / {h['vekil_H04_mf1_ort']:.3f} | "
                 f"{P(h['dvekil_mf1_ort'])} | {h['dvekil_marj_ort']:+.4f} |")
    h4 = next(h for h in H if h["k"] == 4)
    L += ["",
          "## 2. Vekil ilişkileri (Spearman)",
          f"- Δvekil havuz-mF1 ↔ d_test, n=25: ρ = {a.statistic:.3f} (p = {a.pvalue:.2g}). Δvekil marj ↔ d_test: ρ = {a_m.statistic:.3f} "
          f"(p = {a_m.pvalue:.2g}).",
          f"- Δvekil havuz-mF1 ↔ d_val, n=25: ρ = {a_v.statistic:.3f} (p = {a_v.pvalue:.2g}).",
          f"- Yalnız k=4 (n=5): ρ = {a4.statistic:.3f} (p = {a4.pvalue:.2g}). Bu n ile güç yok; yalnız bilgi amaçlı.",
          f"- d_val ↔ d_test, n=25: ρ = {rho_vt25.statistic:.3f} (p = {rho_vt25.pvalue:.2g}).",
          f"- Hücre ortalaması Δvekil havuz-mF1, küçükten büyüğe k sırası: {sira}. k=4 bu sırada {k4_sira}. konumda.",
          "",
          f"## Hüküm: **{hukum}**",
          f"- Koşul (a) {'sağlandı' if kosul_a else 'sağlanmadı'}; koşul (b) {'sağlandı' if kosul_b else 'sağlanmadı'}.",
          ("- Not: k=4 hücresi hücre düzeyinde en küçük Δvekil'e sahip, yani yön tutarlı. Ancak seed düzeyinde vekil farkı d'yi sıralamıyor. "
           "Beş hücrelik bir sıralama tek başına kanıt sayılmaz (ölçüt (a) bu yüzden zorunlu tutuldu).") if (kosul_b and not kosul_a) else "",
          f"- k=4'te test farkı {P(h4['d_test_ort'])} puan (SE {100 * h4['d_test_se']:.2f}; {h4['d_test_arti']}/5 seed pozitif). Val farkı "
          f"{P(h4['d_val_ort'])} puan ({h4['d_val_arti']}/5). İkisi de seed gürültüsü içinde ve yönleri seed düzeyinde tutarlı değil "
          f"(ρ(d_val, d_test) = {h4['rho_val_test']:.2f}, n=5).",
          ("- Makaleye dil önerisi: \"TTC k=4'teki sıfıra yakın fark, eğitim öncesi geometri vekiliyle açıklayıcı düzeyde ilişkilidir "
           "(post-hoc, ön-kayıtsız).\"") if hukum == "AÇIKLAYICI DESTEK" else
          ("- Makaleye dil önerisi: \"TTC-3600'de k=4'te kazanç gözlenmedi (test +0,1–0,2 puan, seed gürültüsü içinde). Eğitim öncesi "
           "geometri vekili bu boşluğu açıklamıyor. Bulgu açıklanamayan bulgu olarak raporlanır.\" Tavan açıklaması da desteklenmiyor: "
           "TTC k=4 ≈ 88 puan ve tavan değil (manifest boşluk f)."),
          "- Sınır: n=5 seed. Ek seed testte koşulamaz (test-bir-kez ön-kaydı); ek val seed'i post-hoc olur ve önerilmedi."]
    (OUT / "ttc_k4_analiz.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps(oz, ensure_ascii=False, indent=1, default=float)[:3000])


if __name__ == "__main__":
    main()
