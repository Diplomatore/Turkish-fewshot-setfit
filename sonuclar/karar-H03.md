# K4 kart kararı — H03 (`H03_setfit_mmpnet_metasil` vs `baseline_setfit_mmpnet`)

Eşleştirilmiş üçlü: 50/50

| ölçü | değer |
|---|---|
| ana metrik varyant (valfs, 2 set × 5 k eşit) | 0.5255 |
| ana metrik ebeveyn | 0.5290 |
| **Δ_ana** (ort d_i) | **-0.0035** (-0.35 puan) |
| d_i > 0 / < 0 / = 0 | 24 / 26 / 0 |
| Wilcoxon tek yönlü (greater, zero_method=wilcox) | W=573.0, **p=0.7332** |
| İKİNCİL — tam val makro-F1 Δ (karara girmez) | +0.0000 |
| İNCELE eşiği Δ_ana | +0.05 |
| hücre tavanı (5 seed ort. farkı ≤ +0.1) | OK (en büyük +0.027) |
| SOTA tavanı (OffE <0.80, TSAT <0.70) | OK |
| **KARAR** | **ÖLDÜR** |

## Hücre tablosu (tanımlayıcı; hücre kararı YOK) — valfs makro-F1, n=5 ort

| set | k | ebeveyn | varyant | Δ | d>0 | tam-val Δ |
|---|---|---|---|---|---|---|
| offe | 2 | 0.470 | 0.463 | -0.006 | 2/5 | -0.016 |
| offe | 4 | 0.569 | 0.548 | -0.021 | 1/5 | +0.005 |
| offe | 8 | 0.627 | 0.610 | -0.017 | 1/5 | -0.007 |
| offe | 16 | 0.625 | 0.630 | +0.005 | 3/5 | +0.007 |
| offe | 32 | 0.650 | 0.653 | +0.003 | 4/5 | +0.006 |
| tsat | 2 | 0.378 | 0.343 | -0.035 | 2/5 | -0.029 |
| tsat | 4 | 0.408 | 0.417 | +0.009 | 3/5 | +0.006 |
| tsat | 8 | 0.495 | 0.495 | +0.000 | 2/5 | +0.000 |
| tsat | 16 | 0.524 | 0.523 | -0.001 | 3/5 | +0.009 |
| tsat | 32 | 0.545 | 0.572 | +0.027 | 3/5 | +0.021 |

Koşum id'leri: 20261001-210504_H03_setfit_mmpnet_metasil_offe_k2_s0, 20261001-210556_H03_setfit_mmpnet_metasil_tsat_k2_s0, 20261001-210628_H03_setfit_mmpnet_metasil_offe_k8_s0, 20261001-210753_H03_setfit_mmpnet_metasil_tsat_k8_s0, 20261001-210853_H03_setfit_mmpnet_metasil_offe_k2_s1, 20261001-210940_H03_setfit_mmpnet_metasil_tsat_k2_s1, 20261001-211027_H03_setfit_mmpnet_metasil_offe_k8_s1, 20261001-211203_H03_setfit_mmpnet_metasil_tsat_k8_s1, 20261001-211327_H03_setfit_mmpnet_metasil_offe_k4_s0, 20261001-211455_H03_setfit_mmpnet_metasil_tsat_k4_s0, 20261001-211556_H03_setfit_mmpnet_metasil_offe_k16_s0, 20261001-211812_H03_setfit_mmpnet_metasil_tsat_k16_s0, 20261001-212001_H03_setfit_mmpnet_metasil_offe_k32_s0, 20261001-212358_H03_setfit_mmpnet_metasil_tsat_k32_s0, 20261001-212720_H03_setfit_mmpnet_metasil_offe_k4_s1, 20261001-212816_H03_setfit_mmpnet_metasil_tsat_k4_s1, 20261001-212852_H03_setfit_mmpnet_metasil_offe_k16_s1, 20261001-213050_H03_setfit_mmpnet_metasil_tsat_k16_s1, 20261001-213230_H03_setfit_mmpnet_metasil_offe_k32_s1, 20261001-213657_H03_setfit_mmpnet_metasil_tsat_k32_s1, 20261001-214014_H03_setfit_mmpnet_metasil_offe_k2_s2, 20261001-214101_H03_setfit_mmpnet_metasil_tsat_k2_s2, 20261001-214129_H03_setfit_mmpnet_metasil_offe_k4_s2, 20261001-214223_H03_setfit_mmpnet_metasil_tsat_k4_s2, 20261001-214259_H03_setfit_mmpnet_metasil_offe_k8_s2, 20261001-214420_H03_setfit_mmpnet_metasil_tsat_k8_s2, 20261001-214517_H03_setfit_mmpnet_metasil_offe_k16_s2, 20261001-214741_H03_setfit_mmpnet_metasil_tsat_k16_s2, 20261001-214921_H03_setfit_mmpnet_metasil_offe_k32_s2, 20261001-215317_H03_setfit_mmpnet_metasil_tsat_k32_s2, 20261001-215644_H03_setfit_mmpnet_metasil_offe_k2_s3, 20261001-215729_H03_setfit_mmpnet_metasil_tsat_k2_s3, 20261001-215756_H03_setfit_mmpnet_metasil_offe_k4_s3, 20261001-215856_H03_setfit_mmpnet_metasil_tsat_k4_s3, 20261001-215935_H03_setfit_mmpnet_metasil_offe_k8_s3, 20261001-220055_H03_setfit_mmpnet_metasil_tsat_k8_s3, 20261001-220153_H03_setfit_mmpnet_metasil_offe_k16_s3, 20261001-220413_H03_setfit_mmpnet_metasil_tsat_k16_s3, 20261001-220559_H03_setfit_mmpnet_metasil_offe_k32_s3, 20261001-221017_H03_setfit_mmpnet_metasil_tsat_k32_s3, 20261001-221322_H03_setfit_mmpnet_metasil_offe_k2_s4, 20261001-221418_H03_setfit_mmpnet_metasil_tsat_k2_s4, 20261001-221446_H03_setfit_mmpnet_metasil_offe_k4_s4, 20261001-221551_H03_setfit_mmpnet_metasil_tsat_k4_s4, 20261001-221629_H03_setfit_mmpnet_metasil_offe_k8_s4, 20261001-221801_H03_setfit_mmpnet_metasil_tsat_k8_s4, 20261001-221859_H03_setfit_mmpnet_metasil_offe_k16_s4, 20261001-222119_H03_setfit_mmpnet_metasil_tsat_k16_s4, 20261001-222255_H03_setfit_mmpnet_metasil_offe_k32_s4, 20261001-222700_H03_setfit_mmpnet_metasil_tsat_k32_s4
