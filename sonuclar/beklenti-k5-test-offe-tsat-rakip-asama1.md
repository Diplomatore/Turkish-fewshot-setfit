# Beklenti Kapısı — kuyruk `k5-test-offe-tsat-rakip` aşama 1 → **GEÇTİ**
*2026-10-03 03:09* · metrik `valfs_macro_f1` (max) · beklenti: `k5-test-offe-tsat-rakip.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_baseline_setfit_mmpnet_offe_k2 | 1 | 0.5739 | 0.5739 | 68.3 |
| test_baseline_ft_berturk_offe_k2 | 1 | 0.5334 | 0.5334 | 92.2 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_offe_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_offe_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_offe_k2: ort 0.5739 ∈ [0.5738636363636364, 0.5738636363636364] (val bit-bit eşitlik: referans koşum(lar) 20261001-022203_baseline_setfit_mmpnet_offe_k2_s0 valfs_macro_f1 (seed 0; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_ft_berturk_offe_k2: ort 0.5334 ∈ [0.5334201388888888, 0.5334201388888888] (val bit-bit eşitlik: referans koşum(lar) 20261001-022254_baseline_ft_berturk_offe_k2_s0 valfs_macro_f1 (seed 0; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
