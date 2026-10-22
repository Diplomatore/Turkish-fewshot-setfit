# Beklenti Kapısı — kuyruk `k3-baseline` aşama 1 → **GEÇTİ**
*2026-10-01 02:22* · metrik `val_macro_f1` (max) · beklenti: `k3-baseline.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| duman_setfit_mmpnet_offe_k2 | 1 | 0.5699 | 0.5699 | 27.1 |
| duman_ft_berturk_offe_k2 | 1 | 0.188 | 0.188 | 14.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | duman_setfit_mmpnet_offe_k2: ort 0.5699 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1]) |
| 🟢 OK | aralik | duman_ft_berturk_offe_k2: ort 0.188 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1]) |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | ikincil_aralik | duman_setfit_mmpnet_offe_k2/s0 egitim_sure_sn=14.79 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | duman_ft_berturk_offe_k2/s0 egitim_sure_sn=1.91 ∈ [1,900] |
