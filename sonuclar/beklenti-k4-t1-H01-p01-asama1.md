# Beklenti Kapısı — kuyruk `k4-t1-H01-p01` aşama 1 → **GEÇTİ**
*2026-10-01 18:13* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t1-H01-p01.beklenti.json` · 1 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| duman_H01_setfit_emrecan_tsat_k2 | 1 | 0.2938 | 0.2938 | 19.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 1 başarılı koşum (en az 1) |
| 🟢 OK | aralik | duman_H01_setfit_emrecan_tsat_k2: ort 0.2938 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1] (duman, kısaltılmış)) |
| 🟢 OK | ikincil_aralik | duman_H01_setfit_emrecan_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | duman_H01_setfit_emrecan_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | duman_H01_setfit_emrecan_tsat_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H01_setfit_emrecan_tsat_k2/s0 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H01_setfit_emrecan_tsat_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | duman_H01_setfit_emrecan_tsat_k2/s0 govde_sozluk=3.2e+04 ∈ [32000,32000] |
