#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
makale_tur_delta.py — (makale için sonradan eklendi, 2026-10-04; deney-gelistirici, makale-uret Faz 1.5 madde M2)

Tur–Δ eğrisi verisi (Figür 5, orkestrasyon anlatısı). CPU; salt okuma; hiçbir sayı elle yazılmaz:
  * tur ve kart sırası  ← gunluk/deney-gunlugu.md "## Tur tablosu" (markdown ayrıştırma; varyant adı ters tırnaktan)
  * ana metrik ort/std, Δ ebeveyn + p (tek yönlü, kart kuralı), Δ kök (EB) + p (iki yönlü), karar
                         ← sonuclar/leaderboard.csv  duzey=sistem_ana_metrik (OffE+TSAT valfs, 2 set × 5 k × 5 seed)
  * K5 TTC val satırı    ← leaderboard.csv duzey=sistem_ttc_val (H04 vs EB)
  * K5 test satırı       ← sonuclar/k5_test_karsilastirma.csv (olcu=tam_test_f1, H04 vs setfit_mmpnet, uc_set; GA + Holm p)
                           + k5_test_ana_tablo.csv (uc_set ort5k); p_EB (iki yönlü) CSV'de 6 haneye yuvarlı olduğundan
                           M1 çıktısı sonuclar/makale/test_kosum.csv'den yeniden hesaplanır (önce makale_test_kosum.py koşmalı)
  * kümülatif GPU-sa     ← sonuclar/butce_sayaci.csv: satırlar `bitis`e göre sıralanır; kartın SON kuyruğunun bitişine
                           kadar (dahil) biten tüm satırların `sa` toplamı. Kart→kuyruk eşlemesi aşağıda KURAL olarak
                           (ad öneki) yazılıdır; sayı içermez. Ölçülmemiş K1/kurulum tahmini (≈1.0 sa, günlük) DAHİL DEĞİL.
