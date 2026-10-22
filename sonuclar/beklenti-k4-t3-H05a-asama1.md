# Beklenti Kapısı — kuyruk `k4-t3-H05a` aşama 1 → **GEÇTİ**
*2026-10-02 00:49* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t3-H05a.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| duman_H05a_setfit_e5_h02sec_tsat_k2 | 1 | 0.3526 | 0.3526 | 18.5 |
| kontrol_H05a_emrecan_onekyok_offe_k8 | 1 | 0.6371 | 0.6371 | 71.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | aralik | duman_H05a_setfit_e5_h02sec_tsat_k2: ort 0.3526 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1] (duman, kısaltılmış)) |
| 🟢 OK | aralik | kontrol_H05a_emrecan_onekyok_offe_k8: ort 0.6371 ∈ [0.637060187518903, 0.637060187518903] (EBEVEYN-EŞDEĞERİ KONTROL (kart H05a 'Aşama-1 kontrol satırı': --govde emrecan --onek '', OffE k=8 s0 → 20261001-233048_H04_setfit_emrecan_h02sec_offe_k8_s0 valfs_macro_f1 = 0.637060187518903 bit-bit; rakip/KURULUM.md §6: aynı seed → bit-bit aynı metrik). Sarmalayıcı zincirinin ebeveyn yolunu bozmadığının kanıtı. Farklı → DUR, teşhis.) |
| 🟢 OK | ikincil_aralik | duman_H05a_setfit_e5_h02sec_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kontrol_H05a_emrecan_onekyok_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | duman_H05a_setfit_e5_h02sec_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | kontrol_H05a_emrecan_onekyok_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | duman_H05a_setfit_e5_h02sec_tsat_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H05a_emrecan_onekyok_offe_k8/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H05a_setfit_e5_h02sec_tsat_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | kontrol_H05a_emrecan_onekyok_offe_k8/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | duman_H05a_setfit_e5_h02sec_tsat_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H05a_emrecan_onekyok_offe_k8/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H05a_setfit_e5_h02sec_tsat_k2/s0 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H05a_emrecan_onekyok_offe_k8/s0 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H05a_setfit_e5_h02sec_tsat_k2/s0 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H05a_emrecan_onekyok_offe_k8/s0 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H05a_setfit_e5_h02sec_tsat_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H05a_emrecan_onekyok_offe_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H05a_emrecan_onekyok_offe_k8/s0 metrik_ayni_H04=1 ∈ [1,1] |
