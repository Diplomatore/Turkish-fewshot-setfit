# Leaderboard — TEST (K5; kilit 2026-10-03 03:06'da BİR KEZ açıldı)

*Kaynak: `sonuclar/k5_test_ana_tablo.csv` ve `k5_test_karsilastirma.csv` (`scripts/k5_test_tablo.py` sha 874b4b5a…; `karar.md` sha 935bcd4c…). Bu dosya yeniden hesap yapmaz, yalnız yeniden biçimlendirir (`scripts/k5_ablasyon_leaderboard.py`). Test koşumları `test_` önekli 225 koşumdur; her biri karşılığı val koşumunu bit-bit üretti (225/225 `val_bitbit=1`). Testte YALNIZ üç yöntem var (kök SetFit-mmpnet, FT-BERTurk, H04); ablasyon bileşenleri (H01, H02) ve H05a/H06a testte koşulmadı.*

## 1. Test makro-F1 (×100), ort ± std, n = 5 seed (5k ort. ve 3 set: n = 25 / 75 koşum; std seed-düzeyi ortalamanın std'si)

| Set | Yöntem | k=2 | k=4 | k=8 | k=16 | k=32 | 5k ort. | çöküş (/25) | ECE 5k |
|---|---|---|---|---|---|---|---|---|---|
| OffensEval-TR | SetFit-mmpnet (kök baseline) | 42.4 ± 16.1 | 51.4 ± 5.3 | 53.0 ± 6.3 | 56.6 ± 5.0 | 56.9 ± 3.0 | **52.1 ± 5.9** | 1 | 0.204 |
| OffensEval-TR | FT-BERTurk (rakip) | 42.9 ± 7.6 | 42.9 ± 10.1 | 50.3 ± 7.3 | 49.1 ± 6.0 | 58.4 ± 4.5 | **48.7 ± 4.9** | 0 | 0.415 |
| OffensEval-TR | H04 (nihai) | 36.9 ± 14.0 | 51.3 ± 6.8 | 63.8 ± 5.7 | 64.9 ± 6.6 | 69.0 ± 3.2 | **57.2 ± 3.4** | 2 | 0.195 |
| TSATweets | SetFit-mmpnet (kök baseline) | 37.3 ± 7.8 | 38.8 ± 6.1 | 46.9 ± 3.4 | 47.3 ± 2.9 | 50.2 ± 2.6 | **44.1 ± 3.4** | 0 | 0.215 |
| TSATweets | FT-BERTurk (rakip) | 31.6 ± 4.0 | 33.4 ± 4.3 | 40.8 ± 2.9 | 46.0 ± 3.2 | 52.3 ± 2.3 | **40.8 ± 2.2** | 0 | 0.432 |
| TSATweets | H04 (nihai) | 42.2 ± 4.3 | 48.7 ± 4.3 | 51.9 ± 1.2 | 52.7 ± 1.1 | 53.1 ± 1.7 | **49.7 ± 1.1** | 0 | 0.262 |
| TTC-3600 | SetFit-mmpnet (kök baseline) | 75.5 ± 9.9 | 87.9 ± 2.2 | 91.3 ± 0.6 | 92.3 ± 1.6 | 94.0 ± 1.7 | **88.2 ± 2.4** | 0 | 0.116 |
| TTC-3600 | FT-BERTurk (rakip) | 46.4 ± 15.2 | 72.4 ± 17.4 | 88.7 ± 3.7 | 93.6 ± 0.9 | 94.9 ± 0.7 | **79.2 ± 6.3** | 0 | 0.076 |
| TTC-3600 | H04 (nihai) | 79.4 ± 2.2 | 88.1 ± 1.9 | 93.5 ± 0.9 | 95.5 ± 0.5 | 95.4 ± 0.6 | **90.4 ± 0.3** | 0 | 0.088 |
| **3 set** | SetFit-mmpnet (kök baseline) |  |  |  |  |  | **61.5 ± 1.6** | 1 | 0.178 |
| **3 set** | FT-BERTurk (rakip) |  |  |  |  |  | **56.3 ± 1.9** | 0 | 0.308 |
| **3 set** | H04 (nihai) |  |  |  |  |  | **65.8 ± 1.3** | 2 | 0.182 |