Tutarlılık denetimi: günlük tablosundaki "Δ vs ebeveyn" (puan) ile leaderboard delta_ebeveyn×100 farkı ≤ 0.006 (assert).
Çıktı: sonuclar/makale/tur_delta.csv
Kullanım (DY kökü): PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/makale_tur_delta.py
"""
import csv, re, sys
from pathlib import Path

from scipy import stats

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
OUT = WS / "sonuclar" / "makale"

# Kart → kuyruk adı kuralı (yalnız önek/eşleme; sayı yok). Tur 0 = K3 replikasyon + OffE/TSAT baseline (TTC baseline hariç).
KUYRUK_KURALI = {
    "EB": lambda q: q.startswith("k3-") and q != "k3-baseline-ttc",
    "FT": lambda q: q.startswith("k3-") and q != "k3-baseline-ttc",
    "H01": lambda q: q.startswith("k4-t1-H01"),
    "H02": lambda q: q.startswith("k4-t1-H02"),
    "H03": lambda q: q.startswith("k4-t1-H03"),
    "H04": lambda q: q == "k4-t2-H04",  # determinizm tekrarı (k4-t2-H04-tekrar) kart koşumu değil; zaman sırasıyla kümülatife girer
    "H05a": lambda q: q.startswith("k4-t3-H05a"),
    "H06a": lambda q: q.startswith("k4-t3-H06a"),
    "K5-TTCval": lambda q: q in ("k3-baseline-ttc", "k5-ttc-H04"),
    "K5-test": lambda q: q.startswith("k5-test-"),
}


def karar_norm(k):
    k = (k or "").strip()
    for e in ("TUT", "ÖLDÜR", "İNCELE", "GENELLEŞTİ"):
        if k.startswith(e):
            return e
    return "KÖK/RAKİP"


def fnum(x):
    return None if x in (None, "") else float(x)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    # ---- günlük tur tablosu ----
    g = (WS / "gunluk" / "deney-gunlugu.md").read_text(encoding="utf-8").splitlines()
    i0 = g.index("## Tur tablosu")
    tablo = []
    for ln in g[i0 + 1:]:
        if ln.startswith("## "):
            break
        if ln.startswith("| ") and not ln.startswith("| Tur") and not ln.startswith("|---"):
            tablo.append([c.strip() for c in ln.strip().strip("|").split("|")])
    assert len(tablo) >= 8, len(tablo)
    # ---- leaderboard ----
    LB = list(csv.DictReader(open(WS / "sonuclar" / "leaderboard.csv", encoding="utf-8")))
    ana = {r["varyant"]: r for r in LB if r["duzey"] == "sistem_ana_metrik"}
    ttc = {r["sistem"]: r for r in LB if r["duzey"] == "sistem_ttc_val"}
    # ---- bütçe ----
    B = sorted(csv.DictReader(open(WS / "sonuclar" / "butce_sayaci.csv", encoding="utf-8")), key=lambda r: r["bitis"])

    def kumulatif(kart):
        sec = [r for r in B if KUYRUK_KURALI[kart](r["kalem"])]
        assert sec, f"{kart}: eşleşen kuyruk yok"
        son = max(sec, key=lambda r: r["bitis"])
        return son["kalem"], son["bitis"], round(sum(float(r["sa"]) for r in B if r["bitis"] <= son["bitis"]), 3)

    rows, denetim = [], []
    def ekle(tur, kart, varyant, ebeveyn, ort, std, d_eb, p_eb, d_kok, p_kok, karar_ham, kaynak, ga=None):
        q, b, kum = kumulatif(kart)
        rows.append(dict(tur=tur, kart=kart, varyant=varyant, ebeveyn=ebeveyn, ana_metrik_ort=ort, ana_metrik_std=std,
                         delta_ebeveyn_puan=None if d_eb is None else round(100 * d_eb, 3), p_ebeveyn=p_eb,
                         delta_EB_puan=None if d_kok is None else round(100 * d_kok, 3), p_EB=p_kok, ga95_puan=ga,
                         karar=karar_norm(karar_ham), karar_ham=karar_ham, son_kuyruk=q, son_bitis=b, kumulatif_gpu_sa=kum,
                         kaynak=kaynak))

    for t in tablo:
        tur, hip, ebv = t[0], t[2], t[3]
        if tur == "0":
            for kart, v in [("EB", "baseline_setfit_mmpnet"), ("FT", "baseline_ft_berturk")]:
                r = ana[v]
                ekle("0", kart, v, "", fnum(r["ort"]), fnum(r["std"]), None, None, fnum(r["delta_kok"]),
                     fnum(r["p_kok_iki"]), r["karar"], "gunluk tur tablosu (tur 0) + leaderboard.csv sistem_ana_metrik")
            continue
        if tur == "K5":
            r = ttc["H04"]
            ekle("K5", "K5-TTCval", r["varyant"] + "_ttc", r["ebeveyn"], fnum(r["ort"]), fnum(r["std"]), fnum(r["delta_ebeveyn"]),
                 fnum(r["p_eslesik"]), fnum(r["delta_ebeveyn"]), None, r["karar"],
                 "leaderboard.csv sistem_ttc_val (TTC val, 25 çift; p tek yönlü ön-kayıt madde 3)")
            K = [x for x in csv.DictReader(open(WS / "sonuclar" / "k5_test_karsilastirma.csv", encoding="utf-8"))
                 if x["olcu"] == "tam_test_f1" and x["karsilastirma"] == "H04 vs setfit_mmpnet" and x["kapsam"] == "uc_set"]
            assert len(K) == 1
            A = [x for x in csv.DictReader(open(WS / "sonuclar" / "k5_test_ana_tablo.csv", encoding="utf-8"))
                 if x["set"] == "uc_set" and x["yontem"] == "H04"]
            ga = [round(100 * float(z), 3) for z in K[0]["ci95"].strip("[]").split(",")]
            # p_iki_yonlu CSV'de 6 haneye yuvarlı (0.000000) → M1 çıktısından (test_kosum.csv) aynı tanımla yeniden hesap
            T = list(csv.DictReader(open(OUT / "test_kosum.csv", encoding="utf-8")))
            dd = {(x["set"], x["k"], x["seed"]): float(x["test_macro_f1"]) for x in T if x["yontem"] == "H04"}
            d_ = [dd[(x["set"], x["k"], x["seed"])] - float(x["test_macro_f1"]) for x in T if x["yontem"] == "setfit_mmpnet"]
            assert len(d_) == 75 and abs(sum(d_) / 75 - float(K[0]["delta"])) < 1e-6
            p_iki = float(stats.wilcoxon(d_, zero_method="wilcox").pvalue)
            ekle("K5", "K5-test", "test_H04_setfit_emrecan_h02sec", "setfit_mmpnet (test)", fnum(A[0]["test_f1_ort"]),
                 fnum(A[0]["test_f1_std"]), fnum(K[0]["delta"]), fnum(K[0]["p_holm"]), fnum(K[0]["delta"]), float(f"{p_iki:.3g}"),
                 "GENELLEŞTİ (K5 çıkışı A — GEÇTİ)", "k5_test_karsilastirma.csv tam_test_f1 uc_set (p_ebeveyn = Holm, CSV 6 hane) + k5_test_ana_tablo.csv; p_EB iki yönlü test_kosum.csv'den yeniden hesap",
                 ga=f"[{ga[0]}, {ga[1]}]")
            continue
        m = re.findall(r"`([^`]+)`", ebv)
        assert len(m) == 2, ebv
        v = m[1]; r = ana[v]
        d_g = re.search(r"\*\*([+−-][\d.]+)\*\*", t[6])
        d_gunluk = float(d_g.group(1).replace("−", "-"))
        fark = abs(d_gunluk - 100 * float(r["delta_ebeveyn"]))
        denetim.append((hip, d_gunluk, round(100 * float(r["delta_ebeveyn"]), 3), fark))
        assert fark <= 0.006, f"günlük–leaderboard Δ uyuşmazlığı {hip}: {d_gunluk} vs {r['delta_ebeveyn']}"
        ekle(tur, hip, v, m[0], fnum(r["ort"]), fnum(r["std"]), fnum(r["delta_ebeveyn"]), fnum(r["p_eslesik"]),
             fnum(r["delta_kok"]), fnum(r["p_kok_iki"]), r["karar"],
             "gunluk tur tablosu + leaderboard.csv sistem_ana_metrik (p_ebeveyn tek yönlü kart kuralı; p_EB iki yönlü)")
    p = OUT / "tur_delta.csv"
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"yazıldı {p.relative_to(WS)}: {len(rows)} satır")
    print("günlük↔leaderboard Δ denetimi (kart, günlük, leaderboard, |fark|):", denetim)
    olculen = round(sum(float(r["sa"]) for r in B), 3)
    print("butce_sayaci ölçülen toplam sa:", olculen, "| son satır kümülatif:", rows[-1]["kumulatif_gpu_sa"],
          "| not: günlükteki 'ölçülen 50.92' k3-baseline için duvar saatini (2.024) kullanır; CSV koşum toplamını (1.878)")


if __name__ == "__main__":
    main()
