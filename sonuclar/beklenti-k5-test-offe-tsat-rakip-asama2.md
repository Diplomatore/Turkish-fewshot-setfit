# Beklenti Kapısı — kuyruk `k5-test-offe-tsat-rakip` aşama 2 → **GEÇTİ**
*2026-10-03 03:16* · metrik `valfs_macro_f1` (max) · beklenti: `k5-test-offe-tsat-rakip.beklenti.json` · 6 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_baseline_setfit_mmpnet_tsat_k2 | 1 | 0.3742 | 0.3742 | 29.3 |
| test_baseline_ft_berturk_tsat_k2 | 1 | 0.3105 | 0.3105 | 33.5 |
| test_baseline_setfit_mmpnet_offe_k8 | 1 | 0.6583 | 0.6583 | 97.6 |
| test_baseline_ft_berturk_offe_k8 | 1 | 0.5804 | 0.5804 | 116.9 |
| test_baseline_setfit_mmpnet_tsat_k8 | 1 | 0.4073 | 0.4073 | 58.6 |
| test_baseline_ft_berturk_tsat_k8 | 1 | 0.3913 | 0.3913 | 62.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 6 başarılı koşum (en az 6) |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_tsat_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_tsat_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_offe_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_offe_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_tsat_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_tsat_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_tsat_k2: ort 0.3742 ∈ [0.37421632295055757, 0.37421632295055757] (val bit-bit eşitlik: referans koşum(lar) 20261001-022353_baseline_setfit_mmpnet_tsat_k2_s0 valfs_macro_f1 (seed 0; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_ft_berturk_tsat_k2: ort 0.3105 ∈ [0.31051129772015257, 0.31051129772015257] (val bit-bit eşitlik: referans koşum(lar) 20261001-022423_baseline_ft_berturk_tsat_k2_s0 valfs_macro_f1 (seed 0; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_offe_k8: ort 0.6583 ∈ [0.6583257964023717, 0.6583257964023717] (val bit-bit eşitlik: referans koşum(lar) 20261001-023224_baseline_setfit_mmpnet_offe_k8_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_ft_berturk_offe_k8: ort 0.5804 ∈ [0.5803736191511413, 0.5803736191511413] (val bit-bit eşitlik: referans koşum(lar) 20261001-023345_baseline_ft_berturk_offe_k8_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_tsat_k8: ort 0.4073 ∈ [0.40727137244550177, 0.40727137244550177] (val bit-bit eşitlik: referans koşum(lar) 20261001-023509_baseline_setfit_mmpnet_tsat_k8_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_ft_berturk_tsat_k8: ort 0.3913 ∈ [0.391308435154589, 0.391308435154589] (val bit-bit eşitlik: referans koşum(lar) 20261001-023609_baseline_ft_berturk_tsat_k8_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
