# Beklenti Kapısı — kuyruk `k4-t2-H04` aşama 1 → **GEÇTİ**
*2026-10-01 23:29* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t2-H04.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| duman_H04_setfit_emrecan_h02sec_tsat_k2 | 1 | 0.4344 | 0.4344 | 17.9 |
| kontrol_H04_ilkk_offe_k8 | 1 | 0.6124 | 0.6124 | 68.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | aralik | duman_H04_setfit_emrecan_h02sec_tsat_k2: ort 0.4344 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1] (duman, kısaltılmış)) |
| 🟢 OK | aralik | kontrol_H04_ilkk_offe_k8: ort 0.6124 ∈ [0.6124031007751938, 0.6124031007751938] (H01-EŞDEĞERİ KONTROL (kart H04 beklenti taslağı): --secim ilk_k = create_samples(df,k,seed) = H01'in örnekleri, gövde emrecan → 20261001-181515_H01_setfit_emrecan_offe_k8_s0 valfs_macro_f1 = 0.6124031007751938 bit-bit (rakip/KURULUM.md §6: aynı seed → bit-bit aynı metrik). Sarmalayıcının gövde + yama zincirinin H01 yolunu bozmadığının kanıtı. Farklı → DUR, teşhis.) |
| 🟢 OK | ikincil_aralik | duman_H04_setfit_emrecan_h02sec_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kontrol_H04_ilkk_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | duman_H04_setfit_emrecan_h02sec_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | kontrol_H04_ilkk_offe_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | duman_H04_setfit_emrecan_h02sec_tsat_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H04_ilkk_offe_k8/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H04_setfit_emrecan_h02sec_tsat_k2/s0 govde_gomme_donuk=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H04_ilkk_offe_k8/s0 govde_gomme_donuk=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H04_setfit_emrecan_h02sec_tsat_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | kontrol_H04_ilkk_offe_k8/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | duman_H04_setfit_emrecan_h02sec_tsat_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H04_ilkk_offe_k8/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H04_setfit_emrecan_h02sec_tsat_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H04_ilkk_offe_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H04_setfit_emrecan_h02sec_tsat_k2/s0 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H04_setfit_emrecan_h02sec_tsat_k2/s0 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H04_ilkk_offe_k8/s0 kshot_ayni_H01=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H04_ilkk_offe_k8/s0 metrik_ayni_H01=1 ∈ [1,1] |
