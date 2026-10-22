# K4 kart kararı — H04 (`H04_setfit_emrecan_h02sec` vs `H02_setfit_mmpnet_kmeans`)

Eşleştirilmiş üçlü: 50/50

| ölçü | değer |
|---|---|
| ana metrik varyant (valfs, 2 set × 5 k eşit) | 0.5887 |
| ana metrik ebeveyn | 0.5697 |
| **Δ_ana** (ort d_i) | **+0.0189** (+1.89 puan) |
| d_i > 0 / < 0 / = 0 | 37 / 13 / 0 |
| Wilcoxon tek yönlü (greater, zero_method=wilcox) | W=936.0, **p=0.001714** |
| İKİNCİL — tam val makro-F1 Δ (karara girmez) | +0.0184 |
| İNCELE eşiği Δ_ana | +0.07 |
| hücre tavanı (5 seed ort. farkı ≤ +0.14) | OK (en büyük +0.079) |
| SOTA tavanı (OffE <0.80, TSAT <0.70) | OK |
| **KARAR** | **TUT** |

## Hücre tablosu (tanımlayıcı; hücre kararı YOK) — valfs makro-F1, n=5 ort

| set | k | ebeveyn | varyant | Δ | d>0 | tam-val Δ |
|---|---|---|---|---|---|---|
| offe | 2 | 0.588 | 0.476 | -0.111 | 1/5 | -0.160 |
| offe | 4 | 0.598 | 0.555 | -0.043 | 2/5 | -0.044 |
| offe | 8 | 0.609 | 0.660 | +0.051 | 5/5 | +0.064 |
| offe | 16 | 0.666 | 0.680 | +0.014 | 3/5 | +0.034 |
| offe | 32 | 0.664 | 0.744 | +0.079 | 5/5 | +0.068 |
| tsat | 2 | 0.425 | 0.467 | +0.042 | 4/5 | +0.044 |
| tsat | 4 | 0.478 | 0.510 | +0.032 | 4/5 | +0.040 |
| tsat | 8 | 0.518 | 0.560 | +0.042 | 4/5 | +0.043 |
| tsat | 16 | 0.565 | 0.626 | +0.061 | 5/5 | +0.070 |
| tsat | 32 | 0.586 | 0.609 | +0.023 | 4/5 | +0.024 |

Koşum id'leri: 20261001-232945_H04_setfit_emrecan_h02sec_offe_k2_s0, 20261001-233025_H04_setfit_emrecan_h02sec_tsat_k2_s0, 20261001-233048_H04_setfit_emrecan_h02sec_offe_k8_s0, 20261001-233200_H04_setfit_emrecan_h02sec_tsat_k8_s0, 20261001-233254_H04_setfit_emrecan_h02sec_offe_k2_s1, 20261001-233338_H04_setfit_emrecan_h02sec_tsat_k2_s1, 20261001-233406_H04_setfit_emrecan_h02sec_offe_k8_s1, 20261001-233518_H04_setfit_emrecan_h02sec_tsat_k8_s1, 20261001-233613_H04_setfit_emrecan_h02sec_offe_k4_s0, 20261001-233703_H04_setfit_emrecan_h02sec_tsat_k4_s0, 20261001-233742_H04_setfit_emrecan_h02sec_offe_k16_s0, 20261001-233931_H04_setfit_emrecan_h02sec_tsat_k16_s0, 20261001-234051_H04_setfit_emrecan_h02sec_offe_k32_s0, 20261001-234408_H04_setfit_emrecan_h02sec_tsat_k32_s0, 20261001-234701_H04_setfit_emrecan_h02sec_offe_k4_s1, 20261001-234753_H04_setfit_emrecan_h02sec_tsat_k4_s1, 20261001-234834_H04_setfit_emrecan_h02sec_offe_k16_s1, 20261001-235030_H04_setfit_emrecan_h02sec_tsat_k16_s1, 20261001-235209_H04_setfit_emrecan_h02sec_offe_k32_s1, 20261001-235601_H04_setfit_emrecan_h02sec_tsat_k32_s1, 20261001-235858_H04_setfit_emrecan_h02sec_offe_k2_s2, 20261001-235944_H04_setfit_emrecan_h02sec_tsat_k2_s2, 20261002-000027_H04_setfit_emrecan_h02sec_offe_k4_s2, 20261002-000143_H04_setfit_emrecan_h02sec_tsat_k4_s2, 20261002-000245_H04_setfit_emrecan_h02sec_offe_k8_s2, 20261002-000419_H04_setfit_emrecan_h02sec_tsat_k8_s2, 20261002-000532_H04_setfit_emrecan_h02sec_offe_k16_s2, 20261002-000722_H04_setfit_emrecan_h02sec_tsat_k16_s2, 20261002-000902_H04_setfit_emrecan_h02sec_offe_k32_s2, 20261002-001316_H04_setfit_emrecan_h02sec_tsat_k32_s2, 20261002-001600_H04_setfit_emrecan_h02sec_offe_k2_s3, 20261002-001653_H04_setfit_emrecan_h02sec_tsat_k2_s3, 20261002-001720_H04_setfit_emrecan_h02sec_offe_k4_s3, 20261002-001817_H04_setfit_emrecan_h02sec_tsat_k4_s3, 20261002-001853_H04_setfit_emrecan_h02sec_offe_k8_s3, 20261002-002006_H04_setfit_emrecan_h02sec_tsat_k8_s3, 20261002-002103_H04_setfit_emrecan_h02sec_offe_k16_s3, 20261002-002318_H04_setfit_emrecan_h02sec_tsat_k16_s3, 20261002-002453_H04_setfit_emrecan_h02sec_offe_k32_s3, 20261002-002902_H04_setfit_emrecan_h02sec_tsat_k32_s3, 20261002-003128_H04_setfit_emrecan_h02sec_offe_k2_s4, 20261002-003222_H04_setfit_emrecan_h02sec_tsat_k2_s4, 20261002-003252_H04_setfit_emrecan_h02sec_offe_k4_s4, 20261002-003356_H04_setfit_emrecan_h02sec_tsat_k4_s4, 20261002-003435_H04_setfit_emrecan_h02sec_offe_k8_s4, 20261002-003603_H04_setfit_emrecan_h02sec_tsat_k8_s4, 20261002-003700_H04_setfit_emrecan_h02sec_offe_k16_s4, 20261002-003857_H04_setfit_emrecan_h02sec_tsat_k16_s4, 20261002-004024_H04_setfit_emrecan_h02sec_offe_k32_s4, 20261002-004327_H04_setfit_emrecan_h02sec_tsat_k32_s4
