# Beklenti Kapısı — kuyruk `k3-baseline-ttc` aşama 1 → **GEÇTİ**
*2026-10-02 03:37* · metrik `val_macro_f1` (max) · beklenti: `k3-baseline-ttc.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| duman_setfit_mmpnet_ttc_k2 | 1 | 0.3913 | 0.3913 | 63.5 |
| duman_ft_berturk_ttc_k2 | 1 | 0.01282 | 0.01282 | 21.9 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | duman_setfit_mmpnet_ttc_k2: ort 0.3913 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1]) |
| 🟢 OK | aralik | duman_ft_berturk_ttc_k2: ort 0.01282 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1]) |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | ikincil_aralik | duman_setfit_mmpnet_ttc_k2/s0 egitim_sure_sn=47.4 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | duman_ft_berturk_ttc_k2/s0 egitim_sure_sn=5.01 ∈ [1,900] |
