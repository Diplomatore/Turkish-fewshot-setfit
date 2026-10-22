#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""k5_ttc_duyarlilik.py — K5 TTC val doğrulamasının ön-kayıtlı DUYARLILIK analizi (konu.md "TARİHLİ EK — 2026-10-02 21:06", (i)).

Ön-kayıt (birebir): "TTC val doğrulaması (madde 3) yakın kopyaları çıkarılmış val alt kümesinde (303 belge) aynı karar kuralıyla
(beş k ortalaması farkı + 25 çift Wilcoxon) ayrıca hesaplanır ... Alt kümeler preds dosyalarından hesaplanır, yeniden koşum yapılmaz.
Birincil sonuçla çelişirse ikisi birlikte raporlanır; kazanan ve kararlar değişmez."

Uygulama:
  koşumlar   = sonuclar/karar-K5-ttc.md "Koşum kimlikleri" tablosundaki 50 koşum (25 aday + 25 baseline); başka koşum aranmaz.
  okunan     = runs/<run>/metrics.json (val_macro_f1, valfs_macro_f1) ve runs/<run>/preds_val.jsonl'ın YALNIZ bolme == "val" satırları.
               Test dosyalarına (metrics_test.json / preds_test.jsonl) dokunulmaz; runs/ altına yazılmaz.
  metrik     = sklearn f1_score(y, tahmin, labels=range(6), average="macro", zero_division=0)  (rakip_kos.py metrikler() ile aynı çağrı)
  doğrulama  = önce tam 340 belgede yeniden hesaplanan makro-F1 metrics.json val_macro_f1 ile BİREBİR (fark == 0.0) eşleşmeli;
               tek bir koşumda bile fark ≠ 0 → DUR (rc 2), alt küme hesaplanmaz.
               Ayrıca karar dosyasındaki d_i (4 ondalık), Δ_5k ve p metrics.json'dan yeniden üretilir (tutarlılık).
  alt küme   = val 340 − sonuclar/yakin_kopya_idleri.json["ttc3600"]["val"]["yk0.8"] (37) = 303 belge  [ön-kayıtlı]
               bilgi amaçlı: − ["yk0.9"] (31) = 309 belge (ön-kayıtta yok; karara/yoruma esas değil)
  kural      = k5_ttc_karar.py ile aynı: Δ_5k = ort_k ort_s aday − ort_k ort_s baseline; d_i = aday(k,s) − baseline(k,s), n=25;
               scipy.stats.wilcoxon(d, alternative="greater", zero_method="wilcox"); "genelleşti" ⇔ Δ_5k > 0 ve p < 0.05.
  Birincil kararı DEĞİŞTİRMEZ.

Kullanım (WS kökü, CPU, ≤2 thread):
  env/.venv/Scripts/python.exe scripts/k5_ttc_duyarlilik.py [--md sonuclar/k5-ttc-duyarlilik.md] [--json sonuclar/k5-ttc-duyarlilik.json]
Çıkış: 0 tamam · 2 doğrulama başarısız (DUR) · 3 girdi eksik/tutarsız.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "2"

import argparse
import hashlib
import json
import re
import statistics as st
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
KLER = [2, 4, 8, 16, 32]
SEEDLER = [0, 1, 2, 3, 4]
C = 6
KARAR_MD = "sonuclar/karar-K5-ttc.md"
YK_JSON = "sonuclar/yakin_kopya_idleri.json"
SATIR = re.compile(r"^\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\S+)\s*\|\s*(\S+)\s*\|\s*([+-]\d+\.\d+)\s*\|\s*$")


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def kosumlari_oku(kok):
    """karar-K5-ttc.md koşum kimlikleri tablosu → {(k,s): (aday_run, eb_run, d_4ondalik)}"""
    out = {}
    bolum = False
    for satir in (kok / KARAR_MD).read_text(encoding="utf-8").splitlines():
        if satir.startswith("## Koşum kimlikleri"):
            bolum = True
            continue
        if bolum and satir.startswith("## "):
            break
        m = SATIR.match(satir) if bolum else None
        if m:
            k, s = int(m.group(1)), int(m.group(2))
            out[(k, s)] = (m.group(3), m.group(4), float(m.group(5)))
    return out


