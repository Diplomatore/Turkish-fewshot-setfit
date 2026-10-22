# Beklenti Kapısı — kuyruk `k5-test-ttc-ft` aşama 2 → **GEÇTİ**
*2026-10-03 07:51* · metrik `valfs_macro_f1` (max) · beklenti: `k5-test-ttc-ft.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_baseline_ft_berturk_ttc_k2 | 1 | 0.5373 | 0.5373 | 103.0 |
| test_baseline_ft_berturk_ttc_k8 | 1 | 0.9071 | 0.9071 | 308.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_ttc_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_ttc_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_ttc_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_baseline_ft_berturk_ttc_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | aralik | test_baseline_ft_berturk_ttc_k2: ort 0.5373 ∈ [0.5373354735506121, 0.5373354735506121] (val bit-bit eşitlik: referans koşum(lar) 20261002-035917_baseline_ft_berturk_ttc_k2_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
| 🟢 OK | aralik | test_baseline_ft_berturk_ttc_k8: ort 0.9071 ∈ [0.9071342591373016, 0.9071342591373016] (val bit-bit eşitlik: referans koşum(lar) 20261002-041040_baseline_ft_berturk_ttc_k8_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı.) |
