# Beklenti Kapısı — kuyruk `k5-test-ttc-setfit-p2` aşama 3 → **GEÇTİ**
*2026-10-03 16:49* · metrik `valfs_macro_f1` (max) · beklenti: `k5-test-ttc-setfit-p2.beklenti.json` · 7 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_baseline_setfit_mmpnet_ttc_k4 | 2 | 0.8735 | 0.9078, 0.8393 | 305.3 |
| test_baseline_setfit_mmpnet_ttc_k8 | 1 | 0.9101 | 0.9101 | 560.6 |
| test_baseline_setfit_mmpnet_ttc_k16 | 2 | 0.8858 | 0.8924, 0.8791 | 1098.5 |
| test_baseline_setfit_mmpnet_ttc_k32 | 2 | 0.9207 | 0.935, 0.9063 | 2193.4 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 7 başarılı koşum (en az 7) |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k4/s3 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k8/s3 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k16/s3 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k32/s3 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k4/s4 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k16/s4 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k32/s4 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k4/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k8/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k16/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k32/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k4/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k16/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k32/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k4: ort 0.8735 ∈ [0.8735361194970627, 0.8735361194970627] (val bit-bit eşitlik: referans koşum(lar) 20261002-090751_baseline_setfit_mmpnet_ttc_k4_s3, 20261002-105945_baseline_setfit_mmpnet_ttc_k4_s4 valfs_macro_f1 (seed 3,4; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k8: ort 0.9101 ∈ [0.9101174204514261, 0.9101174204514261] (val bit-bit eşitlik: referans koşum(lar) 20261002-091546_baseline_setfit_mmpnet_ttc_k8_s3 valfs_macro_f1 (seed 3; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k16: ort 0.8858 ∈ [0.8857898288625565, 0.8857898288625565] (val bit-bit eşitlik: referans koşum(lar) 20261002-093100_baseline_setfit_mmpnet_ttc_k16_s3, 20261002-112233_baseline_setfit_mmpnet_ttc_k16_s4 valfs_macro_f1 (seed 3,4; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k32: ort 0.9207 ∈ [0.920653039188676, 0.920653039188676] (val bit-bit eşitlik: referans koşum(lar) 20261002-095950_baseline_setfit_mmpnet_ttc_k32_s3, 20261002-115052_baseline_setfit_mmpnet_ttc_k32_s4 valfs_macro_f1 (seed 3,4; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
