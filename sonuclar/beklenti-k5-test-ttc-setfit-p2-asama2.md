# Beklenti Kapısı — kuyruk `k5-test-ttc-setfit-p2` aşama 2 → **GEÇTİ**
*2026-10-03 14:39* · metrik `valfs_macro_f1` (max) · beklenti: `k5-test-ttc-setfit-p2.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_baseline_setfit_mmpnet_ttc_k2 | 1 | 0.8017 | 0.8017 | 168.8 |
| test_baseline_setfit_mmpnet_ttc_k8 | 1 | 0.874 | 0.874 | 560.1 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k2/s4 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k8/s4 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k2/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k8/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k2: ort 0.8017 ∈ [0.8016764992267009, 0.8016764992267009] (val bit-bit eşitlik: referans koşum(lar) 20261002-105506_baseline_setfit_mmpnet_ttc_k2_s4 valfs_macro_f1 (seed 4; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k8: ort 0.874 ∈ [0.873970026218046, 0.873970026218046] (val bit-bit eşitlik: referans koşum(lar) 20261002-110746_baseline_setfit_mmpnet_ttc_k8_s4 valfs_macro_f1 (seed 4; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
