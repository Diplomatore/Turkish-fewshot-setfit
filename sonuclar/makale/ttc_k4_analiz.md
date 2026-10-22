# TTC-3600 k=4: seed düzeyi fark ve geometri vekili analoğu

**ETİKET: AÇIKLAYICI — post-hoc, ÖN-KAYITSIZ.** Test'e yeni tahmin üretilmedi; mevcut `metrics_test.json` ve `preds` dosyaları ile yalnız train metninden hesaplanan önbellek gömmeleri okundu.

*Betik: `scripts/makale_ttc_k4.py` (makale için sonradan eklendi, 2026-10-04). Veri: `ttc_k4_analiz.csv`, `ttc_k4_analiz_ozet.json`.*
*Denetimler: val d'leri `karar-K5-ttc.md` koşum tablosuyla eşleşti (koşum adları ve d, 4 hane; 25/25). Test k-shot'u val k-shot'uyla aynı (50/50). Tüm k-shot id'leri önbellekte mevcut.*

## Hüküm ölçütü (sonuç görülmeden sabitlendi)
**AÇIKLAYICI DESTEK** için iki koşulun birlikte sağlanması gerekir: (a) Spearman(Δvekil havuz makro-F1, d_test) n=25'te ρ ≥ 0.4 ve p < 0.05; (b) k=4 hücresinin ortalama Δvekil değeri beş k içinde en küçük ya da ikinci en küçük. Biri sağlanmazsa sonuç **AÇIKLANAMAYAN BULGU** olur.

## 1. Seed düzeyi d = H04 − SetFit-mmpnet (puan)

| k | seed | d_test | d_val | Δvekil havuz-mF1 | Δvekil marj |
|---|---|---|---|---|---|
| 4 | 0 | +1.88 | +0.64 | +1.61 | +0.0389 |
| 4 | 1 | +1.49 | +2.16 | +3.86 | -0.0113 |
| 4 | 2 | +2.38 | -1.08 | +5.19 | -0.0312 |
| 4 | 3 | -3.03 | -0.82 | +0.55 | -0.0455 |
| 4 | 4 | -2.10 | +1.65 | +0.04 | -0.0459 |

| k | d_test ort ± sd (SE) | d_test>0 | d_val ort ± sd | d_val>0 | ρ(d_val, d_test) n=5 | test sd EB / H04 | vekil havuz-mF1 EB / H04 | Δvekil havuz-mF1 | Δvekil marj |
|---|---|---|---|---|---|---|---|---|---|
| 2 | +3.88 ± 10.50 (4.70) | 3/5 | +2.42 ± 10.58 | 2/5 | 0.90 | 9.89 / 2.18 | 0.658 / 0.720 | +6.14 | -0.0651 |
| 4 | +0.12 ± 2.50 (1.12) | 3/5 | +0.51 ± 1.44 | 3/5 | -0.30 | 2.24 / 1.86 | 0.762 / 0.785 | +2.25 | -0.0190 |
| 8 | +2.17 ± 1.39 (0.62) | 4/5 | +3.21 ± 2.24 | 5/5 | -0.20 | 0.61 / 0.91 | 0.821 / 0.851 | +2.96 | -0.0200 |
| 16 | +3.13 ± 1.50 (0.67) | 5/5 | +4.89 ± 2.37 | 5/5 | -0.10 | 1.56 / 0.52 | 0.848 / 0.885 | +3.73 | -0.0345 |
| 32 | +1.41 ± 1.50 (0.67) | 4/5 | +3.06 ± 1.25 | 5/5 | 0.50 | 1.73 / 0.60 | 0.869 / 0.902 | +3.34 | -0.0327 |

## 2. Vekil ilişkileri (Spearman)
- Δvekil havuz-mF1 ↔ d_test, n=25: ρ = 0.201 (p = 0.34). Δvekil marj ↔ d_test: ρ = 0.081 (p = 0.7).
- Δvekil havuz-mF1 ↔ d_val, n=25: ρ = -0.148 (p = 0.48).
- Yalnız k=4 (n=5): ρ = 0.800 (p = 0.1). Bu n ile güç yok; yalnız bilgi amaçlı.
- d_val ↔ d_test, n=25: ρ = 0.527 (p = 0.0068).
- Hücre ortalaması Δvekil havuz-mF1, küçükten büyüğe k sırası: [4, 8, 32, 16, 2]. k=4 bu sırada 1. konumda.

## Hüküm: **AÇIKLANAMAYAN BULGU**
- Koşul (a) sağlanmadı; koşul (b) sağlandı.
- Not: k=4 hücresi hücre düzeyinde en küçük Δvekil'e sahip, yani yön tutarlı. Ancak seed düzeyinde vekil farkı d'yi sıralamıyor. Beş hücrelik bir sıralama tek başına kanıt sayılmaz (ölçüt (a) bu yüzden zorunlu tutuldu).
- k=4'te test farkı +0.12 puan (SE 1.12; 3/5 seed pozitif). Val farkı +0.51 puan (3/5). İkisi de seed gürültüsü içinde ve yönleri seed düzeyinde tutarlı değil (ρ(d_val, d_test) = -0.30, n=5).
- Makaleye dil önerisi: "TTC-3600'de k=4'te kazanç gözlenmedi (test +0,1–0,2 puan, seed gürültüsü içinde). Eğitim öncesi geometri vekili bu boşluğu açıklamıyor. Bulgu açıklanamayan bulgu olarak raporlanır." Tavan açıklaması da desteklenmiyor: TTC k=4 ≈ 88 puan ve tavan değil (manifest boşluk f).
- Sınır: n=5 seed. Ek seed testte koşulamaz (test-bir-kez ön-kaydı); ek val seed'i post-hoc olur ve önerilmedi.
