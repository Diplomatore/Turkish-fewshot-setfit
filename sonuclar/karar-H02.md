# K4 kart kararı — H02 (`H02_setfit_mmpnet_kmeans` vs `baseline_setfit_mmpnet`)

Eşleştirilmiş üçlü: 50/50

| ölçü | değer |
|---|---|
| ana metrik varyant (valfs, 2 set × 5 k eşit) | 0.5697 |
| ana metrik ebeveyn | 0.5290 |
| **Δ_ana** (ort d_i) | **+0.0408** (+4.08 puan) |
| d_i > 0 / < 0 / = 0 | 35 / 15 / 0 |
| Wilcoxon tek yönlü (greater, zero_method=wilcox) | W=998.0, **p=0.0001689** |
| İKİNCİL — tam val makro-F1 Δ (karara girmez) | +0.0444 |
| İNCELE eşiği Δ_ana | +0.07 |
| hücre tavanı (5 seed ort. farkı ≤ +0.14) | OK (en büyük +0.118) |
| SOTA tavanı (OffE <0.80, TSAT <0.70) | OK |
| **KARAR** | **TUT** |

## Hücre tablosu (tanımlayıcı; hücre kararı YOK) — valfs makro-F1, n=5 ort

| set | k | ebeveyn | varyant | Δ | d>0 | tam-val Δ |
|---|---|---|---|---|---|---|
| offe | 2 | 0.470 | 0.588 | +0.118 | 3/5 | +0.107 |
| offe | 4 | 0.569 | 0.598 | +0.029 | 3/5 | +0.036 |
| offe | 8 | 0.627 | 0.609 | -0.018 | 1/5 | +0.035 |
| offe | 16 | 0.625 | 0.666 | +0.041 | 4/5 | +0.040 |
| offe | 32 | 0.650 | 0.664 | +0.015 | 4/5 | +0.040 |
| tsat | 2 | 0.378 | 0.425 | +0.047 | 4/5 | +0.037 |
| tsat | 4 | 0.408 | 0.478 | +0.070 | 4/5 | +0.049 |
| tsat | 8 | 0.495 | 0.518 | +0.023 | 2/5 | +0.027 |
| tsat | 16 | 0.524 | 0.565 | +0.042 | 5/5 | +0.035 |
| tsat | 32 | 0.545 | 0.586 | +0.041 | 5/5 | +0.038 |

Koşum id'leri: 20261001-193528_H02_setfit_mmpnet_kmeans_offe_k2_s0, 20261001-193612_H02_setfit_mmpnet_kmeans_tsat_k2_s0, 20261001-193636_H02_setfit_mmpnet_kmeans_offe_k8_s0, 20261001-193756_H02_setfit_mmpnet_kmeans_tsat_k8_s0, 20261001-193855_H02_setfit_mmpnet_kmeans_offe_k2_s1, 20261001-193941_H02_setfit_mmpnet_kmeans_tsat_k2_s1, 20261001-194008_H02_setfit_mmpnet_kmeans_offe_k8_s1, 20261001-194130_H02_setfit_mmpnet_kmeans_tsat_k8_s1, 20261001-194228_H02_setfit_mmpnet_kmeans_offe_k4_s0, 20261001-194320_H02_setfit_mmpnet_kmeans_tsat_k4_s0, 20261001-194359_H02_setfit_mmpnet_kmeans_offe_k16_s0, 20261001-194608_H02_setfit_mmpnet_kmeans_tsat_k16_s0, 20261001-194735_H02_setfit_mmpnet_kmeans_offe_k32_s0, 20261001-195134_H02_setfit_mmpnet_kmeans_tsat_k32_s0, 20261001-195438_H02_setfit_mmpnet_kmeans_offe_k4_s1, 20261001-195535_H02_setfit_mmpnet_kmeans_tsat_k4_s1, 20261001-195615_H02_setfit_mmpnet_kmeans_offe_k16_s1, 20261001-195830_H02_setfit_mmpnet_kmeans_tsat_k16_s1, 20261001-200016_H02_setfit_mmpnet_kmeans_offe_k32_s1, 20261001-200440_H02_setfit_mmpnet_kmeans_tsat_k32_s1, 20261001-200809_H02_setfit_mmpnet_kmeans_offe_k2_s2, 20261001-200855_H02_setfit_mmpnet_kmeans_tsat_k2_s2, 20261001-200923_H02_setfit_mmpnet_kmeans_offe_k4_s2, 20261001-201023_H02_setfit_mmpnet_kmeans_tsat_k4_s2, 20261001-201104_H02_setfit_mmpnet_kmeans_offe_k8_s2, 20261001-201219_H02_setfit_mmpnet_kmeans_tsat_k8_s2, 20261001-201323_H02_setfit_mmpnet_kmeans_offe_k16_s2, 20261001-201528_H02_setfit_mmpnet_kmeans_tsat_k16_s2, 20261001-201713_H02_setfit_mmpnet_kmeans_offe_k32_s2, 20261001-202206_H02_setfit_mmpnet_kmeans_tsat_k32_s2, 20261001-202607_H02_setfit_mmpnet_kmeans_offe_k2_s3, 20261001-202701_H02_setfit_mmpnet_kmeans_tsat_k2_s3, 20261001-202738_H02_setfit_mmpnet_kmeans_offe_k4_s3, 20261001-202844_H02_setfit_mmpnet_kmeans_tsat_k4_s3, 20261001-202929_H02_setfit_mmpnet_kmeans_offe_k8_s3, 20261001-203056_H02_setfit_mmpnet_kmeans_tsat_k8_s3, 20261001-203200_H02_setfit_mmpnet_kmeans_offe_k16_s3, 20261001-203443_H02_setfit_mmpnet_kmeans_tsat_k16_s3, 20261001-203628_H02_setfit_mmpnet_kmeans_offe_k32_s3, 20261001-204115_H02_setfit_mmpnet_kmeans_tsat_k32_s3, 20261001-204423_H02_setfit_mmpnet_kmeans_offe_k2_s4, 20261001-204519_H02_setfit_mmpnet_kmeans_tsat_k2_s4, 20261001-204552_H02_setfit_mmpnet_kmeans_offe_k4_s4, 20261001-204702_H02_setfit_mmpnet_kmeans_tsat_k4_s4, 20261001-204744_H02_setfit_mmpnet_kmeans_offe_k8_s4, 20261001-204924_H02_setfit_mmpnet_kmeans_tsat_k8_s4, 20261001-205026_H02_setfit_mmpnet_kmeans_offe_k16_s4, 20261001-205250_H02_setfit_mmpnet_kmeans_tsat_k16_s4, 20261001-205432_H02_setfit_mmpnet_kmeans_offe_k32_s4, 20261001-205822_H02_setfit_mmpnet_kmeans_tsat_k32_s4
