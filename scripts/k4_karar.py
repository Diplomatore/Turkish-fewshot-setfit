#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""k4_karar.py — K4 kart kararı (hipotezler/H*.md "Öldürme kuralı" birebir):
  d_i = valfs_macro_f1(varyant, set, k, seed) − valfs_macro_f1(ebeveyn, set, k, seed), i = 1..50
  Δ_ana = ort(d_i);  p = scipy.stats.wilcoxon(d, alternative="greater", zero_method="wilcox")
  İNCELE: Δ_ana > --incele veya tavan ihlali — tavan = 5 seed'lik HÜCRE ortalaması farkı > --tavan (eşikler KARTTAN; H01 0.10/0.20, H02 0.07/0.14)
  KIRMIZI: herhangi bir hücre ortalaması OffE ≥ 0.80 / TSAT ≥ 0.70 (kart "görülmemiş kadar iyi"; sızıntı şüphesi)
  Not: bölünmüş kuyruk parçalarının beklenti kapısı tavanı parça seed'leri üzerinden hesaplar; kart tanımı 5 seed'dir → karar BURADA.
  TUT   : 50/50 üçlü tamam ve Δ_ana > 0 ve p < 0.05 ve İNCELE değil
  ÖLDÜR : diğer her durum.  Hücre başına karar YOK (yalnız tanımlayıcı tablo).
Tam val makro-F1 (val_macro_f1) yalnız İKİNCİL raporlanır (konu.md tarihli ek 3b) — karara girmez.
Yalnız damgalı (.done rc=0, metrics_var) ve aşama 2–3 (ızgara satırları; aşama 1 duman hariç).

Kullanım (WS kökü): env/.venv/Scripts/python.exe scripts/k4_karar.py --kart H01 --varyant-onek H01_setfit_emrecan
        [--ebeveyn-onek baseline_setfit_mmpnet] [--md sonuclar/karar-H01.md]
