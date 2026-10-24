# K4 kart kararı — H07-K2 (`H07_setfit_emrecan_etksiz` vs `H07R_setfit_emrecan_etkrast`)

Eşleştirilmiş üçlü: 50/50

| ölçü | değer |
|---|---|
| ana metrik varyant (valfs, 2 set × 5 k eşit) | 0.4568 |
| ana metrik ebeveyn | 0.4217 |
| **Δ_ana** (ort d_i) | **+0.0351** (+3.51 puan) |
| d_i > 0 / < 0 / = 0 | 24 / 20 / 6 |
| Wilcoxon tek yönlü (greater, zero_method=wilcox) | W=626.0, **p=0.06316** |
| İKİNCİL — tam val makro-F1 Δ (karara girmez) | +0.0162 |
| İNCELE eşiği Δ_ana | +0.07 |
| hücre tavanı (5 seed ort. farkı ≤ +0.15) | OK (en büyük +0.122) |
| SOTA tavanı (OffE <0.80, TSAT <0.70) | OK |
| **KARAR** | **ÖLDÜR** |

## Hücre tablosu (tanımlayıcı; hücre kararı YOK) — valfs makro-F1, n=5 ort

| set | k | ebeveyn | varyant | Δ | d>0 | tam-val Δ |
|---|---|---|---|---|---|---|
| offe | 2 | 0.342 | 0.383 | +0.041 | 2/5 | +0.019 |
| offe | 4 | 0.359 | 0.438 | +0.079 | 2/5 | +0.012 |
| offe | 8 | 0.362 | 0.469 | +0.107 | 3/5 | +0.063 |
| offe | 16 | 0.405 | 0.414 | +0.009 | 2/5 | -0.006 |
| offe | 32 | 0.446 | 0.568 | +0.122 | 5/5 | +0.071 |
| tsat | 2 | 0.369 | 0.393 | +0.024 | 3/5 | +0.030 |
| tsat | 4 | 0.368 | 0.357 | -0.012 | 1/5 | -0.013 |
| tsat | 8 | 0.476 | 0.444 | -0.032 | 1/5 | -0.023 |
| tsat | 16 | 0.522 | 0.521 | -0.001 | 2/5 | -0.006 |
| tsat | 32 | 0.568 | 0.581 | +0.013 | 3/5 | +0.015 |

Koşum id'leri: 20261023-015813_H07_setfit_emrecan_etksiz_offe_k2_s0, 20261023-020011_H07_setfit_emrecan_etksiz_offe_k8_s0, 20261023-020249_H07_setfit_emrecan_etksiz_tsat_k2_s0, 20261023-020416_H07_setfit_emrecan_etksiz_tsat_k8_s0, 20261023-020606_H07_setfit_emrecan_etksiz_offe_k2_s1, 20261023-020753_H07_setfit_emrecan_etksiz_offe_k8_s1, 20261023-021057_H07_setfit_emrecan_etksiz_tsat_k2_s1, 20261023-021251_H07_setfit_emrecan_etksiz_tsat_k8_s1, 20261023-021640_H07_setfit_emrecan_etksiz_offe_k4_s0, 20261023-021815_H07_setfit_emrecan_etksiz_offe_k16_s0, 20261023-022212_H07_setfit_emrecan_etksiz_offe_k32_s0, 20261023-022837_H07_setfit_emrecan_etksiz_tsat_k4_s0, 20261023-022955_H07_setfit_emrecan_etksiz_tsat_k16_s0, 20261023-023255_H07_setfit_emrecan_etksiz_tsat_k32_s0, 20261023-023835_H07_setfit_emrecan_etksiz_offe_k4_s1, 20261023-024054_H07_setfit_emrecan_etksiz_offe_k16_s1, 20261023-024444_H07_setfit_emrecan_etksiz_offe_k32_s1, 20261023-025113_H07_setfit_emrecan_etksiz_tsat_k4_s1, 20261023-025326_H07_setfit_emrecan_etksiz_tsat_k16_s1, 20261023-025638_H07_setfit_emrecan_etksiz_tsat_k32_s1, 20261023-030222_H07_setfit_emrecan_etksiz_offe_k2_s2, 20261023-030439_H07_setfit_emrecan_etksiz_offe_k4_s2, 20261023-030550_H07_setfit_emrecan_etksiz_offe_k8_s2, 20261023-030811_H07_setfit_emrecan_etksiz_offe_k16_s2, 20261023-031209_H07_setfit_emrecan_etksiz_offe_k32_s2, 20261023-031849_H07_setfit_emrecan_etksiz_tsat_k2_s2, 20261023-031945_H07_setfit_emrecan_etksiz_tsat_k4_s2, 20261023-032138_H07_setfit_emrecan_etksiz_tsat_k8_s2, 20261023-032329_H07_setfit_emrecan_etksiz_tsat_k16_s2, 20261023-032633_H07_setfit_emrecan_etksiz_tsat_k32_s2, 20261023-033209_H07_setfit_emrecan_etksiz_offe_k2_s3, 20261023-033443_H07_setfit_emrecan_etksiz_offe_k4_s3, 20261023-033637_H07_setfit_emrecan_etksiz_offe_k8_s3, 20261023-033911_H07_setfit_emrecan_etksiz_offe_k16_s3, 20261023-034329_H07_setfit_emrecan_etksiz_offe_k32_s3, 20261023-035050_H07_setfit_emrecan_etksiz_tsat_k2_s3, 20261023-035146_H07_setfit_emrecan_etksiz_tsat_k4_s3, 20261023-035329_H07_setfit_emrecan_etksiz_tsat_k8_s3, 20261023-035516_H07_setfit_emrecan_etksiz_tsat_k16_s3, 20261023-035815_H07_setfit_emrecan_etksiz_tsat_k32_s3, 20261023-040354_H07_setfit_emrecan_etksiz_offe_k2_s4, 20261023-040527_H07_setfit_emrecan_etksiz_offe_k4_s4, 20261023-040720_H07_setfit_emrecan_etksiz_offe_k8_s4, 20261023-040956_H07_setfit_emrecan_etksiz_offe_k16_s4, 20261023-041436_H07_setfit_emrecan_etksiz_offe_k32_s4, 20261023-042159_H07_setfit_emrecan_etksiz_tsat_k2_s4, 20261023-042345_H07_setfit_emrecan_etksiz_tsat_k4_s4, 20261023-042502_H07_setfit_emrecan_etksiz_tsat_k8_s4, 20261023-042659_H07_setfit_emrecan_etksiz_tsat_k16_s4, 20261023-043011_H07_setfit_emrecan_etksiz_tsat_k32_s4
