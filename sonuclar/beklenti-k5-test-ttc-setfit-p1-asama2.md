# Beklenti Kapısı — kuyruk `k5-test-ttc-setfit-p1` aşama 2 → **GEÇTİ**
*2026-10-03 11:06* · metrik `valfs_macro_f1` (max) · beklenti: `k5-test-ttc-setfit-p1.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_baseline_setfit_mmpnet_ttc_k2 | 1 | 0.8129 | 0.8129 | 167.4 |
| test_baseline_setfit_mmpnet_ttc_k8 | 1 | 0.9143 | 0.9143 | 554.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k2: ort 0.8129 ∈ [0.8128792909212678, 0.8128792909212678] (val bit-bit eşitlik: referans koşum(lar) 20261002-035631_baseline_setfit_mmpnet_ttc_k2_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k8: ort 0.9143 ∈ [0.9142632387407158, 0.9142632387407158] (val bit-bit eşitlik: referans koşum(lar) 20261002-040100_baseline_setfit_mmpnet_ttc_k8_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
