# Beklenti Kapısı — kuyruk `k5-test-ttc-setfit-p2` aşama 1 → **GEÇTİ**
*2026-10-03 14:26* · metrik `valfs_macro_f1` (max) · beklenti: `k5-test-ttc-setfit-p2.beklenti.json` · 1 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_baseline_setfit_mmpnet_ttc_k2 | 1 | 0.7717 | 0.7717 | 168.2 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 1 başarılı koşum (en az 1) |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k2/s3 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_setfit_mmpnet_ttc_k2/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | aralik | test_baseline_setfit_mmpnet_ttc_k2: ort 0.7717 ∈ [0.7717246679441138, 0.7717246679441138] (val bit-bit eşitlik: referans koşum(lar) 20261002-090318_baseline_setfit_mmpnet_ttc_k2_s3 valfs_macro_f1 (seed 3; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
