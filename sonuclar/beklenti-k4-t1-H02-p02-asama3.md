# Beklenti Kapısı — kuyruk `k4-t1-H02-p02` aşama 3 → **İHLAL — BÜYÜK KOŞUMA GEÇİLMEZ**
*2026-10-01 21:02* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t1-H02-p02.beklenti.json` · 20 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H02_setfit_mmpnet_kmeans_offe_k2 | 2 | 0.6294 | 0.6394, 0.6194 | 51.0 |
| H02_setfit_mmpnet_kmeans_tsat_k2 | 2 | 0.4327 | 0.4191, 0.4462 | 29.8 |
| H02_setfit_mmpnet_kmeans_offe_k4 | 2 | 0.6399 | 0.5798, 0.7 | 63.5 |
| H02_setfit_mmpnet_kmeans_tsat_k4 | 2 | 0.4739 | 0.4792, 0.4686 | 39.1 |
| H02_setfit_mmpnet_kmeans_offe_k8 | 2 | 0.6344 | 0.6153, 0.6535 | 88.9 |
| H02_setfit_mmpnet_kmeans_tsat_k8 | 2 | 0.535 | 0.5363, 0.5337 | 58.0 |
| H02_setfit_mmpnet_kmeans_offe_k16 | 2 | 0.6436 | 0.6394, 0.6477 | 147.1 |
| H02_setfit_mmpnet_kmeans_tsat_k16 | 2 | 0.5823 | 0.5626, 0.602 | 92.9 |
| H02_setfit_mmpnet_kmeans_offe_k32 | 2 | 0.6597 | 0.6494, 0.67 | 251.5 |
| H02_setfit_mmpnet_kmeans_tsat_k32 | 2 | 0.6066 | 0.5973, 0.616 | 191.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_offe_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_tsat_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_tsat_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_offe_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_tsat_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_offe_k32: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_tsat_k32: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | min_kosum | 20 başarılı koşum (en az 5) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k2: ort 0.6294 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🔴 İHLAL | aralik | H02_setfit_mmpnet_kmeans_offe_k2: ort 0.6294 ∉ [0.0, 0.52652] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.386520 (20261001-040423_baseline_setfit_mmpnet_offe_k2_s3, 20261001-044052_baseline_setfit_mmpnet_offe_k2_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k4: ort 0.6399 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k4: ort 0.6399 ∈ [0.0, 0.775889] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.635889 (20261001-040709_baseline_setfit_mmpnet_offe_k4_s3, 20261001-044348_baseline_setfit_mmpnet_offe_k4_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k8: ort 0.6344 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k8: ort 0.6344 ∈ [0.0, 0.740267] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.600267 (20261001-041039_baseline_setfit_mmpnet_offe_k8_s3, 20261001-044726_baseline_setfit_mmpnet_offe_k8_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k16: ort 0.6436 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k16: ort 0.6436 ∈ [0.0, 0.779081] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.639081 (20261001-041525_baseline_setfit_mmpnet_offe_k16_s3, 20261001-045239_baseline_setfit_mmpnet_offe_k16_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k32: ort 0.6597 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k32: ort 0.6597 ∈ [0.0, 0.781004] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.641004 (20261001-042642_baseline_setfit_mmpnet_offe_k32_s3, 20261001-050114_baseline_setfit_mmpnet_offe_k32_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k32: ort 0.6597 ∈ [0.541004, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.10 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [3, 4]: ort 0.641004.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k2: ort 0.4327 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k2: ort 0.4327 ∈ [0.0, 0.580675] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.440675 (20261001-040609_baseline_setfit_mmpnet_tsat_k2_s3, 20261001-044247_baseline_setfit_mmpnet_tsat_k2_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k4: ort 0.4739 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k4: ort 0.4739 ∈ [0.0, 0.612552] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.472552 (20261001-040919_baseline_setfit_mmpnet_tsat_k4_s3, 20261001-044605_baseline_setfit_mmpnet_tsat_k4_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k8: ort 0.535 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k8: ort 0.535 ∈ [0.0, 0.694507] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.554507 (20261001-041325_baseline_setfit_mmpnet_tsat_k8_s3, 20261001-045037_baseline_setfit_mmpnet_tsat_k8_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k16: ort 0.5823 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k16: ort 0.5823 ∈ [0.0, 0.673463] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.533463 (20261001-042329_baseline_setfit_mmpnet_tsat_k16_s3, 20261001-045736_baseline_setfit_mmpnet_tsat_k16_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k32: ort 0.6066 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k32: ort 0.6066 ∈ [0.0, 0.687336] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.547336 (20261001-043416_baseline_setfit_mmpnet_tsat_k32_s3, 20261001-050909_baseline_setfit_mmpnet_tsat_k32_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k32: ort 0.6066 ∈ [0.447336, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.10 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [3, 4]: ort 0.547336.) |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s3 egitim_sure_sn=14.01 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s3 egitim_sure_sn=10.71 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s3 egitim_sure_sn=25.89 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s3 egitim_sure_sn=18.61 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s3 egitim_sure_sn=48.13 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s3 egitim_sure_sn=40.43 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s3 egitim_sure_sn=114.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s3 egitim_sure_sn=81.06 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s3 egitim_sure_sn=237.8 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s3 egitim_sure_sn=168.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s4 egitim_sure_sn=18.86 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s4 egitim_sure_sn=12.47 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s4 egitim_sure_sn=31.36 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s4 egitim_sure_sn=21.83 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s4 egitim_sure_sn=59.75 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s4 egitim_sure_sn=40.9 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s4 egitim_sure_sn=97.36 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s4 egitim_sure_sn=75.53 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s4 egitim_sure_sn=181.6 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s4 egitim_sure_sn=182.4 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s3 val_macro_f1=0.5454 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s3 val_macro_f1=0.4282 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s3 val_macro_f1=0.5614 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s3 val_macro_f1=0.4607 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s3 val_macro_f1=0.6228 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s3 val_macro_f1=0.521 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s3 val_macro_f1=0.5895 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s3 val_macro_f1=0.5186 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s3 val_macro_f1=0.6237 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s3 val_macro_f1=0.5597 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s4 val_macro_f1=0.5396 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s4 val_macro_f1=0.4408 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s4 val_macro_f1=0.6236 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s4 val_macro_f1=0.4693 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s4 val_macro_f1=0.5934 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s4 val_macro_f1=0.53 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s4 val_macro_f1=0.6179 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s4 val_macro_f1=0.5589 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s4 val_macro_f1=0.6233 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s4 val_macro_f1=0.5865 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s3 valfs_macro_f1=0.6394 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s3 valfs_macro_f1=0.4191 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s3 valfs_macro_f1=0.5798 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s3 valfs_macro_f1=0.4792 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s3 valfs_macro_f1=0.6153 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s3 valfs_macro_f1=0.5363 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s3 valfs_macro_f1=0.6394 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s3 valfs_macro_f1=0.5626 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s3 valfs_macro_f1=0.6494 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s3 valfs_macro_f1=0.5973 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s4 valfs_macro_f1=0.6194 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s4 valfs_macro_f1=0.4462 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s4 valfs_macro_f1=0.7 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s4 valfs_macro_f1=0.4686 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s4 valfs_macro_f1=0.6535 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s4 valfs_macro_f1=0.5337 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s4 valfs_macro_f1=0.6477 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s4 valfs_macro_f1=0.602 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s4 valfs_macro_f1=0.67 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s4 valfs_macro_f1=0.616 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s3 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s3 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s3 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s3 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s3 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s3 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s3 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s3 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s3 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s3 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s4 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s4 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s4 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s4 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s4 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s4 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s4 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s4 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s4 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s4 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s3 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s3 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s3 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s3 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s3 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s3 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s3 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s3 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s3 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s3 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s4 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s4 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s4 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s4 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s4 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s4 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s4 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s4 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s4 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s4 secim_bos_kume_doldurma=0 ∈ [0,0] |

## Yapılacak
1. Koşum kuyruğu durdu; sıradaki aşama başlatılmadı.
2. Her İHLAL için hata hipotezi kur (beklenti-ihlali.md): kurulum/veri yolu/seed/metrik hesabı.
3. Düzeltme sonra duman aşamasından yeniden; aynı kuyruk adı tekrar koşulmaz (`<ad>-v2`).
4. Beklenti yanlışsa: kaynağıyla düzelt (eşiği sonucu geçirmek için gevşetme yasak).