def preds_val(run_dir):
    """preds_val.jsonl → yalnız bolme == 'val' satırları: {id: (y, tahmin)}"""
    out = {}
    with open(run_dir / "preds_val.jsonl", encoding="utf-8") as f:
        for l in f:
            r = json.loads(l)
            if r.get("bolme") != "val":
                continue
            if r["id"] in out:
                raise ValueError(f"{run_dir.name}: yinelenen id {r['id']}")
            out[r["id"]] = (int(r["y"]), int(r["tahmin"]))
    return out


def makro_f1(P, ids):
    from sklearn.metrics import f1_score
    y = [P[i][0] for i in ids]
    p = [P[i][1] for i in ids]
    return float(f1_score(y, p, labels=list(range(C)), average="macro", zero_division=0))


def dogruluk(P, ids):
    return sum(P[i][0] == P[i][1] for i in ids) / len(ids)


def wilcoxon_p(d):
    from scipy.stats import wilcoxon
    if all(x == 0 for x in d):
        return float("nan"), 1.0
    w = wilcoxon(d, alternative="greater", zero_method="wilcox")
    return float(w.statistic), float(w.pvalue)


def kural(A, E, anahtar):
    """A, E: {(k,s): skor} → özet (k5_ttc_karar.py ile aynı hesap)"""
    d = [A[x] - E[x] for x in anahtar]
    hucre = {k: (st.mean(A[(k, s)] for s in SEEDLER), st.mean(E[(k, s)] for s in SEEDLER)) for k in KLER}
    ana_a = st.mean(a for a, _ in hucre.values())
    ana_e = st.mean(e for _, e in hucre.values())
    delta = ana_a - ana_e
    assert abs(delta - st.mean(d)) < 1e-12
    W, p = wilcoxon_p(d)
    return {
        "ana_aday": ana_a, "ana_eb": ana_e, "delta5k": delta, "W": W, "p": p,
        "d_pozitif": sum(x > 0 for x in d), "d_negatif": sum(x < 0 for x in d), "d_sifir": sum(x == 0 for x in d),
        "kosul_delta": delta > 0, "kosul_p": p < 0.05, "genellesti": bool(delta > 0 and p < 0.05),
        "d": d,
        "hucre": {str(k): {"baseline": e, "aday": a, "delta": a - e,
                           "d_pozitif": sum(A[(k, s)] > E[(k, s)] for s in SEEDLER)} for k, (a, e) in hucre.items()},
    }


