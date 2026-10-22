# Beklenti Kapısı — kuyruk `k4-t1-H01-p02` aşama 3 → **İHLAL — BÜYÜK KOŞUMA GEÇİLMEZ**
*2026-10-01 19:31* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t1-H01-p02.beklenti.json` · 20 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H01_setfit_emrecan_offe_k2 | 2 | 0.5922 | 0.5794, 0.6049 | 42.7 |
| H01_setfit_emrecan_tsat_k2 | 2 | 0.4773 | 0.5061, 0.4484 | 21.6 |
| H01_setfit_emrecan_offe_k4 | 2 | 0.5969 | 0.6014, 0.5925 | 55.2 |
| H01_setfit_emrecan_tsat_k4 | 2 | 0.4698 | 0.5285, 0.411 | 33.0 |
| H01_setfit_emrecan_offe_k8 | 2 | 0.6315 | 0.6293, 0.6338 | 79.7 |
| H01_setfit_emrecan_tsat_k8 | 2 | 0.5626 | 0.5534, 0.5718 | 51.3 |
| H01_setfit_emrecan_offe_k16 | 2 | 0.6515 | 0.6784, 0.6245 | 126.2 |
| H01_setfit_emrecan_tsat_k16 | 2 | 0.5455 | 0.5443, 0.5468 | 85.6 |
| H01_setfit_emrecan_offe_k32 | 2 | 0.6947 | 0.6956, 0.6937 | 230.2 |
| H01_setfit_emrecan_tsat_k32 | 2 | 0.5845 | 0.5774, 0.5916 | 158.1 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_offe_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_tsat_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_tsat_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_offe_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_tsat_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_offe_k32: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_tsat_k32: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | min_kosum | 20 başarılı koşum (en az 5) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k2: ort 0.5922 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🔴 İHLAL | aralik | H01_setfit_emrecan_offe_k2: ort 0.5922 ∉ [0.0, 0.58652] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.386520 (20261001-040423_baseline_setfit_mmpnet_offe_k2_s3, 20261001-044052_baseline_setfit_mmpnet_offe_k2_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k4: ort 0.5969 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k4: ort 0.5969 ∈ [0.0, 0.835889] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.635889 (20261001-040709_baseline_setfit_mmpnet_offe_k4_s3, 20261001-044348_baseline_setfit_mmpnet_offe_k4_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k8: ort 0.6315 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k8: ort 0.6315 ∈ [0.0, 0.800267] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.600267 (20261001-041039_baseline_setfit_mmpnet_offe_k8_s3, 20261001-044726_baseline_setfit_mmpnet_offe_k8_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k16: ort 0.6515 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k16: ort 0.6515 ∈ [0.0, 0.839081] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.639081 (20261001-041525_baseline_setfit_mmpnet_offe_k16_s3, 20261001-045239_baseline_setfit_mmpnet_offe_k16_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k32: ort 0.6947 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k32: ort 0.6947 ∈ [0.0, 0.841004] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.641004 (20261001-042642_baseline_setfit_mmpnet_offe_k32_s3, 20261001-050114_baseline_setfit_mmpnet_offe_k32_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k32: ort 0.6947 ∈ [0.541004, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.10 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [3, 4]: ort 0.641004.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k2: ort 0.4773 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k2: ort 0.4773 ∈ [0.0, 0.640675] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.440675 (20261001-040609_baseline_setfit_mmpnet_tsat_k2_s3, 20261001-044247_baseline_setfit_mmpnet_tsat_k2_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k4: ort 0.4698 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k4: ort 0.4698 ∈ [0.0, 0.672552] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.472552 (20261001-040919_baseline_setfit_mmpnet_tsat_k4_s3, 20261001-044605_baseline_setfit_mmpnet_tsat_k4_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k8: ort 0.5626 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k8: ort 0.5626 ∈ [0.0, 0.754507] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.554507 (20261001-041325_baseline_setfit_mmpnet_tsat_k8_s3, 20261001-045037_baseline_setfit_mmpnet_tsat_k8_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k16: ort 0.5455 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k16: ort 0.5455 ∈ [0.0, 0.733463] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.533463 (20261001-042329_baseline_setfit_mmpnet_tsat_k16_s3, 20261001-045736_baseline_setfit_mmpnet_tsat_k16_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k32: ort 0.5845 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k32: ort 0.5845 ∈ [0.0, 0.747336] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.547336 (20261001-043416_baseline_setfit_mmpnet_tsat_k32_s3, 20261001-050909_baseline_setfit_mmpnet_tsat_k32_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k32: ort 0.5845 ∈ [0.447336, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.10 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [3, 4]: ort 0.547336.) |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s3 egitim_sure_sn=8.77 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s3 egitim_sure_sn=7.8 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s3 egitim_sure_sn=22.88 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s3 egitim_sure_sn=19.02 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s3 egitim_sure_sn=39.48 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s3 egitim_sure_sn=36.85 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s3 egitim_sure_sn=84.25 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s3 egitim_sure_sn=71.34 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s3 egitim_sure_sn=193.3 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s3 egitim_sure_sn=136.5 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s4 egitim_sure_sn=13.88 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s4 egitim_sure_sn=7.82 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s4 egitim_sure_sn=25.37 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s4 egitim_sure_sn=19.15 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s4 egitim_sure_sn=57.52 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s4 egitim_sure_sn=37.54 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s4 egitim_sure_sn=104.5 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s4 egitim_sure_sn=71.16 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s4 egitim_sure_sn=195.1 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s4 egitim_sure_sn=150.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s3 val_macro_f1=0.461 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s3 val_macro_f1=0.5002 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s3 val_macro_f1=0.5061 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s3 val_macro_f1=0.5157 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s3 val_macro_f1=0.506 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s3 val_macro_f1=0.5402 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s3 val_macro_f1=0.5729 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s3 val_macro_f1=0.5364 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s3 val_macro_f1=0.6311 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s3 val_macro_f1=0.5477 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s4 val_macro_f1=0.5161 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s4 val_macro_f1=0.4418 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s4 val_macro_f1=0.5215 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s4 val_macro_f1=0.378 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s4 val_macro_f1=0.5383 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s4 val_macro_f1=0.5389 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s4 val_macro_f1=0.6071 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s4 val_macro_f1=0.5133 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s4 val_macro_f1=0.6315 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s4 val_macro_f1=0.5469 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s3 valfs_macro_f1=0.5794 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s3 valfs_macro_f1=0.5061 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s3 valfs_macro_f1=0.6014 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s3 valfs_macro_f1=0.5285 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s3 valfs_macro_f1=0.6293 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s3 valfs_macro_f1=0.5534 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s3 valfs_macro_f1=0.6784 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s3 valfs_macro_f1=0.5443 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s3 valfs_macro_f1=0.6956 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s3 valfs_macro_f1=0.5774 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s4 valfs_macro_f1=0.6049 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s4 valfs_macro_f1=0.4484 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s4 valfs_macro_f1=0.5925 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s4 valfs_macro_f1=0.411 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s4 valfs_macro_f1=0.6338 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s4 valfs_macro_f1=0.5718 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s4 valfs_macro_f1=0.6245 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s4 valfs_macro_f1=0.5468 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s4 valfs_macro_f1=0.6937 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s4 valfs_macro_f1=0.5916 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s3 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s3 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s3 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s3 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s3 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s3 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s3 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s3 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s3 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s3 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s4 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s4 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s4 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s4 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s4 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s4 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s4 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s4 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s4 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s4 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s3 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s3 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s3 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s3 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s3 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s3 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s3 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s3 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s3 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s3 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s4 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s4 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s4 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s4 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s4 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s4 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s4 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s4 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s4 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s4 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s3 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s3 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s3 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s3 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s3 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s3 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s3 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s3 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s3 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s3 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s4 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s4 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s4 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s4 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s4 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s4 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s4 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s4 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s4 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s4 govde_sozluk=3.2e+04 ∈ [32000,32000] |

## Yapılacak
1. Koşum kuyruğu durdu; sıradaki aşama başlatılmadı.
2. Her İHLAL için hata hipotezi kur (beklenti-ihlali.md): kurulum/veri yolu/seed/metrik hesabı.
3. Düzeltme sonra duman aşamasından yeniden; aynı kuyruk adı tekrar koşulmaz (`<ad>-v2`).
4. Beklenti yanlışsa: kaynağıyla düzelt (eşiği sonucu geçirmek için gevşetme yasak).
