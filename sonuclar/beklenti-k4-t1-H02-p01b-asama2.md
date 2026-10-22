# Beklenti Kapısı — kuyruk `k4-t1-H02-p01b` aşama 2 → **GEÇTİ**
*2026-10-01 19:42* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t1-H02-p01b.beklenti.json` · 8 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H02_setfit_mmpnet_kmeans_offe_k2 | 2 | 0.5661 | 0.5198, 0.6124 | 40.8 |
| H02_setfit_mmpnet_kmeans_tsat_k2 | 2 | 0.413 | 0.3887, 0.4374 | 22.1 |
| H02_setfit_mmpnet_kmeans_offe_k8 | 2 | 0.5534 | 0.6038, 0.5031 | 76.8 |
| H02_setfit_mmpnet_kmeans_tsat_k8 | 2 | 0.514 | 0.5307, 0.4973 | 54.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_tsat_k8: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k2: ort 0.5661 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k2: ort 0.5661 ∈ [0.0, 0.640665] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.500665 (20261001-022203_baseline_setfit_mmpnet_offe_k2_s0, 20261001-022940_baseline_setfit_mmpnet_offe_k2_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k8: ort 0.5534 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k8: ort 0.5534 ∈ [0.0, 0.772193] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.632193 (20261001-022457_baseline_setfit_mmpnet_offe_k8_s0, 20261001-023224_baseline_setfit_mmpnet_offe_k8_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k2: ort 0.413 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k2: ort 0.413 ∈ [0.0, 0.511717] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.371717 (20261001-022353_baseline_setfit_mmpnet_tsat_k2_s0, 20261001-023123_baseline_setfit_mmpnet_tsat_k2_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k8: ort 0.514 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k8: ort 0.514 ∈ [0.0, 0.57222] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.432220 (20261001-022743_baseline_setfit_mmpnet_tsat_k8_s0, 20261001-023509_baseline_setfit_mmpnet_tsat_k8_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s0 egitim_sure_sn=8.71 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s0 egitim_sure_sn=7.34 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s0 egitim_sure_sn=43.8 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s0 egitim_sure_sn=42.47 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s1 egitim_sure_sn=9.4 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s1 egitim_sure_sn=10.31 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s1 egitim_sure_sn=45.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s1 egitim_sure_sn=39.9 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s0 val_macro_f1=0.5169 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s0 val_macro_f1=0.3604 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s0 val_macro_f1=0.5474 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s0 val_macro_f1=0.5245 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s1 val_macro_f1=0.5947 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s1 val_macro_f1=0.437 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s1 val_macro_f1=0.4928 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s1 val_macro_f1=0.5041 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s0 valfs_macro_f1=0.5198 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s0 valfs_macro_f1=0.3887 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s0 valfs_macro_f1=0.6038 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s0 valfs_macro_f1=0.5307 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s1 valfs_macro_f1=0.6124 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s1 valfs_macro_f1=0.4374 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s1 valfs_macro_f1=0.5031 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s1 valfs_macro_f1=0.4973 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s0 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s0 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s0 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s0 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s1 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s1 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s1 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s1 secim_bos_kume_doldurma=0 ∈ [0,0] |