## 2. Eşleştirilmiş karşılaştırmalar (tanımlayıcı; karar val'de verildi)

d = H04 − rakip, (k, seed) çiftleri; tek yönlü Wilcoxon; Holm 8 testlik aile (2 karşılaştırma × 4 kapsam); %95 GA eşleştirilmiş bootstrap (B=10.000).

| ölçü | karşılaştırma | kapsam | n | Δ (puan) | %95 GA | d>0/d<0 | p (tek y.) | p Holm | p iki y. |
|---|---|---|---|---|---|---|---|---|---|
| tam test | H04 vs setfit_mmpnet | offe | 25 | +5.12 | [+0.48, +9.32] | 17/8 | 0.0068 | 0.0068 | 0.0136 |
| tam test | H04 vs setfit_mmpnet | tsat | 25 | +5.64 | [+3.61, +8.01] | 22/3 | 1e-06 | 6e-06 | 3e-06 |
| tam test | H04 vs setfit_mmpnet | ttc | 25 | +2.14 | [+0.58, +4.17] | 19/6 | 0.0023 | 0.0046 | 0.0046 |
| tam test | H04 vs setfit_mmpnet | uc_set | 75 | +4.30 | [+2.48, +6.00] | 58/17 | 0 | 2e-06 | 0 |
| tam test | H04 vs ft_berturk | offe | 25 | +8.46 | [+3.05, +13.58] | 21/4 | 0.0014 | 0.0042 | 0.0028 |
| tam test | H04 vs ft_berturk | tsat | 25 | +8.90 | [+6.25, +11.56] | 24/1 | 1e-06 | 4e-06 | 1e-06 |
| tam test | H04 vs ft_berturk | ttc | 25 | +11.15 | [+5.62, +17.65] | 23/2 | 2e-06 | 7e-06 | 3e-06 |
| tam test | H04 vs ft_berturk | uc_set | 75 | +9.50 | [+6.71, +12.47] | 68/7 | 0 | 0 | 0 |
| yakın kopyalar çıkarılmış | H04 vs setfit_mmpnet | offe | 25 | +5.09 | [+0.46, +9.28] | 17/8 | 0.0080 | 0.0160 | 0.0160 |
| yakın kopyalar çıkarılmış | H04 vs setfit_mmpnet | tsat | 25 | +5.63 | [+3.60, +7.96] | 22/3 | 2e-06 | 9e-06 | 3e-06 |
| yakın kopyalar çıkarılmış | H04 vs setfit_mmpnet | ttc | 25 | +1.63 | [+0.02, +3.58] | 18/7 | 0.0334 | 0.0334 | 0.0667 |
| yakın kopyalar çıkarılmış | H04 vs setfit_mmpnet | uc_set | 75 | +4.12 | [+2.30, +5.81] | 57/18 | 1e-06 | 9e-06 | 3e-06 |
| yakın kopyalar çıkarılmış | H04 vs ft_berturk | offe | 25 | +8.39 | [+3.00, +13.54] | 21/4 | 0.0014 | 0.0042 | 0.0028 |
| yakın kopyalar çıkarılmış | H04 vs ft_berturk | tsat | 25 | +8.95 | [+6.33, +11.56] | 24/1 | 1e-06 | 5e-06 | 1e-06 |
| yakın kopyalar çıkarılmış | H04 vs ft_berturk | ttc | 25 | +10.70 | [+5.41, +16.96] | 23/2 | 3e-06 | 1e-05 | 5e-06 |
| yakın kopyalar çıkarılmış | H04 vs ft_berturk | uc_set | 75 | +9.35 | [+6.63, +12.23] | 68/7 | 0 | 0 | 0 |

n<3 hücre yok (tüm hücreler n = 5). Test sonucuna göre hiçbir seçim/ayar/kapsam değişikliği yapılmadı (ön-kayıt madde 4).
