# Beklenti Kapısı — kuyruk `k5-test-ttc-H04` aşama 2 → **GEÇTİ**
*2026-10-03 17:05* · metrik `valfs_macro_f1` (max) · beklenti: `k5-test-ttc-H04.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_H04_setfit_emrecan_h02sec_ttc_k2 | 1 | 0.7398 | 0.7398 | 176.0 |
| test_H04_setfit_emrecan_h02sec_ttc_k8 | 1 | 0.9354 | 0.9354 | 576.2 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | ikincil_aralik | test_H04_setfit_emrecan_h02sec_ttc_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H04_setfit_emrecan_h02sec_ttc_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H04_setfit_emrecan_h02sec_ttc_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H04_setfit_emrecan_h02sec_ttc_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | aralik | test_H04_setfit_emrecan_h02sec_ttc_k2: ort 0.7398 ∈ [0.7398209671495577, 0.7398209671495577] (val bit-bit eşitlik: referans koşum(lar) 20261002-212122_H04_setfit_emrecan_h02sec_ttc_k2_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_H04_setfit_emrecan_h02sec_ttc_k8: ort 0.9354 ∈ [0.9353792296653003, 0.9353792296653003] (val bit-bit eşitlik: referans koşum(lar) 20261002-212401_H04_setfit_emrecan_h02sec_ttc_k8_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
