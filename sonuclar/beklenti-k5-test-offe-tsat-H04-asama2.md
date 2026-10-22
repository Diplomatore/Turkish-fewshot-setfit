# Beklenti Kapısı — kuyruk `k5-test-offe-tsat-H04` aşama 2 → **GEÇTİ**
*2026-10-03 06:24* · metrik `valfs_macro_f1` (max) · beklenti: `k5-test-offe-tsat-H04.beklenti.json` · 3 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_H04_setfit_emrecan_h02sec_tsat_k2 | 1 | 0.4754 | 0.4754 | 22.5 |
| test_H04_setfit_emrecan_h02sec_offe_k8 | 1 | 0.5716 | 0.5716 | 87.8 |
| test_H04_setfit_emrecan_h02sec_tsat_k8 | 1 | 0.4962 | 0.4962 | 51.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 3 başarılı koşum (en az 3) |
| 🟢 OK | ikincil_aralik | test_H04_setfit_emrecan_h02sec_tsat_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H04_setfit_emrecan_h02sec_offe_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H04_setfit_emrecan_h02sec_tsat_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H04_setfit_emrecan_h02sec_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H04_setfit_emrecan_h02sec_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H04_setfit_emrecan_h02sec_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | aralik | test_H04_setfit_emrecan_h02sec_tsat_k2: ort 0.4754 ∈ [0.4753881492968719, 0.4753881492968719] (val bit-bit eşitlik: referans koşum(lar) 20261001-233025_H04_setfit_emrecan_h02sec_tsat_k2_s0 valfs_macro_f1 (seed 0; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_H04_setfit_emrecan_h02sec_offe_k8: ort 0.5716 ∈ [0.5716034271725826, 0.5716034271725826] (val bit-bit eşitlik: referans koşum(lar) 20261001-233406_H04_setfit_emrecan_h02sec_offe_k8_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_H04_setfit_emrecan_h02sec_tsat_k8: ort 0.4962 ∈ [0.4962059620596206, 0.4962059620596206] (val bit-bit eşitlik: referans koşum(lar) 20261001-233518_H04_setfit_emrecan_h02sec_tsat_k8_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
