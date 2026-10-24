# Beklenti Kapısı — kuyruk `e3-H07-ttc` aşama 1 → **GEÇTİ**
*2026-10-23 21:39* · metrik `valfs_macro_f1` (max) · beklenti: `e3-H07-ttc.beklenti.json` · 3 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| kontrol_H07_tabakali_mmpnet_ttc_k2 | 1 | 0.5829 | 0.5829 | 171.5 |
| test_H07_setfit_emrecan_etksiz_ttc_k2 | 1 | 0.6349 | 0.6349 | 171.8 |
| test_H07R_setfit_emrecan_etkrast_ttc_k2 | 1 | 0.6052 | 0.6052 | 170.4 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 3 başarılı koşum (en az 3) |
| 🟢 OK | aralik | kontrol_H07_tabakali_mmpnet_ttc_k2: ort 0.5829 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1] (duman kısaltılmış; kontrol satırının kesin eşitliği bayraklarla)) |
| 🟢 OK | aralik | test_H07_setfit_emrecan_etksiz_ttc_k2: ort 0.6349 ∈ [0.0427, 0.98] (alt: en kötü sabit tahmincinin TTC val makro-F1'i 0.0427 (val dağılımı 58/50/56/59/59/58; tüm k — kart taslağı: eksik sınıf meşru). üst: k5-ttc-H04 / k3-baseline-ttc ile aynı (EK 2026-10-02: 0.92 → 0.98; sonuclar/teshis-k3-ttc-tavan.md)) |
| 🟢 OK | aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2: ort 0.6052 ∈ [0.0427, 0.98] (alt: en kötü sabit tahmincinin TTC val makro-F1'i 0.0427 (val dağılımı 58/50/56/59/59/58; tüm k — kart taslağı: eksik sınıf meşru). üst: k5-ttc-H04 / k3-baseline-ttc ile aynı (EK 2026-10-02: 0.92 → 0.98; sonuclar/teshis-k3-ttc-tavan.md)) |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 val_macro_f1=0.5829 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s0 val_macro_f1=0.6349 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s0 val_macro_f1=0.6052 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 valfs_macro_f1=0.5829 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s0 valfs_macro_f1=0.6349 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s0 valfs_macro_f1=0.6052 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 egitim_sure_sn=133.6 ∈ [0,6600.0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s0 egitim_sure_sn=133.1 ∈ [0,6600.0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s0 egitim_sure_sn=132.7 ∈ [0,6600.0] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 metrik_ayni_ref=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 metrik4_ayni_ref=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 tahmin_ayni_ref=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 kshot_ayni_ref=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H07_tabakali_mmpnet_ttc_k2/s0 tahmin_testte_ayni_ref=1 ∈ [1,1] |
