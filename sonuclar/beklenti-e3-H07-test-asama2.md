# Beklenti Kapısı — kuyruk `e3-H07-test` aşama 2 → **GEÇTİ**
*2026-10-23 04:58* · metrik `valfs_macro_f1` (max) · beklenti: `e3-H07-test.beklenti.json` · 21 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| test_H07_setfit_emrecan_etksiz_offe_k2 | 2 | 0.3369 | 0.3333, 0.3404 | 37.2 |
| test_H07R_setfit_emrecan_etkrast_offe_k2 | 1 | 0.3333 | 0.3333 | 59.0 |
| test_H01_setfit_emrecan_offe_k8 | 2 | 0.6186 | 0.6124, 0.6248 | 93.3 |
| test_H07_setfit_emrecan_etksiz_offe_k8 | 2 | 0.3768 | 0.4202, 0.3333 | 54.2 |
| test_H07R_setfit_emrecan_etkrast_offe_k8 | 2 | 0.3365 | 0.3397, 0.3333 | 88.9 |
| test_H01_setfit_emrecan_tsat_k2 | 2 | 0.3247 | 0.3497, 0.2998 | 25.4 |
| test_H07R_setfit_emrecan_etkrast_tsat_k2 | 2 | 0.3372 | 0.3403, 0.3342 | 24.9 |
| test_H01_setfit_emrecan_tsat_k8 | 2 | 0.4988 | 0.513, 0.4845 | 52.0 |
| test_H07_setfit_emrecan_etksiz_tsat_k8 | 2 | 0.4682 | 0.5008, 0.4357 | 53.3 |
| test_H07R_setfit_emrecan_etkrast_tsat_k8 | 2 | 0.5223 | 0.5484, 0.4963 | 54.8 |
| test_H01_setfit_emrecan_offe_k2 | 1 | 0.5847 | 0.5847 | 59.5 |
| test_H07_setfit_emrecan_etksiz_tsat_k2 | 1 | 0.4102 | 0.4102 | 23.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 21 başarılı koşum (en az 21) |
| 🟢 OK | aralik | test_H07_setfit_emrecan_etksiz_offe_k2: ort 0.3369 ∈ [0.333, 0.8] (alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)) |
| 🟢 OK | aralik | test_H07R_setfit_emrecan_etkrast_offe_k2: ort 0.3333 ∈ [0.333, 0.8] (alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)) |
| 🟢 OK | aralik | test_H07_setfit_emrecan_etksiz_offe_k8: ort 0.3768 ∈ [0.333, 0.8] (alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)) |
| 🟢 OK | aralik | test_H07R_setfit_emrecan_etkrast_offe_k8: ort 0.3365 ∈ [0.333, 0.8] (alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)) |
| 🟢 OK | aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2: ort 0.3372 ∈ [0.167, 0.7] (alt: en kötü sabit tahmincinin dengeli valfs (100/100/100) makro-F1'i 0.167 — kart H07 beklenti taslağı (tüm k; H01'in k≥4 alt sınırı 0.276 kullanılmaz, eksik sınıf meşru). üst: kart 'SOTA tavanı' TSAT ≥ 0.70 → KIRMIZI (H01–H06a beklentileriyle aynı çıpa)) |
| 🟢 OK | aralik | test_H07_setfit_emrecan_etksiz_tsat_k8: ort 0.4682 ∈ [0.167, 0.7] (alt: en kötü sabit tahmincinin dengeli valfs (100/100/100) makro-F1'i 0.167 — kart H07 beklenti taslağı (tüm k; H01'in k≥4 alt sınırı 0.276 kullanılmaz, eksik sınıf meşru). üst: kart 'SOTA tavanı' TSAT ≥ 0.70 → KIRMIZI (H01–H06a beklentileriyle aynı çıpa)) |
| 🟢 OK | aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8: ort 0.5223 ∈ [0.167, 0.7] (alt: en kötü sabit tahmincinin dengeli valfs (100/100/100) makro-F1'i 0.167 — kart H07 beklenti taslağı (tüm k; H01'in k≥4 alt sınırı 0.276 kullanılmaz, eksik sınıf meşru). üst: kart 'SOTA tavanı' TSAT ≥ 0.70 → KIRMIZI (H01–H06a beklentileriyle aynı çıpa)) |
| 🟢 OK | aralik | test_H07_setfit_emrecan_etksiz_tsat_k2: ort 0.4102 ∈ [0.167, 0.7] (alt: en kötü sabit tahmincinin dengeli valfs (100/100/100) makro-F1'i 0.167 — kart H07 beklenti taslağı (tüm k; H01'in k≥4 alt sınırı 0.276 kullanılmaz, eksik sınıf meşru). üst: kart 'SOTA tavanı' TSAT ≥ 0.70 → KIRMIZI (H01–H06a beklentileriyle aynı çıpa)) |
| 🟢 OK | aralik | test_H01_setfit_emrecan_offe_k8: ort 0.6186 ∈ [0.6185842895996044, 0.6185842895996044] (val bit-bit eşitlik (kart M5): referans 20261001-181515_H01_setfit_emrecan_offe_k8_s0, 20261001-181843_H01_setfit_emrecan_offe_k8_s1 valfs_macro_f1 (seed 0, 1; statistics.mean). Test kipi eğitim yolunu değiştirmez.) |
| 🟢 OK | aralik | test_H01_setfit_emrecan_tsat_k2: ort 0.3247 ∈ [0.32474829564208507, 0.32474829564208507] (val bit-bit eşitlik (kart M5): referans 20261001-181442_H01_setfit_emrecan_tsat_k2_s0, 20261001-181815_H01_setfit_emrecan_tsat_k2_s1 valfs_macro_f1 (seed 0, 1; statistics.mean). Test kipi eğitim yolunu değiştirmez.) |
| 🟢 OK | aralik | test_H01_setfit_emrecan_tsat_k8: ort 0.4988 ∈ [0.49875990933876996, 0.49875990933876996] (val bit-bit eşitlik (kart M5): referans 20261001-181633_H01_setfit_emrecan_tsat_k8_s0, 20261001-182002_H01_setfit_emrecan_tsat_k8_s1 valfs_macro_f1 (seed 0, 1; statistics.mean). Test kipi eğitim yolunu değiştirmez.) |
| 🟢 OK | aralik | test_H01_setfit_emrecan_offe_k2: ort 0.5847 ∈ [0.5847404627892432, 0.5847404627892432] (val bit-bit eşitlik (kart M5): referans 20261001-181730_H01_setfit_emrecan_offe_k2_s1 valfs_macro_f1 (seed 1; statistics.mean). Test kipi eğitim yolunu değiştirmez.) |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 val_macro_f1=0.4466 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 val_macro_f1=0.4459 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s0 val_macro_f1=0.5234 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 val_macro_f1=0.5171 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 val_macro_f1=0.477 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s0 val_macro_f1=0.3451 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 val_macro_f1=0.3604 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s0 val_macro_f1=0.5377 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 val_macro_f1=0.5219 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 val_macro_f1=0.5626 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s1 val_macro_f1=0.4997 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 val_macro_f1=0.4634 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s1 val_macro_f1=0.5199 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 val_macro_f1=0.4466 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 val_macro_f1=0.448 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s1 val_macro_f1=0.3208 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 val_macro_f1=0.4182 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 val_macro_f1=0.332 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s1 val_macro_f1=0.4597 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 val_macro_f1=0.4527 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 val_macro_f1=0.5071 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s0 valfs_macro_f1=0.6124 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 valfs_macro_f1=0.4202 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 valfs_macro_f1=0.3397 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s0 valfs_macro_f1=0.3497 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 valfs_macro_f1=0.3403 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s0 valfs_macro_f1=0.513 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 valfs_macro_f1=0.5008 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 valfs_macro_f1=0.5484 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s1 valfs_macro_f1=0.5847 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 valfs_macro_f1=0.3404 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s1 valfs_macro_f1=0.6248 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s1 valfs_macro_f1=0.2998 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 valfs_macro_f1=0.4102 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 valfs_macro_f1=0.3342 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s1 valfs_macro_f1=0.4845 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 valfs_macro_f1=0.4357 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 valfs_macro_f1=0.4963 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 egitim_sure_sn=0 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 egitim_sure_sn=6.12 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s0 egitim_sure_sn=39.56 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 egitim_sure_sn=41.24 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 egitim_sure_sn=41.21 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s0 egitim_sure_sn=10.77 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 egitim_sure_sn=9.01 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s0 egitim_sure_sn=34.74 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 egitim_sure_sn=36.75 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 egitim_sure_sn=38.18 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k2/s1 egitim_sure_sn=6.46 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 egitim_sure_sn=8.67 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_offe_k8/s1 egitim_sure_sn=41.31 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 egitim_sure_sn=0 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 egitim_sure_sn=29.81 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k2/s1 egitim_sure_sn=7.62 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 egitim_sure_sn=7.56 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 egitim_sure_sn=8.56 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H01_setfit_emrecan_tsat_k8/s1 egitim_sure_sn=37.28 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 egitim_sure_sn=37.54 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 egitim_sure_sn=38.86 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s0 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k2/s0 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s0 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s0 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s0 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s0 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s0 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k2/s1 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_offe_k8/s1 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_offe_k8/s1 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k2/s1 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k2/s1 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07_setfit_emrecan_etksiz_tsat_k8/s1 val_bitbit=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | test_H07R_setfit_emrecan_etkrast_tsat_k8/s1 val_bitbit=1 ∈ [1,1] |
