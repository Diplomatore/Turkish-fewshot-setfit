# Beklenti Kapısı — kuyruk `e3-H07-val` aşama 1 → **GEÇTİ**
*2026-10-23 01:58* · metrik `valfs_macro_f1` (max) · beklenti: `e3-H07-val.beklenti.json` · 3 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| duman_H07_setfit_emrecan_etksiz_tsat_k2 | 1 | 0.3015 | 0.3015 | 18.1 |
| duman_H07R_setfit_emrecan_etkrast_offe_k2 | 1 | 0.3182 | 0.3182 | 11.9 |
| kontrol_H07_tabakali_offe_k8 | 1 | 0.6124 | 0.6124 | 69.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 3 başarılı koşum (en az 3) |
| 🟢 OK | aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2: ort 0.3015 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1] (duman kısaltılmış; kontrol satırının kesin eşitliği bayraklarla)) |
| 🟢 OK | aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2: ort 0.3182 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1] (duman kısaltılmış; kontrol satırının kesin eşitliği bayraklarla)) |
| 🟢 OK | aralik | kontrol_H07_tabakali_offe_k8: ort 0.6124 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1] (duman kısaltılmış; kontrol satırının kesin eşitliği bayraklarla)) |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 val_macro_f1=0.3142 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 val_macro_f1=0.4495 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 val_macro_f1=0.5234 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 valfs_macro_f1=0.3015 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 valfs_macro_f1=0.3182 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 valfs_macro_f1=0.6124 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | duman_H07_setfit_emrecan_etksiz_tsat_k2/s0 egitim_sure_sn=6.48 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | duman_H07R_setfit_emrecan_etkrast_offe_k2/s1 egitim_sure_sn=0 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 egitim_sure_sn=38.67 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 metrik_ayni_ref=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 metrik4_ayni_ref=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 tahmin_ayni_ref=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_offe_k8/s0 kshot_ayni_ref=1 ∈ [1,1] |
