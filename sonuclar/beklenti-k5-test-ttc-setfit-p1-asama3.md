# Beklenti Kapısı — kuyruk `k5-test-ttc-setfit-p1` aşama 3 → **GEÇTİ**
*2026-10-03 14:23* · metrik `valfs_macro_f1` (max) · beklenti: `k5-test-ttc-setfit-p1.beklenti.json` · 12 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_baseline_setfit_mmpnet_ttc_k4 | 3 | 0.8654 | 0.84, 0.87, 0.8862 | 296.9 |
| test_baseline_setfit_mmpnet_ttc_k8 | 2 | 0.9015 | 0.8975, 0.9056 | 556.7 |
| test_baseline_setfit_mmpnet_ttc_k16 | 3 | 0.9176 | 0.894, 0.9233, 0.9356 | 1077.9 |
| test_baseline_setfit_mmpnet_ttc_k32 | 3 | 0.9309 | 0.9258, 0.9351, 0.9319 | 2121.1 |
| test_baseline_setfit_mmpnet_ttc_k2 | 1 | 0.8212 | 0.8212 | 170.3 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 12 başarılı koşum (en az 12) |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k4/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k16/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k32/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k4/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k16/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k32/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k2/s2 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k4/s2 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k8/s2 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k16/s2 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k32/s2 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k4/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k16/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k32/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k4/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k16/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k32/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k2/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k4/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k8/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k16/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k32/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k4: ort 0.8654 ∈ [0.86540952982355, 0.86540952982355] (val bit-bit eşitlik: referans koşum(lar) 20261002-041544_baseline_setfit_mmpnet_ttc_k4_s0, 20261002-054553_baseline_setfit_mmpnet_ttc_k4_s1, 20261002-071854_baseline_setfit_mmpnet_ttc_k4_s2 valfs_macro_f1 (seed 0,1,2; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k8: ort 0.9015 ∈ [0.9015112593689991, 0.9015112593689991] (val bit-bit eşitlik: referans koşum(lar) 20261002-034212_baseline_setfit_mmpnet_ttc_k8_s0, 20261002-072625_baseline_setfit_mmpnet_ttc_k8_s2 valfs_macro_f1 (seed 0,2; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k16: ort 0.9176 ∈ [0.9176364472522501, 0.9176364472522501] (val bit-bit eşitlik: referans koşum(lar) 20261002-042344_baseline_setfit_mmpnet_ttc_k16_s0, 20261002-055336_baseline_setfit_mmpnet_ttc_k16_s1, 20261002-074034_baseline_setfit_mmpnet_ttc_k16_s2 valfs_macro_f1 (seed 0,1,2; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k32: ort 0.9309 ∈ [0.9309376479145024, 0.9309376479145024] (val bit-bit eşitlik: referans koşum(lar) 20261002-045156_baseline_setfit_mmpnet_ttc_k32_s0, 20261002-062056_baseline_setfit_mmpnet_ttc_k32_s1, 20261002-080839_baseline_setfit_mmpnet_ttc_k32_s2 valfs_macro_f1 (seed 0,1,2; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k2: ort 0.8212 ∈ [0.8212029467751566, 0.8212029467751566] (val bit-bit eşitlik: referans koşum(lar) 20261002-071430_baseline_setfit_mmpnet_ttc_k2_s2 valfs_macro_f1 (seed 2; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
