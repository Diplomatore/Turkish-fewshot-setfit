# Beklenti Kapısı — kuyruk `e3-H07-test` aşama 1 → **GEÇTİ**
*2026-10-23 04:38* · metrik `valfs_macro_f1` (max) · beklenti: `e3-H07-test.beklenti.json` · 3 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_H01_setfit_emrecan_offe_k2 | 1 | 0.493 | 0.493 | 62.3 |
| test_H07_setfit_emrecan_etksiz_tsat_k2 | 1 | 0.3678 | 0.3678 | 25.1 |
| test_H07R_setfit_emrecan_etkrast_offe_k2 | 1 | 0.3333 | 0.3333 | 12.1 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 3 başarılı koşum (en az 3) |
| 🟢 OK | aralik | test_H07_setfit_emrecan_etksiz_tsat_k2: ort 0.3678 ∈ [0.167, 0.7] (alt: en kötü sabit tahmincinin dengeli valfs (100/100/100) makro-F1'i 0.167 — kart H07 beklenti taslağı (tüm k; H01'in k≥4 alt sınırı 0.276 kullanılmaz, eksik sınıf meşru). üst: kart 'SOTA tavanı' TSAT ≥ 0.70 → KIRMIZI (H01–H06a beklentileriyle aynı çıpa)) |
| 🟢 OK | aralik | test_H07R_setfit_emrecan_etkrast_offe_k2: ort 0.3333 ∈ [0.333, 0.8] (alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)) |
| 🟢 OK | aralik | test_H01_setfit_emrecan_offe_k2: ort 0.493 ∈ [0.49304282170208175, 0.49304282170208175] (val bit-bit eşitlik (kart M5): referans 20261001-181355_H01_setfit_emrecan_offe_k2_s0 valfs_macro_f1 (seed 0; statistics.mean). Test kipi eğitim yolunu değiştirmez.) |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s0 val_macro_f1=0.3576 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 val_macro_f1=0.4142 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 val_macro_f1=0.4466 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s0 valfs_macro_f1=0.493 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 valfs_macro_f1=0.3678 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s0 egitim_sure_sn=9.88 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 egitim_sure_sn=9.19 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 egitim_sure_sn=0 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s0 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s1 val_bitbit=1 ∈ [1,1] |
