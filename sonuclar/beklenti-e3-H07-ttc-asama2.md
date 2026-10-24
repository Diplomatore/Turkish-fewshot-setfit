# Beklenti Kapısı — kuyruk `e3-H07-ttc` aşama 2 → **GEÇTİ**
*2026-10-23 21:45* · metrik `valfs_macro_f1` (max) · beklenti: `e3-H07-ttc.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_H07_setfit_emrecan_etksiz_ttc_k2 | 1 | 0.556 | 0.556 | 171.3 |
| test_H07R_setfit_emrecan_etkrast_ttc_k2 | 1 | 0.6245 | 0.6245 | 171.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | aralik | test_H07_setfit_emrecan_etksiz_ttc_k2: ort 0.556 ∈ [0.0427, 0.98] (alt: en kötü sabit tahmincinin TTC val makro-F1'i 0.0427 (val dağılımı 58/50/56/59/59/58; tüm k — kart taslağı: eksik sınıf meşru). üst: k5-ttc-H04 / k3-baseline-ttc ile aynı (EK 2026-10-02: 0.92 → 0.98; sonuclar/teshis-k3-ttc-tavan.md)) |
| 🟢 OK | aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2: ort 0.6245 ∈ [0.0427, 0.98] (alt: en kötü sabit tahmincinin TTC val makro-F1'i 0.0427 (val dağılımı 58/50/56/59/59/58; tüm k — kart taslağı: eksik sınıf meşru). üst: k5-ttc-H04 / k3-baseline-ttc ile aynı (EK 2026-10-02: 0.92 → 0.98; sonuclar/teshis-k3-ttc-tavan.md)) |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 val_macro_f1=0.556 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 val_macro_f1=0.6245 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 valfs_macro_f1=0.556 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 valfs_macro_f1=0.6245 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_ttc_k2/s1 egitim_sure_sn=133.1 ∈ [0,6600.0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_ttc_k2/s1 egitim_sure_sn=132.3 ∈ [0,6600.0] |
