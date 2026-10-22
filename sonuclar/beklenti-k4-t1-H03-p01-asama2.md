# Beklenti Kapısı — kuyruk `k4-t1-H03-p01` aşama 2 → **GEÇTİ**
*2026-10-01 21:13* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t1-H03-p01.beklenti.json` · 8 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H03_setfit_mmpnet_metasil_offe_k2 | 2 | 0.5168 | 0.6086, 0.425 | 45.0 |
| H03_setfit_mmpnet_metasil_tsat_k2 | 2 | 0.3399 | 0.3076, 0.3723 | 34.1 |
| H03_setfit_mmpnet_metasil_offe_k8 | 2 | 0.603 | 0.5987, 0.6073 | 84.5 |
| H03_setfit_mmpnet_metasil_tsat_k8 | 2 | 0.4454 | 0.4509, 0.4398 | 64.3 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_tsat_k8: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k2: ort 0.5168 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k2: ort 0.5168 ∈ [0.0, 0.600665] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.500665 (20261001-022203_baseline_setfit_mmpnet_offe_k2_s0, 20261001-022940_baseline_setfit_mmpnet_offe_k2_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k8: ort 0.603 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k8: ort 0.603 ∈ [0.0, 0.732193] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.632193 (20261001-022457_baseline_setfit_mmpnet_offe_k8_s0, 20261001-023224_baseline_setfit_mmpnet_offe_k8_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k2: ort 0.3399 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k2: ort 0.3399 ∈ [0.0, 0.471717] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.371717 (20261001-022353_baseline_setfit_mmpnet_tsat_k2_s0, 20261001-023123_baseline_setfit_mmpnet_tsat_k2_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k8: ort 0.4454 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k8: ort 0.4454 ∈ [0.0, 0.53222] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.432220 (20261001-022743_baseline_setfit_mmpnet_tsat_k8_s0, 20261001-023509_baseline_setfit_mmpnet_tsat_k8_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s0 egitim_sure_sn=14.93 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s0 egitim_sure_sn=12.68 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s0 egitim_sure_sn=47.12 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s0 egitim_sure_sn=38.61 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s1 egitim_sure_sn=9.48 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s1 egitim_sure_sn=13.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s1 egitim_sure_sn=40.51 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s1 egitim_sure_sn=46.14 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s0 val_macro_f1=0.5106 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s0 val_macro_f1=0.3433 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s0 val_macro_f1=0.4827 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s0 val_macro_f1=0.4546 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s1 val_macro_f1=0.5598 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s1 val_macro_f1=0.3808 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s1 val_macro_f1=0.6015 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s1 val_macro_f1=0.4249 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s0 valfs_macro_f1=0.6086 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s0 valfs_macro_f1=0.3076 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s0 valfs_macro_f1=0.5987 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s0 valfs_macro_f1=0.4509 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s1 valfs_macro_f1=0.425 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s1 valfs_macro_f1=0.3723 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s1 valfs_macro_f1=0.6073 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s1 valfs_macro_f1=0.4398 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s0 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s0 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s0 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s0 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s1 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s1 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s1 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s1 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s0 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s0 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s0 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s0 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s1 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s1 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s1 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s1 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s1 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s1 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s1 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s1 kshot_ayni_ebeveyn=1 ∈ [1,1] |
