# K4 kart kararı — H01 (`H01_setfit_emrecan` vs `baseline_setfit_mmpnet`)

Eşleştirilmiş üçlü: 50/50

| ölçü | değer |
|---|---|
| ana metrik varyant (valfs, 2 set × 5 k eşit) | 0.5670 |
| ana metrik ebeveyn | 0.5290 |
| **Δ_ana** (ort d_i) | **+0.0380** (+3.80 puan) |
| d_i > 0 / < 0 / = 0 | 38 / 12 / 0 |
| Wilcoxon tek yönlü (greater, zero_method=wilcox) | W=982.0, **p=0.0003229** |
| İKİNCİL — tam val makro-F1 Δ (karara girmez) | +0.0280 |
| İNCELE eşiği Δ_ana | +0.1 |
| hücre tavanı (5 seed ort. farkı ≤ +0.2) | OK (en büyük +0.088) |
| SOTA tavanı (OffE <0.80, TSAT <0.70) | OK |
| **KARAR** | **TUT** |

## Hücre tablosu (tanımlayıcı; hücre kararı YOK) — valfs makro-F1, n=5 ort

| set | k | ebeveyn | varyant | Δ | d>0 | tam-val Δ |
|---|---|---|---|---|---|---|
| offe | 2 | 0.470 | 0.558 | +0.088 | 3/5 | +0.027 |
| offe | 4 | 0.569 | 0.576 | +0.007 | 2/5 | -0.034 |
| offe | 8 | 0.627 | 0.639 | +0.012 | 4/5 | +0.007 |
| offe | 16 | 0.625 | 0.641 | +0.016 | 4/5 | +0.017 |
| offe | 32 | 0.650 | 0.708 | +0.059 | 5/5 | +0.065 |
| tsat | 2 | 0.378 | 0.406 | +0.028 | 2/5 | +0.031 |
| tsat | 4 | 0.408 | 0.473 | +0.065 | 4/5 | +0.060 |
| tsat | 8 | 0.495 | 0.530 | +0.035 | 4/5 | +0.032 |
| tsat | 16 | 0.524 | 0.556 | +0.032 | 5/5 | +0.037 |
| tsat | 32 | 0.545 | 0.584 | +0.038 | 5/5 | +0.037 |

Koşum id'leri: 20261001-181355_H01_setfit_emrecan_offe_k2_s0, 20261001-181442_H01_setfit_emrecan_tsat_k2_s0, 20261001-181515_H01_setfit_emrecan_offe_k8_s0, 20261001-181633_H01_setfit_emrecan_tsat_k8_s0, 20261001-181730_H01_setfit_emrecan_offe_k2_s1, 20261001-181815_H01_setfit_emrecan_tsat_k2_s1, 20261001-181843_H01_setfit_emrecan_offe_k8_s1, 20261001-182002_H01_setfit_emrecan_tsat_k8_s1, 20261001-182101_H01_setfit_emrecan_offe_k4_s0, 20261001-182206_H01_setfit_emrecan_tsat_k4_s0, 20261001-182244_H01_setfit_emrecan_offe_k16_s0, 20261001-182443_H01_setfit_emrecan_tsat_k16_s0, 20261001-182618_H01_setfit_emrecan_offe_k32_s0, 20261001-182943_H01_setfit_emrecan_tsat_k32_s0, 20261001-183247_H01_setfit_emrecan_offe_k4_s1, 20261001-183350_H01_setfit_emrecan_tsat_k4_s1, 20261001-183423_H01_setfit_emrecan_offe_k16_s1, 20261001-183621_H01_setfit_emrecan_tsat_k16_s1, 20261001-183751_H01_setfit_emrecan_offe_k32_s1, 20261001-184143_H01_setfit_emrecan_tsat_k32_s1, 20261001-184437_H01_setfit_emrecan_offe_k2_s2, 20261001-184527_H01_setfit_emrecan_tsat_k2_s2, 20261001-184552_H01_setfit_emrecan_offe_k4_s2, 20261001-184643_H01_setfit_emrecan_tsat_k4_s2, 20261001-184719_H01_setfit_emrecan_offe_k8_s2, 20261001-184841_H01_setfit_emrecan_tsat_k8_s2, 20261001-184936_H01_setfit_emrecan_offe_k16_s2, 20261001-185145_H01_setfit_emrecan_tsat_k16_s2, 20261001-185321_H01_setfit_emrecan_offe_k32_s2, 20261001-185659_H01_setfit_emrecan_tsat_k32_s2, 20261001-190014_H01_setfit_emrecan_offe_k2_s3, 20261001-190057_H01_setfit_emrecan_tsat_k2_s3, 20261001-190123_H01_setfit_emrecan_offe_k4_s3, 20261001-190221_H01_setfit_emrecan_tsat_k4_s3, 20261001-190258_H01_setfit_emrecan_offe_k8_s3, 20261001-190412_H01_setfit_emrecan_tsat_k8_s3, 20261001-190508_H01_setfit_emrecan_offe_k16_s3, 20261001-190708_H01_setfit_emrecan_tsat_k16_s3, 20261001-190838_H01_setfit_emrecan_offe_k32_s3, 20261001-191233_H01_setfit_emrecan_tsat_k32_s3, 20261001-191509_H01_setfit_emrecan_offe_k2_s4, 20261001-191559_H01_setfit_emrecan_tsat_k2_s4, 20261001-191625_H01_setfit_emrecan_offe_k4_s4, 20261001-191726_H01_setfit_emrecan_tsat_k4_s4, 20261001-191803_H01_setfit_emrecan_offe_k8_s4, 20261001-191936_H01_setfit_emrecan_tsat_k8_s4, 20261001-192032_H01_setfit_emrecan_offe_k16_s4, 20261001-192253_H01_setfit_emrecan_tsat_k16_s4, 20261001-192423_H01_setfit_emrecan_offe_k32_s4, 20261001-192820_H01_setfit_emrecan_tsat_k32_s4