Çıkış: 0 TUT, 1 ÖLDÜR, 2 İNCELE, 3 eksik üçlü, 4 KIRMIZI.
"""
import argparse, json, statistics as st, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
WS = Path(__file__).resolve().parents[1]
SETLER = {"offenseval_tr": "offe", "tsatweets": "tsat"}
KLER = [2, 4, 8, 16, 32]


def topla(onek, asamalar):
    out = {}
    for d in sorted((WS / "runs").iterdir()):
        cfgp, donep = d / "config.json", d / ".done"
        if not (cfgp.exists() and donep.exists()):
            continue
        cfg = json.loads(cfgp.read_text(encoding="utf-8")); dn = json.loads(donep.read_text(encoding="utf-8"))
        v = cfg.get("varyant", "")
        if dn.get("rc") != 0 or not dn.get("metrics_var") or cfg.get("asama") not in asamalar:
            continue
        for s, kisa in SETLER.items():
            for k in KLER:
                if v == f"{onek}_{kisa}_k{k}":
                    key = (s, k, int(cfg["seed"]))
                    if key in out:
                        sys.exit(f"HATA: çift koşum {onek} {key}: {out[key]['run']} ve {d.name}")
                    m = dn["metrics"]
                    out[key] = {"run": d.name, "valfs": m["valfs_macro_f1"], "val": m["val_macro_f1"]}
    return out


def main():
    p = argparse.ArgumentParser(); p.add_argument("--kart", required=True); p.add_argument("--varyant-onek", required=True)
    p.add_argument("--ebeveyn-onek", default="baseline_setfit_mmpnet"); p.add_argument("--md")
    p.add_argument("--incele", type=float, required=True, help="kartın İNCELE eşiği (Δ_ana), ör. H01 0.10, H02 0.07")
    p.add_argument("--tavan", type=float, required=True, help="kartın hücre tavanı (5 seed ort. farkı), ör. H01 0.20, H02 0.14")
    a = p.parse_args()
    from scipy.stats import wilcoxon
    var = topla(a.varyant_onek, {2, 3}); ebe = topla(a.ebeveyn_onek, {2, 3})
    anahtar = [(s, k, sd) for s in SETLER for k in KLER for sd in range(5)]
    eksik = [x for x in anahtar if x not in var or x not in ebe]
    d = [var[x]["valfs"] - ebe[x]["valfs"] for x in anahtar if x not in eksik]
    d2 = [var[x]["val"] - ebe[x]["val"] for x in anahtar if x not in eksik]
    L = [f"# K4 kart kararı — {a.kart} (`{a.varyant_onek}` vs `{a.ebeveyn_onek}`)", "",
         f"Eşleştirilmiş üçlü: {len(d)}/50" + (f" — EKSİK {len(eksik)}: {eksik[:6]}" if eksik else ""), ""]
    if not d:
        print("\n".join(L)); return 3
    delta = st.mean(d); w = wilcoxon(d, alternative="greater", zero_method="wilcox"); pv = float(w.pvalue)
    ana_v = st.mean(st.mean(var[(s, k, sd)]["valfs"] for sd in range(5)) for s in SETLER for k in KLER) if not eksik else float("nan")
    ana_e = st.mean(st.mean(ebe[(s, k, sd)]["valfs"] for sd in range(5)) for s in SETLER for k in KLER) if not eksik else float("nan")
    TAVAN, SOTA = a.tavan, {"offenseval_tr": 0.80, "tsatweets": 0.70}
    hucre = {(s, k): (st.mean(var[(s, k, sd)]["valfs"] for sd in range(5)), st.mean(ebe[(s, k, sd)]["valfs"] for sd in range(5)))
             for s in SETLER for k in KLER} if not eksik else {}
    tavan_ihlal = [f"{SETLER[s]} k={k} Δ={v-e:+.3f}" for (s, k), (v, e) in hucre.items() if v - e > TAVAN]
    sota_ihlal = [f"{SETLER[s]} k={k} ort={v:.3f}" for (s, k), (v, e) in hucre.items() if v >= SOTA[s]]
    if eksik:
        karar, rc = "EKSİK (karar verilmez)", 3
    elif sota_ihlal:
        karar, rc = f"KIRMIZI (SOTA tavanı: {sota_ihlal})", 4
    elif tavan_ihlal:
        karar, rc = f"İNCELE (hücre tavanı +{TAVAN}: {tavan_ihlal})", 2
    elif delta > a.incele:
        karar, rc = f"İNCELE (Δ_ana > +{a.incele})", 2
    elif delta > 0 and pv < 0.05:
        karar, rc = "TUT", 0
    else:
        karar, rc = "ÖLDÜR", 1
    L += [f"| ölçü | değer |", "|---|---|",
          f"| ana metrik varyant (valfs, 2 set × 5 k eşit) | {ana_v:.4f} |", f"| ana metrik ebeveyn | {ana_e:.4f} |",
          f"| **Δ_ana** (ort d_i) | **{delta:+.4f}** ({delta*100:+.2f} puan) |",
          f"| d_i > 0 / < 0 / = 0 | {sum(x > 0 for x in d)} / {sum(x < 0 for x in d)} / {sum(x == 0 for x in d)} |",
          f"| Wilcoxon tek yönlü (greater, zero_method=wilcox) | W={float(w.statistic):.1f}, **p={pv:.4g}** |",
          f"| İKİNCİL — tam val makro-F1 Δ (karara girmez) | {st.mean(d2):+.4f} |",
          f"| İNCELE eşiği Δ_ana | +{a.incele} |",
          f"| hücre tavanı (5 seed ort. farkı ≤ +{TAVAN}) | {'İHLAL ' + str(tavan_ihlal) if tavan_ihlal else 'OK'} (en büyük {max((v-e for v, e in hucre.values()), default=float('nan')):+.3f}) |",
          f"| SOTA tavanı (OffE <0.80, TSAT <0.70) | {'İHLAL ' + str(sota_ihlal) if sota_ihlal else 'OK'} |",
          f"| **KARAR** | **{karar}** |", "",
          "## Hücre tablosu (tanımlayıcı; hücre kararı YOK) — valfs makro-F1, n=5 ort", "",
          "| set | k | ebeveyn | varyant | Δ | d>0 | tam-val Δ |", "|---|---|---|---|---|---|---|"]
    for s in SETLER:
        for k in KLER:
            ks = [(s, k, sd) for sd in range(5) if (s, k, sd) not in eksik]
            if not ks:
                continue
            ev = st.mean(ebe[x]["valfs"] for x in ks); vv = st.mean(var[x]["valfs"] for x in ks)
            L.append(f"| {SETLER[s]} | {k} | {ev:.3f} | {vv:.3f} | {vv-ev:+.3f} | {sum(var[x]['valfs'] > ebe[x]['valfs'] for x in ks)}/{len(ks)} | "
                     f"{st.mean(var[x]['val'] - ebe[x]['val'] for x in ks):+.3f} |")
    L += ["", "Koşum id'leri: " + ", ".join(sorted(var[x]["run"] for x in anahtar if x in var))]
    txt = "\n".join(L); print(txt)
    if a.md:
        (WS / a.md).write_text(txt + "\n", encoding="utf-8")
    return rc


if __name__ == "__main__":
    sys.exit(main())
