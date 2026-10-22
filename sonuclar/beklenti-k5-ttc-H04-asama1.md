# Beklenti Kapısı — kuyruk `k5-ttc-H04` aşama 1 → **GEÇTİ**
*2026-10-02 21:09* · metrik `valfs_macro_f1` (max) · beklenti: `k5-ttc-H04.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| duman_K5_H04_setfit_emrecan_h02sec_ttc_k2 | 1 | 0.3725 | 0.3725 | 59.8 |
| kontrol_K5_H04_ilkk_mmpnet_ttc_k2 | 1 | 0.5829 | 0.5829 | 152.2 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | aralik | duman_K5_H04_setfit_emrecan_h02sec_ttc_k2: ort 0.3725 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1] (duman, kısaltılmış)) |
| 🟢 OK | aralik | kontrol_K5_H04_ilkk_mmpnet_ttc_k2: ort 0.5829 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1]; bit-bit eşitlik metrik_ayni_EB = 1 bayrağıyla sınanır (kesin değer TTC baseline ölçümü gerektirir → yazılmadı)) |
| 🟢 OK | ikincil_aralik | duman_K5_H04_setfit_emrecan_h02sec_ttc_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kontrol_K5_H04_ilkk_mmpnet_ttc_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | duman_K5_H04_setfit_emrecan_h02sec_ttc_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | kontrol_K5_H04_ilkk_mmpnet_ttc_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | duman_K5_H04_setfit_emrecan_h02sec_ttc_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_K5_H04_ilkk_mmpnet_ttc_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_K5_H04_setfit_emrecan_h02sec_ttc_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | kontrol_K5_H04_ilkk_mmpnet_ttc_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | duman_K5_H04_setfit_emrecan_h02sec_ttc_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_K5_H04_ilkk_mmpnet_ttc_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_K5_H04_setfit_emrecan_h02sec_ttc_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_K5_H04_ilkk_mmpnet_ttc_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_K5_H04_ilkk_mmpnet_ttc_k2/s0 kshot_ayni_EB=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_K5_H04_ilkk_mmpnet_ttc_k2/s0 metrik_ayni_EB=1 ∈ [1,1] |