def main():
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("--kok", default=str(WS))
    ap.add_argument("--md", default="sonuclar/k5-ttc-duyarlilik.md")
    ap.add_argument("--json", default="sonuclar/k5-ttc-duyarlilik.json")
    a = ap.parse_args()
    kok = Path(a.kok).resolve()

    K = kosumlari_oku(kok)
    anahtar = [(k, s) for k in KLER for s in SEEDLER]
    if sorted(K) != sorted(anahtar):
        print(f"GİRDİ TUTARSIZ: karar dosyasında {len(K)}/25 (k,seed) satırı")
        return 3
    yk = json.loads((kok / YK_JSON).read_text(encoding="utf-8"))["ttc3600"]["val"]
    yk08, yk09 = set(yk["yk0.8"]), set(yk["yk0.9"])

    # --- 1) okuma + tam-340 doğrulaması (fark 0 değilse DUR) ---
    P, M = {}, {}
    for key in anahtar:
        for rol, run in (("aday", K[key][0]), ("eb", K[key][1])):
            rd = kok / "runs" / run
            if not (rd / "metrics.json").exists() or not (rd / "preds_val.jsonl").exists():
                print(f"GİRDİ EKSİK: {run}")
                return 3
            P[(rol, key)] = preds_val(rd)
            M[(rol, key)] = json.loads((rd / "metrics.json").read_text(encoding="utf-8"))
    val_ids = sorted(P[("aday", anahtar[0])])
    for x, Px in P.items():
        if sorted(Px) != val_ids:
            print(f"GİRDİ TUTARSIZ: {x} val id kümesi farklı")
            return 3
    # etiketler koşumlar arasında aynı olmalı
    y_ref = {i: P[("aday", anahtar[0])][i][0] for i in val_ids}
    for x, Px in P.items():
        if any(Px[i][0] != y_ref[i] for i in val_ids):
            print(f"GİRDİ TUTARSIZ: {x} y etiketleri farklı")
            return 3
    if len(val_ids) != 340 or not yk08 <= set(val_ids) or not yk09 <= set(val_ids):
        print(f"GİRDİ TUTARSIZ: n_val={len(val_ids)}, yk0.8⊆val={yk08 <= set(val_ids)}, yk0.9⊆val={yk09 <= set(val_ids)}")
        return 3

    dogrulama = []
    maks_fark = 0.0
    for x in sorted(P):
        f_tam = makro_f1(P[x], val_ids)
        m = M[x]
        fark = abs(f_tam - m["val_macro_f1"])
        fark_fs = abs(f_tam - m["valfs_macro_f1"])
        maks_fark = max(maks_fark, fark, fark_fs)
        dogrulama.append((x, f_tam, m["val_macro_f1"], fark))
    if maks_fark != 0.0:
        print(f"DOĞRULAMA BAŞARISIZ — tam 340'ta yeniden hesap metrics.json ile birebir değil (maks |fark| = {maks_fark:.3e}). DUR.")
        for x, f, mv, fk in dogrulama:
            if fk != 0.0:
                print(f"  {x}: yeniden={f!r} metrics={mv!r} fark={fk:.3e}")
        return 2

    # birincil karar yeniden üretimi (karar dosyası tutarlılığı)
    tam = {rol: {key: M[(rol, key)]["val_macro_f1"] for key in anahtar} for rol in ("aday", "eb")}
    birincil = kural(tam["aday"], tam["eb"], anahtar)
    d_tutarsiz = [key for key, di in zip(anahtar, birincil["d"]) if abs(round(di, 4) - K[key][2]) > 1e-9]
    if d_tutarsiz:
        print(f"GİRDİ TUTARSIZ: karar dosyası d_i ile yeniden hesap uyuşmuyor: {d_tutarsiz}")
        return 3

    # --- 2) alt kümeler ---
    alt = {}
    for ad, cikar in (("yk0.8", yk08), ("yk0.9", yk09)):
        ids = [i for i in val_ids if i not in cikar]
        S = {rol: {key: makro_f1(P[(rol, key)], ids) for key in anahtar} for rol in ("aday", "eb")}
        r = kural(S["aday"], S["eb"], anahtar)
        r["n_belge"] = len(ids)
        r["n_cikarilan"] = len(cikar)
        r["sinif_dagilimi"] = {str(c): sum(y_ref[i] == c for i in ids) for c in range(C)}
        r["skor"] = {rol: {f"k{k}_s{s}": S[rol][(k, s)] for k, s in anahtar} for rol in S}
        alt[ad] = r
    # tanımlayıcı: çıkarılan 37 yakın-kopya belgede doğruluk (beş k ortalaması); karara girmez
    yk_list = sorted(yk08)
    acc_yk = {rol: st.mean(st.mean(dogruluk(P[(rol, (k, s))], yk_list) for s in SEEDLER) for k in KLER) for rol in ("aday", "eb")}
    rest = [i for i in val_ids if i not in yk08]
    acc_rest = {rol: st.mean(st.mean(dogruluk(P[(rol, (k, s))], rest) for s in SEEDLER) for k in KLER) for rol in ("aday", "eb")}

    # --- 3) rapor ---
    b, s8, s9 = birincil, alt["yk0.8"], alt["yk0.9"]
    ayni_yon = s8["genellesti"] == b["genellesti"]
    karar_txt = lambda r: "GENELLEŞTİ ölçütünü karşılar" if r["genellesti"] else "GENELLEŞTİ ölçütünü karşılamaz"
    girdi_sha = {KARAR_MD: sha256(kok / KARAR_MD), YK_JSON: sha256(kok / YK_JSON),
                 "scripts/k5_ttc_duyarlilik.py": sha256(Path(__file__).resolve())}
    try:
        import sklearn, scipy
        surum = {"python": sys.version.split()[0], "sklearn": sklearn.__version__, "scipy": scipy.__version__}
    except Exception:
        surum = {}

    L = ["# K5 TTC val doğrulaması — ön-kayıtlı duyarlılık analizi (yakın kopyalar çıkarılmış val alt kümesi)", "",
         f"*2026-10-03 · tahlilci (ikincil analiz) · betik `scripts/k5_ttc_duyarlilik.py` (sha256 `{girdi_sha['scripts/k5_ttc_duyarlilik.py']}`) · "
         "CPU, ≤2 thread, GPU yok, yeniden koşum yok.*", "",
         "**Ön-kayıt:** konu.md \"TARİHLİ EK — 2026-10-02 21:06\", duyarlılık (i). Madde 3'teki karar kuralı (beş k ortalaması farkı > 0 **ve** 25 (k, seed) "
         "çifti üzerinden tek yönlü Wilcoxon, `alternative=\"greater\"`, `zero_method=\"wilcox\"`, p < 0.05) yakın kopyaları çıkarılmış "
         "val alt kümesinde **ayrıca** uygulanır. Bu analiz **ikincildir**: birincil karar (`sonuclar/karar-K5-ttc.md`, GENELLEŞTİ) ve kazanan (H04) "
         "değişmez. Sonuçlar çelişseydi ikisi birlikte raporlanacaktı.", "",
         "**Girdiler:** karar dosyasındaki 50 koşum (25 H04 + 25 baseline_setfit_mmpnet_ttc). Her koşum için yalnız `metrics.json` ile "
         "`preds_val.jsonl` dosyasının `bolme == \"val\"` satırları okundu. Test dosyaları açılmadı. Yakın kopya id'leri "
         f"`{YK_JSON}` → `ttc3600.val.yk0.8` (37 id) dosyasından alındı; yk0.9 (31 id) yalnız bilgi amaçlı kullanıldı. Metrik: "
         "`f1_score(labels=0..5, average=\"macro\", zero_division=0)`; `rakip_kos.py` `metrikler()` ile aynı çağrı.", "",
         "## 1. Doğrulama (alt küme hesabından önce)", "",
         f"- 50 koşumun hepsinde val 340 belge, id kümesi ve y etiketleri aynı. yk0.8 ⊂ val (37), yk0.9 ⊂ val (31).",
         f"- Tam 340 belgede yeniden hesaplanan makro-F1 ile `metrics.json` `val_macro_f1` (ve `valfs_macro_f1`) arasındaki "
         f"**maksimum |fark| = {maks_fark}**. 50/50 koşum birebir eşleşiyor, yani **GEÇTİ**.",
         f"- metrics.json'dan birincil kural yeniden üretildi: Δ_5k = {b['delta5k']:+.4f}, W = {b['W']}, p = {b['p']:.5g}, "
         f"d>0/<0 = {b['d_pozitif']}/{b['d_negatif']}. 25 d_i'nin hepsi karar dosyasıyla 4 ondalıkta aynı.", "",
         "## 2. Sonuç — ön-kayıtlı alt küme (yk0.8 çıkarıldı, 303 belge) ve birincil ile karşılaştırma", "",
         "| ölçü | birincil (tam val, 340) | **duyarlılık (yk0.8 çıkarıldı, 303)** | bilgi: yk0.9 çıkarıldı (309) |", "|---|---|---|---|",
         f"| baseline — makro-F1, beş k ort. | {b['ana_eb']:.4f} | {s8['ana_eb']:.4f} | {s9['ana_eb']:.4f} |",
         f"| aday H04 — makro-F1, beş k ort. | {b['ana_aday']:.4f} | {s8['ana_aday']:.4f} | {s9['ana_aday']:.4f} |",
         f"| **Δ_5k** | {b['delta5k']:+.5f} ({100 * b['delta5k']:+.2f} puan) | **{s8['delta5k']:+.5f} ({100 * s8['delta5k']:+.2f} puan)** | "
         f"{s9['delta5k']:+.5f} ({100 * s9['delta5k']:+.2f} puan) |",
         f"| d_i > 0 / < 0 / = 0 | {b['d_pozitif']} / {b['d_negatif']} / {b['d_sifir']} | {s8['d_pozitif']} / {s8['d_negatif']} / {s8['d_sifir']} | "
         f"{s9['d_pozitif']} / {s9['d_negatif']} / {s9['d_sifir']} |",
         f"| Wilcoxon W (n=25) | {b['W']} | {s8['W']} | {s9['W']} |",
         f"| p (tek yönlü) | {b['p']:.5g} | **{s8['p']:.5g}** | {s9['p']:.5g} |",
         f"| Δ_5k > 0 ve p < 0.05 | {'EVET' if b['genellesti'] else 'HAYIR'} | **{'EVET' if s8['genellesti'] else 'HAYIR'}** | "
         f"{'EVET' if s9['genellesti'] else 'HAYIR'} |", "",
         f"Alt küme sınıf dağılımı (303; etiket 0..5): {s8['sinif_dagilimi']}.", "",
         "## 3. Hücre tablosu (tanımlayıcı; hücre kararı YOK) — makro-F1, n=5 ort.", "",
         "| k | baseline 340 | aday 340 | Δ 340 | d>0 | baseline 303 | aday 303 | **Δ 303** | d>0 | Δ 309 (bilgi) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for k in KLER:
        hb, h8, h9 = b["hucre"][str(k)], s8["hucre"][str(k)], s9["hucre"][str(k)]
        L.append(f"| {k} | {hb['baseline']:.3f} | {hb['aday']:.3f} | {hb['delta']:+.3f} | {hb['d_pozitif']}/5 | "
                 f"{h8['baseline']:.3f} | {h8['aday']:.3f} | **{h8['delta']:+.3f}** | {h8['d_pozitif']}/5 | {h9['delta']:+.3f} |")
    L += ["", "## 4. (k, seed) çiftleri — d_i, tam val ve alt küme", "",
          "| k | seed | d (340) | d (303) | d (309) |", "|---|---|---|---|---|"]
    for key, d0, d8, d9 in zip(anahtar, b["d"], s8["d"], s9["d"]):
        L.append(f"| {key[0]} | {key[1]} | {d0:+.4f} | {d8:+.4f} | {d9:+.4f} |")
    L += ["", "## 5. Tanımlayıcı: çıkarılan 37 yakın kopya belgede doğruluk (karara girmez)", "",
          "Doğruluk beş k ortalamasıdır (her k'de 5 seed ortalaması). 37 belge 6 sınıfa dağıldığı için makro-F1 kararsız olurdu; bu yüzden doğruluk verildi.", "",
          "| alt küme | baseline | aday H04 | fark |", "|---|---|---|---|",
          f"| 37 yakın kopya | {acc_yk['eb']:.4f} | {acc_yk['aday']:.4f} | {acc_yk['aday'] - acc_yk['eb']:+.4f} |",
          f"| 303 kalan | {acc_rest['eb']:.4f} | {acc_rest['aday']:.4f} | {acc_rest['aday'] - acc_rest['eb']:+.4f} |", "",
          "## 6. Tek cümlelik sonuç", ""]
    sonuc = (f"Yakın kopyaları çıkarılmış TTC val alt kümesinde (303 belge), H04'ün baseline'a üstünlüğü aynı ön-kayıtlı kuralla "
             f"Δ_5k = {100 * s8['delta5k']:+.2f} puan, {s8['d_pozitif']}/25 pozitif çift, tek yönlü Wilcoxon p = {s8['p']:.2g} çıktı. "
             f"Bu sonuç {karar_txt(s8)}; dolayısıyla birincil sonuçla (Δ_5k = {100 * b['delta5k']:+.2f} puan, p = {b['p']:.2g}) "
             + ("**aynı yöndedir**. Birincil GENELLEŞTİ kararı yakın kopyalara dayanmıyor." if ayni_yon and s8["genellesti"]
                else "**çelişir**: iki sonuç birlikte raporlanır, birincil karar ve kazanan ön-kayıt gereği değişmez." if not ayni_yon
                else "aynı yöndedir (ikisi de ölçütü karşılamıyor)."))
    L += [sonuc, "", "## 7. Makale veri bölümü paragrafının son cümlesi için taslak", "",
          "*(`sonuclar/yakin_kopya_oranlari.md` paragrafının son cümlesinin yerine geçecek taslaktır. O dosyaya ekleme yapılmadı. "
          "Test duyarlılığı (ii) test kuyrukları bittikten sonra hesaplanacak; aşağıdaki köşeli parantezli kısım o zaman doldurulmalı.)*", ""]
    if s8["genellesti"]:
        taslak = (f"> Bu nedenle ana sonuçların yanında, yakın kopyaları çıkarılmış değerlendirme alt kümelerindeki sonuçları da duyarlılık analizi olarak "
                  f"raporluyoruz (Bölüm X). TTC-3600 val doğrulamasında yakın kopyalar çıkarıldığında (303 belge) önerilen varyantın baseline'a üstünlüğü "
                  f"korunmaktadır: beş k ortalamasında {100 * s8['delta5k']:+.1f} puan (tam val'de {100 * b['delta5k']:+.1f}), "
                  f"25 (k, seed) çiftinden {s8['d_pozitif']} tanesinde fark pozitif, tek yönlü Wilcoxon p = {s8['p']:.2g}. "
                  f"[Test alt kümeleri (TTC 302, OffensEval-TR 3.504, TSATweets 577 belge) için sonuçlar Tablo Y'dedir.]")
    else:
        taslak = (f"> Bu nedenle ana sonuçların yanında, yakın kopyaları çıkarılmış değerlendirme alt kümelerindeki sonuçları da duyarlılık analizi olarak "
                  f"raporluyoruz (Bölüm X). TTC-3600 val doğrulamasında yakın kopyalar çıkarıldığında (303 belge) fark beş k ortalamasında "
                  f"{100 * s8['delta5k']:+.1f} puana iner (tam val'de {100 * b['delta5k']:+.1f}) ve ön-kayıtlı ölçütü karşılamaz "
                  f"(tek yönlü Wilcoxon p = {s8['p']:.2g}). Birincil sonuç bu nedenle yakın kopyalara duyarlıdır. "
                  f"[Test alt kümeleri için sonuçlar Tablo Y'dedir.]")
    L += [taslak, "", "## Sürüm ve girdi künyesi", ""]
    L += [f"- `{k}` sha256 `{v}`" for k, v in girdi_sha.items()]
    if surum:
        L.append(f"- {', '.join(f'{k} {v}' for k, v in surum.items())}")
    md = "\n".join(L) + "\n"

    J = {"on_kayit": "konu.md TARİHLİ EK 2026-10-02 21:06 (i)", "birincil_karar_dosyasi": KARAR_MD, "girdi_sha256": girdi_sha, "surum": surum,
         "dogrulama": {"tam340_maks_mutlak_fark": maks_fark, "n_kosum": len(P), "gecti": maks_fark == 0.0,
                       "karar_dosyasi_d_tutarli": True},
         "kosumlar": {f"k{k}_s{s}": {"aday": K[(k, s)][0], "baseline": K[(k, s)][1]} for k, s in anahtar},
         "birincil_340": {kk: v for kk, v in b.items()},
         "duyarlilik_yk0.8_303": s8, "bilgi_yk0.9_309": s9,
         "tanimlayici_dogruluk": {"yk37": acc_yk, "kalan303": acc_rest},
         "sonuc_cumlesi": sonuc, "birincil_ile_ayni_yon": ayni_yon, "birincil_karar_degismez": True}
    for yol, icerik in ((a.md, md), (a.json, json.dumps(J, ensure_ascii=False, indent=1) + "\n")):
        out = Path(yol)
        if not out.is_absolute():
            out = kok / out
        if "runs" in out.resolve().relative_to(kok).parts:
            raise SystemExit("runs/ altına yazılmaz")
        out.write_text(icerik, encoding="utf-8")
        print(f"yazıldı: {out}")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
