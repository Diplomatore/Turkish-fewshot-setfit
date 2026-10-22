# Beklenti Kapısı — kuyruk `k5-test-ttc-ft` aşama 1 → **GEÇTİ**
*2026-10-03 07:44* · metrik `valfs_macro_f1` (max) · beklenti: `k5-test-ttc-ft.beklenti.json` · 1 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_baseline_ft_berturk_ttc_k2 | 1 | 0.377 | 0.377 | 103.1 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 1 başarılı koşum (en az 1) |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_ttc_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_ttc_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | aralik | test_baseline_ft_berturk_ttc_k2: ort 0.377 ∈ [0.3770025855308745, 0.3770025855308745] (val bit-bit eşitlik: referans koşum(lar) 20261002-034032_baseline_ft_berturk_ttc_k2_s0 valfs_macro_f1 (seed 0; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
