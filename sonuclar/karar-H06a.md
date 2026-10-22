# K4 kart kararı — H06a (`H06a_setfit_emrecan_emsec` vs `H04_setfit_emrecan_h02sec`)

Eşleştirilmiş üçlü: 50/50

| ölçü | değer |
|---|---|
| ana metrik varyant (valfs, 2 set × 5 k eşit) | 0.6061 |
| ana metrik ebeveyn | 0.5887 |
| **Δ_ana** (ort d_i) | **+0.0174** (+1.74 puan) |
| d_i > 0 / < 0 / = 0 | 31 / 19 / 0 |
| Wilcoxon tek yönlü (greater, zero_method=wilcox) | W=820.0, **p=0.03943** |
| İKİNCİL — tam val makro-F1 Δ (karara girmez) | +0.0084 |
| İNCELE eşiği Δ_ana | +0.05 |
| hücre tavanı (5 seed ort. farkı ≤ +0.1) | İHLAL ['offe k=2 Δ=+0.114'] (en büyük +0.114) |
| SOTA tavanı (OffE <0.80, TSAT <0.70) | OK |
| **KARAR** | **İNCELE (hücre tavanı +0.1: ['offe k=2 Δ=+0.114'])** |

## Hücre tablosu (tanımlayıcı; hücre kararı YOK) — valfs makro-F1, n=5 ort

| set | k | ebeveyn | varyant | Δ | d>0 | tam-val Δ |
|---|---|---|---|---|---|---|
| offe | 2 | 0.476 | 0.590 | +0.114 | 4/5 | +0.146 |
| offe | 4 | 0.555 | 0.566 | +0.010 | 3/5 | -0.017 |
| offe | 8 | 0.660 | 0.679 | +0.019 | 3/5 | -0.043 |
| offe | 16 | 0.680 | 0.705 | +0.026 | 4/5 | +0.024 |
| offe | 32 | 0.744 | 0.758 | +0.014 | 3/5 | +0.003 |
| tsat | 2 | 0.467 | 0.496 | +0.029 | 3/5 | +0.002 |
| tsat | 4 | 0.510 | 0.533 | +0.024 | 4/5 | +0.021 |
| tsat | 8 | 0.560 | 0.529 | -0.030 | 2/5 | -0.026 |
| tsat | 16 | 0.626 | 0.580 | -0.046 | 0/5 | -0.036 |
| tsat | 32 | 0.609 | 0.624 | +0.015 | 5/5 | +0.010 |

Koşum id'leri: 20261002-021727_H06a_setfit_emrecan_emsec_offe_k2_s0, 20261002-021815_H06a_setfit_emrecan_emsec_tsat_k2_s0, 20261002-021843_H06a_setfit_emrecan_emsec_offe_k8_s0, 20261002-022010_H06a_setfit_emrecan_emsec_tsat_k8_s0, 20261002-022114_H06a_setfit_emrecan_emsec_offe_k2_s1, 20261002-022207_H06a_setfit_emrecan_emsec_tsat_k2_s1, 20261002-022242_H06a_setfit_emrecan_emsec_offe_k8_s1, 20261002-022359_H06a_setfit_emrecan_emsec_tsat_k8_s1, 20261002-022604_H06a_setfit_emrecan_emsec_offe_k4_s0, 20261002-022652_H06a_setfit_emrecan_emsec_tsat_k4_s0, 20261002-022730_H06a_setfit_emrecan_emsec_offe_k16_s0, 20261002-022931_H06a_setfit_emrecan_emsec_tsat_k16_s0, 20261002-023104_H06a_setfit_emrecan_emsec_offe_k32_s0, 20261002-023428_H06a_setfit_emrecan_emsec_tsat_k32_s0, 20261002-023727_H06a_setfit_emrecan_emsec_offe_k4_s1, 20261002-023824_H06a_setfit_emrecan_emsec_tsat_k4_s1, 20261002-023905_H06a_setfit_emrecan_emsec_offe_k16_s1, 20261002-024127_H06a_setfit_emrecan_emsec_tsat_k16_s1, 20261002-024309_H06a_setfit_emrecan_emsec_offe_k32_s1, 20261002-024644_H06a_setfit_emrecan_emsec_tsat_k32_s1, 20261002-024928_H06a_setfit_emrecan_emsec_offe_k2_s2, 20261002-025020_H06a_setfit_emrecan_emsec_tsat_k2_s2, 20261002-025053_H06a_setfit_emrecan_emsec_offe_k4_s2, 20261002-025150_H06a_setfit_emrecan_emsec_tsat_k4_s2, 20261002-025231_H06a_setfit_emrecan_emsec_offe_k8_s2, 20261002-025340_H06a_setfit_emrecan_emsec_tsat_k8_s2, 20261002-025440_H06a_setfit_emrecan_emsec_offe_k16_s2, 20261002-025639_H06a_setfit_emrecan_emsec_tsat_k16_s2, 20261002-025805_H06a_setfit_emrecan_emsec_offe_k32_s2, 20261002-030139_H06a_setfit_emrecan_emsec_tsat_k32_s2, 20261002-030428_H06a_setfit_emrecan_emsec_offe_k2_s3, 20261002-030516_H06a_setfit_emrecan_emsec_tsat_k2_s3, 20261002-030546_H06a_setfit_emrecan_emsec_offe_k4_s3, 20261002-030640_H06a_setfit_emrecan_emsec_tsat_k4_s3, 20261002-030720_H06a_setfit_emrecan_emsec_offe_k8_s3, 20261002-030841_H06a_setfit_emrecan_emsec_tsat_k8_s3, 20261002-030941_H06a_setfit_emrecan_emsec_offe_k16_s3, 20261002-031159_H06a_setfit_emrecan_emsec_tsat_k16_s3, 20261002-031333_H06a_setfit_emrecan_emsec_offe_k32_s3, 20261002-031713_H06a_setfit_emrecan_emsec_tsat_k32_s3, 20261002-032004_H06a_setfit_emrecan_emsec_offe_k2_s4, 20261002-032051_H06a_setfit_emrecan_emsec_tsat_k2_s4, 20261002-032120_H06a_setfit_emrecan_emsec_offe_k4_s4, 20261002-032219_H06a_setfit_emrecan_emsec_tsat_k4_s4, 20261002-032257_H06a_setfit_emrecan_emsec_offe_k8_s4, 20261002-032423_H06a_setfit_emrecan_emsec_tsat_k8_s4, 20261002-032518_H06a_setfit_emrecan_emsec_offe_k16_s4, 20261002-032725_H06a_setfit_emrecan_emsec_tsat_k16_s4, 20261002-032857_H06a_setfit_emrecan_emsec_offe_k32_s4, 20261002-033247_H06a_setfit_emrecan_emsec_tsat_k32_s4
