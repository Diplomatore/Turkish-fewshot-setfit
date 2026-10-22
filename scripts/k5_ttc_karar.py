#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""k5_ttc_karar.py — K5 TTC val doğrulaması kararı (konu.md "ÖN-KAYIT — Eleme Protokolü" madde 3, BİREBİR):
  "K4'ün kazanan varyantı (bir tane) TTC `val` bölmesinde (= val_fewshot, 340 örnek) k ∈ {2,4,8,16,32} × 5 seed ile bir kez koşulur.
   Karşılaştırma: kazananın kök ebeveyni olan aynı yöntemli baseline (SetFit varyantı → baseline_setfit_mmpnet_ttc), aynı k ve seed'lerde.
   Karar kuralı: TTC val makro-F1 (beş k ortalaması) farkı > 0 VE (k, seed) çiftleri üzerinden tek yönlü Wilcoxon işaretli sıra testi
   p < 0,05 → '3. sette genelleşti'. Aksi hâlde 'genelleşmedi'. Sonuç ne olursa olsun makaleye girer; kazanan değiştirilmez."
Uygulama:
  metrik  = val_macro_f1 (TTC'de val_fewshot = val → valfs_macro_f1 ile eşit olmalı; değilse GEÇERSİZ)
  Δ_5k    = ort_k[ ort_s aday(k,s) ] − ort_k[ ort_s baseline(k,s) ]      (25/25 tamken = ort(d_i))
  d_i     = aday(k,s) − baseline(k,s), i = 1..25
  p       = scipy.stats.wilcoxon(d, alternative="greater", zero_method="wilcox")   (K4 k4_karar.py ile aynı çağrı; tüm d_i = 0 → p = 1)
  GENELLEŞTİ : 25/25 çift tamam ve Δ_5k > 0 ve p < 0.05 ;  GENELLEŞMEDİ : diğer her durum (25/25 tamken).
Yalnız damgalı (.done rc=0, metrics_var) ve aşama 2–3 koşumları (duman/kontrol hariç); varyant adı TAM eşleşme.
Karar VERİLMEYEN durumlar: 25/25 eksik (rc 3) · çift koşum (rc 4) · geçerlilik bayrağı bozuk (kısaltılmış koşum, val≠valfs, seçim bayrağı) (rc 5)
· İKİNCİ ADAYIN TTC koşumu da var (madde 3 "ikinci aday yoktur") (rc 6).
Hücre tablosu yalnız tanımlayıcıdır (hücre kararı YOK).

Kullanım (WS kökü; YALNIZ aday dondurulup K5 kuyruğu bittikten sonra):
  env/.venv/Scripts/python.exe scripts/k5_ttc_karar.py --aday H04|H06a [--md sonuclar/karar-K5-ttc.md] [--kok <WS>]
Çıkış: 0 GENELLEŞTİ, 1 GENELLEŞMEDİ, 3 eksik, 4 çift koşum, 5 geçersiz, 6 ikinci aday.
"""
import argparse
import json
import math
import statistics as st
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
KLER = [2, 4, 8, 16, 32]
SEEDLER = [0, 1, 2, 3, 4]
ADAY_ONEK = {"H04": "H04_setfit_emrecan_h02sec_ttc", "H06a": "H06a_setfit_emrecan_emsec_ttc"}
GOMME_BAYRAK = {"H04": "secim_gomme_mmpnet", "H06a": "secim_gomme_emrecan"}
EB_ONEK = "baseline_setfit_mmpnet_ttc"


class CiftKosum(Exception):
    pass


def topla(kok, onek):
    """(k, seed) → {run, val, valfs, m}; aşama 2–3, rc=0, metrics_var, varyant TAM eşleşme."""
    out = {}
    for d in sorted((kok / "runs").iterdir()):
        cfgp, donep = d / "config.json", d / ".done"
        if not (cfgp.exists() and donep.exists()):
            continue
        cfg = json.loads(cfgp.read_text(encoding="utf-8"))
        v = cfg.get("varyant", "")
        if not v.startswith(onek + "_k"):
            continue
        dn = json.loads(donep.read_text(encoding="utf-8"))
        if dn.get("rc") != 0 or not dn.get("metrics_var") or cfg.get("asama") not in (2, 3):
            continue
        for k in KLER:
            if v == f"{onek}_k{k}":
                key = (k, int(cfg["seed"]))
                if key in out:
                    raise CiftKosum(f"çift koşum {onek} {key}: {out[key]['run']} ve {d.name}")
                m = dn["metrics"]
                out[key] = {"run": d.name, "val": m.get("val_macro_f1"), "valfs": m.get("valfs_macro_f1"), "m": m}
    return out


def gecerlilik(aday, A, E):
    sorun = []
    for key, r in sorted(A.items()):
        m = r["m"]
        if m.get("kisaltilmis") != 0:
            sorun.append(f"aday {key} kısaltılmış koşum")
        if m.get("kshot_gecerli") != 1 or m.get("secim_sha_ozet_ayni") != 1 or m.get(GOMME_BAYRAK[aday]) != 1:
            sorun.append(f"aday {key} seçim bayrağı bozuk (kshot_gecerli/secim_sha_ozet_ayni/{GOMME_BAYRAK[aday]})")
        if m.get("set") not in (None, "ttc3600"):
            sorun.append(f"aday {key} set {m.get('set')}")
    for etiket, X in (("aday", A), ("baseline", E)):
        for key, r in sorted(X.items()):
            if r["val"] is None or r["valfs"] is None or not math.isfinite(r["val"]) or r["val"] != r["valfs"]:
                sorun.append(f"{etiket} {key} val_macro_f1 ≠ valfs_macro_f1 veya sonlu değil (TTC'de eşit olmalı)")
            if etiket == "baseline" and r["m"].get("kisaltilmis") != 0:
                sorun.append(f"baseline {key} kısaltılmış koşum")
    return sorun


def wilcoxon_p(d):
    from scipy.stats import wilcoxon
    if all(x == 0 for x in d):
        return float("nan"), 1.0              # scipy tüm-sıfırda hata verir; 'greater' için kanıt yok → p = 1
    w = wilcoxon(d, alternative="greater", zero_method="wilcox")
    return float(w.statistic), float(w.pvalue)


def karar_ver(aday, kok):
    """→ (rc, karar, rapor_satırları, özet_dict)"""
    onek = ADAY_ONEK[aday]
    L = [f"# K5 TTC val doğrulaması — aday {aday} (`{onek}_k*` vs `{EB_ONEK}_k*`)", "",
         "Kural (konu.md ÖN-KAYIT madde 3): beş k ortalaması farkı > 0 **ve** 25 (k, seed) çifti üzerinden tek yönlü Wilcoxon p < 0.05 "
         "→ GENELLEŞTİ; aksi hâlde GENELLEŞMEDİ. Metrik: TTC val makro-F1 (`val_macro_f1` = `valfs_macro_f1`).", ""]
    diger = [x for x in ADAY_ONEK if x != aday]
    try:
        A, E = topla(kok, onek), topla(kok, EB_ONEK)
        D = {x: topla(kok, ADAY_ONEK[x]) for x in diger}
    except CiftKosum as e:
        L.append(f"**KARAR VERİLMEDİ — {e}**")
        return 4, "ÇİFT KOŞUM (karar verilmez)", L, {}
    if any(D.values()):
        L.append(f"**KARAR VERİLMEDİ — ikinci adayın TTC koşumları da var ({', '.join(x for x in D if D[x])}); ön-kayıt madde 3: "
                 "'ikinci aday … yoktur'. Şef/kullanıcı incelemesi gerekir.**")
        return 6, "İKİNCİ ADAY (karar verilmez)", L, {}
    anahtar = [(k, s) for k in KLER for s in SEEDLER]
    eksik = [x for x in anahtar if x not in A or x not in E]
    L.append(f"Eşleştirilmiş (k, seed) çifti: {len(anahtar) - len(eksik)}/25" + (f" — EKSİK {len(eksik)}: {eksik[:8]}" if eksik else ""))
    L.append("")
    if eksik:
        L.append("**KARAR VERİLMEDİ (25/25 tamamlanmadan karar yok).**")
        return 3, "EKSİK (karar verilmez)", L, {"n": len(anahtar) - len(eksik)}
    sorun = gecerlilik(aday, A, E)
    if sorun:
        L += ["**KARAR VERİLMEDİ — geçerlilik sorunu:**", ""] + [f"- {s}" for s in sorun]
        return 5, "GEÇERSİZ (karar verilmez)", L, {"sorun": sorun}
    d = [A[x]["val"] - E[x]["val"] for x in anahtar]
    hucre = {k: (st.mean(A[(k, s)]["val"] for s in SEEDLER), st.mean(E[(k, s)]["val"] for s in SEEDLER)) for k in KLER}
    ana_a = st.mean(a for a, _ in hucre.values())
    ana_e = st.mean(e for _, e in hucre.values())
    delta5k = ana_a - ana_e
    assert abs(delta5k - st.mean(d)) < 1e-12, (delta5k, st.mean(d))
    W, p = wilcoxon_p(d)
    gen = delta5k > 0 and p < 0.05
    karar, rc = ("GENELLEŞTİ (3. sette)", 0) if gen else ("GENELLEŞMEDİ", 1)
    L += ["| ölçü | değer |", "|---|---|",
          f"| aday — TTC val makro-F1, beş k ortalaması | {ana_a:.4f} |",
          f"| baseline — TTC val makro-F1, beş k ortalaması | {ana_e:.4f} |",
          f"| **Δ_5k** (beş k ortalaması farkı) | **{delta5k:+.4f}** ({100 * delta5k:+.2f} puan) |",
          f"| d_i > 0 / < 0 / = 0 | {sum(x > 0 for x in d)} / {sum(x < 0 for x in d)} / {sum(x == 0 for x in d)} |",
          f"| Wilcoxon tek yönlü (greater, zero_method=wilcox), n=25 | W={W}, **p={p:.5g}** |",
          f"| koşul Δ_5k > 0 | {'EVET' if delta5k > 0 else 'HAYIR'} |",
          f"| koşul p < 0.05 | {'EVET' if p < 0.05 else 'HAYIR'} |",
          f"| **KARAR** | **{karar}** |", "",
          "## Hücre tablosu (tanımlayıcı; hücre kararı YOK) — TTC val makro-F1, n=5 ort", "",
          "| k | baseline | aday | Δ | d>0 |", "|---|---|---|---|---|"]
    for k in KLER:
        a_, e_ = hucre[k]
        L.append(f"| {k} | {e_:.3f} | {a_:.3f} | {a_ - e_:+.3f} | {sum(A[(k, s)]['val'] > E[(k, s)]['val'] for s in SEEDLER)}/5 |")
    L += ["", "## Koşum kimlikleri", "", "| k | seed | aday run | baseline run | d |", "|---|---|---|---|---|"]
    for (k, s), di in zip(anahtar, d):
        L.append(f"| {k} | {s} | {A[(k, s)]['run']} | {E[(k, s)]['run']} | {di:+.4f} |")
    return rc, karar, L, {"delta5k": delta5k, "p": p, "W": W, "d": d, "ana_aday": ana_a, "ana_eb": ana_e}


def main():
    p = argparse.ArgumentParser(allow_abbrev=False)
    p.add_argument("--aday", choices=sorted(ADAY_ONEK), required=True)
    p.add_argument("--kok", default=str(WS))
    p.add_argument("--md", default=None)
    a = p.parse_args()
    kok = Path(a.kok).resolve()
    rc, karar, L, _ = karar_ver(a.aday, kok)
    md = "\n".join(L) + "\n"
    print(md)
    print(f"KARAR: {karar} (rc={rc})")
    if a.md:
        out = Path(a.md)
        if not out.is_absolute():
            out = kok / out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md, encoding="utf-8")
        print(f"yazıldı: {out}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
