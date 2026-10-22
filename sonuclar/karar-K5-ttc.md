# K5 TTC val doğrulaması — aday H04 (`H04_setfit_emrecan_h02sec_ttc_k*` vs `baseline_setfit_mmpnet_ttc_k*`)

Kural (konu.md ÖN-KAYIT madde 3): beş k ortalaması farkı > 0 **ve** 25 (k, seed) çifti üzerinden tek yönlü Wilcoxon p < 0.05 → GENELLEŞTİ; aksi hâlde GENELLEŞMEDİ. Metrik: TTC val makro-F1 (`val_macro_f1` = `valfs_macro_f1`).

Eşleştirilmiş (k, seed) çifti: 25/25

| ölçü | değer |
|---|---|
| aday — TTC val makro-F1, beş k ortalaması | 0.8999 |
| baseline — TTC val makro-F1, beş k ortalaması | 0.8717 |
| **Δ_5k** (beş k ortalaması farkı) | **+0.0282** (+2.82 puan) |
| d_i > 0 / < 0 / = 0 | 20 / 5 / 0 |
| Wilcoxon tek yönlü (greater, zero_method=wilcox), n=25 | W=276.0, **p=0.00072637** |
| koşul Δ_5k > 0 | EVET |
| koşul p < 0.05 | EVET |
| **KARAR** | **GENELLEŞTİ (3. sette)** |

## Hücre tablosu (tanımlayıcı; hücre kararı YOK) — TTC val makro-F1, n=5 ort

| k | baseline | aday | Δ | d>0 |
|---|---|---|---|---|
| 2 | 0.758 | 0.782 | +0.024 | 2/5 |
| 4 | 0.869 | 0.874 | +0.005 | 3/5 |
| 8 | 0.900 | 0.932 | +0.032 | 5/5 |
| 16 | 0.905 | 0.954 | +0.049 | 5/5 |
| 32 | 0.927 | 0.957 | +0.031 | 5/5 |

## Koşum kimlikleri

| k | seed | aday run | baseline run | d |
|---|---|---|---|---|
| 2 | 0 | 20261002-210917_H04_setfit_emrecan_h02sec_ttc_k2_s0 | 20261002-033750_baseline_setfit_mmpnet_ttc_k2_s0 | +0.1996 |
| 2 | 1 | 20261002-212122_H04_setfit_emrecan_h02sec_ttc_k2_s1 | 20261002-035631_baseline_setfit_mmpnet_ttc_k2_s1 | -0.0731 |
| 2 | 2 | 20261002-233402_H04_setfit_emrecan_h02sec_ttc_k2_s2 | 20261002-071430_baseline_setfit_mmpnet_ttc_k2_s2 | -0.0096 |
| 2 | 3 | 20261003-004444_H04_setfit_emrecan_h02sec_ttc_k2_s3 | 20261002-090318_baseline_setfit_mmpnet_ttc_k2_s3 | +0.0373 |
| 2 | 4 | 20261003-015507_H04_setfit_emrecan_h02sec_ttc_k2_s4 | 20261002-105506_baseline_setfit_mmpnet_ttc_k2_s4 | -0.0331 |
| 4 | 0 | 20261002-213335_H04_setfit_emrecan_h02sec_ttc_k4_s0 | 20261002-041544_baseline_setfit_mmpnet_ttc_k4_s0 | +0.0064 |
| 4 | 1 | 20261002-223433_H04_setfit_emrecan_h02sec_ttc_k4_s1 | 20261002-054553_baseline_setfit_mmpnet_ttc_k4_s1 | +0.0216 |
| 4 | 2 | 20261002-233644_H04_setfit_emrecan_h02sec_ttc_k4_s2 | 20261002-071854_baseline_setfit_mmpnet_ttc_k4_s2 | -0.0108 |
| 4 | 3 | 20261003-004724_H04_setfit_emrecan_h02sec_ttc_k4_s3 | 20261002-090751_baseline_setfit_mmpnet_ttc_k4_s3 | -0.0082 |
| 4 | 4 | 20261003-015748_H04_setfit_emrecan_h02sec_ttc_k4_s4 | 20261002-105945_baseline_setfit_mmpnet_ttc_k4_s4 | +0.0165 |
| 8 | 0 | 20261002-211156_H04_setfit_emrecan_h02sec_ttc_k8_s0 | 20261002-034212_baseline_setfit_mmpnet_ttc_k8_s0 | +0.0315 |
| 8 | 1 | 20261002-212401_H04_setfit_emrecan_h02sec_ttc_k8_s1 | 20261002-040100_baseline_setfit_mmpnet_ttc_k8_s1 | +0.0211 |
| 8 | 2 | 20261002-234135_H04_setfit_emrecan_h02sec_ttc_k8_s2 | 20261002-072625_baseline_setfit_mmpnet_ttc_k8_s2 | +0.0244 |
| 8 | 3 | 20261003-005216_H04_setfit_emrecan_h02sec_ttc_k8_s3 | 20261002-091546_baseline_setfit_mmpnet_ttc_k8_s3 | +0.0131 |
| 8 | 4 | 20261003-020242_H04_setfit_emrecan_h02sec_ttc_k8_s4 | 20261002-110746_baseline_setfit_mmpnet_ttc_k8_s4 | +0.0703 |
| 16 | 0 | 20261002-213838_H04_setfit_emrecan_h02sec_ttc_k16_s0 | 20261002-042344_baseline_setfit_mmpnet_ttc_k16_s0 | +0.0535 |
| 16 | 1 | 20261002-223951_H04_setfit_emrecan_h02sec_ttc_k16_s1 | 20261002-055336_baseline_setfit_mmpnet_ttc_k16_s1 | +0.0237 |
| 16 | 2 | 20261002-235104_H04_setfit_emrecan_h02sec_ttc_k16_s2 | 20261002-074034_baseline_setfit_mmpnet_ttc_k16_s2 | +0.0265 |
| 16 | 3 | 20261003-010129_H04_setfit_emrecan_h02sec_ttc_k16_s3 | 20261002-093100_baseline_setfit_mmpnet_ttc_k16_s3 | +0.0609 |
| 16 | 4 | 20261003-021156_H04_setfit_emrecan_h02sec_ttc_k16_s4 | 20261002-112233_baseline_setfit_mmpnet_ttc_k16_s4 | +0.0797 |
| 32 | 0 | 20261002-215713_H04_setfit_emrecan_h02sec_ttc_k32_s0 | 20261002-045156_baseline_setfit_mmpnet_ttc_k32_s0 | +0.0301 |
| 32 | 1 | 20261002-225815_H04_setfit_emrecan_h02sec_ttc_k32_s1 | 20261002-062056_baseline_setfit_mmpnet_ttc_k32_s1 | +0.0264 |
| 32 | 2 | 20261003-000909_H04_setfit_emrecan_h02sec_ttc_k32_s2 | 20261002-080839_baseline_setfit_mmpnet_ttc_k32_s2 | +0.0211 |
| 32 | 3 | 20261003-011932_H04_setfit_emrecan_h02sec_ttc_k32_s3 | 20261002-095950_baseline_setfit_mmpnet_ttc_k32_s3 | +0.0231 |
| 32 | 4 | 20261003-022956_H04_setfit_emrecan_h02sec_ttc_k32_s4 | 20261002-115052_baseline_setfit_mmpnet_ttc_k32_s4 | +0.0521 |
