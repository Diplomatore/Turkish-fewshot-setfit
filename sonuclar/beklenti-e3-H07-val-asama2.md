# Beklenti Kapısı — kuyruk `e3-H07-val` aşama 2 → **İHLAL — BÜYÜK KOŞUMA GEÇİLMEZ**
*2026-10-23 02:14* · metrik `valfs_macro_f1` (max) · beklenti: `e3-H07-val.beklenti.json` · 21 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H07_setfit_emrecan_etksiz_offe_k2 | 2 | 0.3369 | 0.3333, 0.3404 | 26.4 |
| H07R_setfit_emrecan_etkrast_offe_k2 | 2 | 0.3333 | 0.3333, 0.3333 | 24.9 |
| H07T_setfit_emrecan_etksiz_tamam_offe_k2 | 2 | 0.4206 | 0.3333, 0.5078 | 49.5 |
| H07_setfit_emrecan_etksiz_offe_k8 | 2 | 0.3768 | 0.4202, 0.3333 | 42.5 |
| H07R_setfit_emrecan_etkrast_offe_k8 | 2 | 0.3365 | 0.3397, 0.3333 | 68.2 |
| H07_setfit_emrecan_etksiz_tsat_k2 | 2 | 0.389 | 0.3678, 0.4102 | 22.8 |
| H07R_setfit_emrecan_etkrast_tsat_k2 | 2 | 0.3372 | 0.3403, 0.3342 | 22.8 |
| H07T_setfit_emrecan_etksiz_tamam_tsat_k2 | 2 | 0.4436 | 0.4388, 0.4485 | 42.9 |
| H07_setfit_emrecan_etksiz_tsat_k8 | 2 | 0.4682 | 0.5008, 0.4357 | 51.0 |
| H07R_setfit_emrecan_etkrast_tsat_k8 | 2 | 0.5223 | 0.5484, 0.4963 | 52.6 |
| H07T_setfit_emrecan_etksiz_tamam_offe_k8 | 1 | 0.3333 | 0.3333 | 98.1 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 21 başarılı koşum (en az 21) |
| 🟢 OK | farkli_seedler_farkli | H07_setfit_emrecan_etksiz_offe_k2: seed'ler farklı |
| 🔴 İHLAL | farkli_seedler_farkli | H07R_setfit_emrecan_etkrast_offe_k2: 2 seed bit-bit aynı → seed bağlanmamış |
| 🟢 OK | farkli_seedler_farkli | H07T_setfit_emrecan_etksiz_tamam_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H07_setfit_emrecan_etksiz_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H07R_setfit_emrecan_etkrast_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H07_setfit_emrecan_etksiz_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H07R_setfit_emrecan_etkrast_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H07T_setfit_emrecan_etksiz_tamam_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H07_setfit_emrecan_etksiz_tsat_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H07R_setfit_emrecan_etkrast_tsat_k8: seed'ler farklı |
| 🔴 İHLAL | kollar_farkli | plasebo kol: [('H07R_setfit_emrecan_etkrast_offe_k2', 'H07T_setfit_emrecan_etksiz_tamam_offe_k8'), ('H07_setfit_emrecan_etksiz_offe_k8', 'H07T_setfit_emrecan_etksiz_tamam_offe_k8'), ('H07R_setfit_emrecan_etkrast_offe_k8', 'H07T_setfit_emrecan_etksiz_tamam_offe_k8')] |
| 🟢 OK | aralik | H07_setfit_emrecan_etksiz_offe_k2: ort 0.3369 ∈ [0.333, 0.8] (alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)) |
| 🟢 OK | aralik | H07R_setfit_emrecan_etkrast_offe_k2: ort 0.3333 ∈ [0.333, 0.8] (alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)) |
| 🟢 OK | aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2: ort 0.4206 ∈ [0.333, 0.8] (alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)) |
| 🟢 OK | aralik | H07_setfit_emrecan_etksiz_offe_k8: ort 0.3768 ∈ [0.333, 0.8] (alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)) |
| 🟢 OK | aralik | H07R_setfit_emrecan_etkrast_offe_k8: ort 0.3365 ∈ [0.333, 0.8] (alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)) |
| 🟢 OK | aralik | H07_setfit_emrecan_etksiz_tsat_k2: ort 0.389 ∈ [0.167, 0.7] (alt: en kötü sabit tahmincinin dengeli valfs (100/100/100) makro-F1'i 0.167 — kart H07 beklenti taslağı (tüm k; H01'in k≥4 alt sınırı 0.276 kullanılmaz, eksik sınıf meşru). üst: kart 'SOTA tavanı' TSAT ≥ 0.70 → KIRMIZI (H01–H06a beklentileriyle aynı çıpa)) |
| 🟢 OK | aralik | H07R_setfit_emrecan_etkrast_tsat_k2: ort 0.3372 ∈ [0.167, 0.7] (alt: en kötü sabit tahmincinin dengeli valfs (100/100/100) makro-F1'i 0.167 — kart H07 beklenti taslağı (tüm k; H01'in k≥4 alt sınırı 0.276 kullanılmaz, eksik sınıf meşru). üst: kart 'SOTA tavanı' TSAT ≥ 0.70 → KIRMIZI (H01–H06a beklentileriyle aynı çıpa)) |
| 🟢 OK | aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2: ort 0.4436 ∈ [0.167, 0.7] (alt: en kötü sabit tahmincinin dengeli valfs (100/100/100) makro-F1'i 0.167 — kart H07 beklenti taslağı (tüm k; H01'in k≥4 alt sınırı 0.276 kullanılmaz, eksik sınıf meşru). üst: kart 'SOTA tavanı' TSAT ≥ 0.70 → KIRMIZI (H01–H06a beklentileriyle aynı çıpa)) |
| 🟢 OK | aralik | H07_setfit_emrecan_etksiz_tsat_k8: ort 0.4682 ∈ [0.167, 0.7] (alt: en kötü sabit tahmincinin dengeli valfs (100/100/100) makro-F1'i 0.167 — kart H07 beklenti taslağı (tüm k; H01'in k≥4 alt sınırı 0.276 kullanılmaz, eksik sınıf meşru). üst: kart 'SOTA tavanı' TSAT ≥ 0.70 → KIRMIZI (H01–H06a beklentileriyle aynı çıpa)) |
| 🟢 OK | aralik | H07R_setfit_emrecan_etkrast_tsat_k8: ort 0.5223 ∈ [0.167, 0.7] (alt: en kötü sabit tahmincinin dengeli valfs (100/100/100) makro-F1'i 0.167 — kart H07 beklenti taslağı (tüm k; H01'in k≥4 alt sınırı 0.276 kullanılmaz, eksik sınıf meşru). üst: kart 'SOTA tavanı' TSAT ≥ 0.70 → KIRMIZI (H01–H06a beklentileriyle aynı çıpa)) |
| 🟢 OK | aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8: ort 0.3333 ∈ [0.333, 0.8] (alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)) |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 kshot_gecerli_etiketsiz=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 etiket_kor_test=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 metrik_sinif_tam=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 secim_gomme_dogru=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 val_macro_f1=0.4466 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 val_macro_f1=0.4459 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 val_macro_f1=0.4466 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 val_macro_f1=0.5171 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 val_macro_f1=0.477 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 val_macro_f1=0.4142 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 val_macro_f1=0.3604 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 val_macro_f1=0.4603 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 val_macro_f1=0.5219 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 val_macro_f1=0.5626 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 val_macro_f1=0.4634 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 val_macro_f1=0.4466 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 val_macro_f1=0.5312 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 val_macro_f1=0.4466 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 val_macro_f1=0.448 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 val_macro_f1=0.4466 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 val_macro_f1=0.4182 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 val_macro_f1=0.332 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 val_macro_f1=0.465 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 val_macro_f1=0.4527 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 val_macro_f1=0.5071 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 valfs_macro_f1=0.4202 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 valfs_macro_f1=0.3397 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 valfs_macro_f1=0.3678 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 valfs_macro_f1=0.3403 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 valfs_macro_f1=0.4388 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 valfs_macro_f1=0.5008 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 valfs_macro_f1=0.5484 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 valfs_macro_f1=0.3404 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 valfs_macro_f1=0.5078 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 valfs_macro_f1=0.3333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 valfs_macro_f1=0.4102 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 valfs_macro_f1=0.3342 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 valfs_macro_f1=0.4485 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 valfs_macro_f1=0.4357 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 valfs_macro_f1=0.4963 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s0 egitim_sure_sn=0 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s0 egitim_sure_sn=6.12 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s0 egitim_sure_sn=25.81 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s0 egitim_sure_sn=41.04 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s0 egitim_sure_sn=41.25 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s0 egitim_sure_sn=9.3 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s0 egitim_sure_sn=9.06 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s0 egitim_sure_sn=11.57 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s0 egitim_sure_sn=36.54 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s0 egitim_sure_sn=38.14 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k2/s1 egitim_sure_sn=8.68 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k2/s1 egitim_sure_sn=0 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k2/s1 egitim_sure_sn=10.31 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_offe_k8/s1 egitim_sure_sn=0 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_offe_k8/s1 egitim_sure_sn=29.58 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_offe_k8/s1 egitim_sure_sn=66.41 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k2/s1 egitim_sure_sn=7.7 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k2/s1 egitim_sure_sn=8.62 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07T_setfit_emrecan_etksiz_tamam_tsat_k2/s1 egitim_sure_sn=43.84 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07_setfit_emrecan_etksiz_tsat_k8/s1 egitim_sure_sn=37.48 ∈ [0,900] |
| 🟢 OK | ikincil_aralik | H07R_setfit_emrecan_etkrast_tsat_k8/s1 egitim_sure_sn=38.87 ∈ [0,900] |

## Yapılacak
1. Koşum kuyruğu durdu; sıradaki aşama başlatılmadı.
2. Her İHLAL için hata hipotezi kur (beklenti-ihlali.md): kurulum/veri yolu/seed/metrik hesabı.
3. Düzeltme sonra duman aşamasından yeniden; aynı kuyruk adı tekrar koşulmaz (`<ad>-v2`).
4. Beklenti yanlışsa: kaynağıyla düzelt (eşiği sonucu geçirmek için gevşetme yasak).
