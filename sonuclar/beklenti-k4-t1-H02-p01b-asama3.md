# Beklenti Kapısı — kuyruk `k4-t1-H02-p01b` aşama 3 → **İHLAL — BÜYÜK KOŞUMA GEÇİLMEZ**
*2026-10-01 20:25* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t1-H02-p01b.beklenti.json` · 22 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H02_setfit_mmpnet_kmeans_offe_k4 | 3 | 0.5703 | 0.5308, 0.5176, 0.6624 | 50.5 |
| H02_setfit_mmpnet_kmeans_tsat_k4 | 3 | 0.48 | 0.4341, 0.5352, 0.4707 | 36.3 |
| H02_setfit_mmpnet_kmeans_offe_k16 | 3 | 0.6809 | 0.6749, 0.643, 0.7247 | 124.7 |
| H02_setfit_mmpnet_kmeans_tsat_k16 | 3 | 0.554 | 0.545, 0.5748, 0.5422 | 93.7 |
| H02_setfit_mmpnet_kmeans_offe_k32 | 3 | 0.6676 | 0.625, 0.7, 0.6779 | 257.1 |
| H02_setfit_mmpnet_kmeans_tsat_k32 | 3 | 0.5729 | 0.5565, 0.5737, 0.5885 | 190.7 |
| H02_setfit_mmpnet_kmeans_offe_k2 | 1 | 0.5469 | 0.5469 | 42.0 |
| H02_setfit_mmpnet_kmeans_tsat_k2 | 1 | 0.4351 | 0.4351 | 24.0 |
| H02_setfit_mmpnet_kmeans_offe_k8 | 1 | 0.669 | 0.669 | 70.9 |
| H02_setfit_mmpnet_kmeans_tsat_k8 | 1 | 0.4908 | 0.4908 | 59.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_offe_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_tsat_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_offe_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_tsat_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_offe_k32: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_setfit_mmpnet_kmeans_tsat_k32: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | min_kosum | 22 başarılı koşum (en az 5) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k2: ort 0.5469 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k2: ort 0.5469 ∈ [0.0, 0.713197] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.573197 (20261001-033051_baseline_setfit_mmpnet_offe_k2_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k4: ort 0.5703 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k4: ort 0.5703 ∈ [0.0, 0.664508] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.524508 (20261001-023714_baseline_setfit_mmpnet_offe_k4_s0, 20261001-030437_baseline_setfit_mmpnet_offe_k4_s1, 20261001-033341_baseline_setfit_mmpnet_offe_k4_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k8: ort 0.669 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k8: ort 0.669 ∈ [0.0, 0.809967] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.669967 (20261001-033703_baseline_setfit_mmpnet_offe_k8_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k16: ort 0.6809 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k16: ort 0.6809 ∈ [0.0, 0.755149] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.615149 (20261001-024048_baseline_setfit_mmpnet_offe_k16_s0, 20261001-030807_baseline_setfit_mmpnet_offe_k16_s1, 20261001-034207_baseline_setfit_mmpnet_offe_k16_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k32: ort 0.6676 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k32: ort 0.6676 ∈ [0.0, 0.795717] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.655717 (20261001-024904_baseline_setfit_mmpnet_offe_k32_s0, 20261001-031610_baseline_setfit_mmpnet_offe_k32_s1, 20261001-035022_baseline_setfit_mmpnet_offe_k32_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_offe_k32: ort 0.6676 ∈ [0.555717, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.10 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [0, 1, 2]: ort 0.655717.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k2: ort 0.4351 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🔴 İHLAL | aralik | H02_setfit_mmpnet_kmeans_tsat_k2: ort 0.4351 ∉ [0.0, 0.404754] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.264754 (20261001-033240_baseline_setfit_mmpnet_tsat_k2_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k4: ort 0.48 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k4: ort 0.48 ∈ [0.0, 0.504926] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.364926 (20261001-023926_baseline_setfit_mmpnet_tsat_k4_s0, 20261001-030649_baseline_setfit_mmpnet_tsat_k4_s1, 20261001-033543_baseline_setfit_mmpnet_tsat_k4_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k8: ort 0.4908 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k8: ort 0.4908 ∈ [0.0, 0.640273] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.500273 (20261001-034000_baseline_setfit_mmpnet_tsat_k8_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k16: ort 0.554 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k16: ort 0.554 ∈ [0.0, 0.65737] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.517370 (20261001-024513_baseline_setfit_mmpnet_tsat_k16_s0, 20261001-031223_baseline_setfit_mmpnet_tsat_k16_s1, 20261001-034642_baseline_setfit_mmpnet_tsat_k16_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k32: ort 0.5729 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H02 beklenti taslağı)) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k32: ort 0.5729 ∈ [0.0, 0.683729] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.14 = kart eşiği +0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.543729 (20261001-025719_baseline_setfit_mmpnet_tsat_k32_s0, 20261001-032357_baseline_setfit_mmpnet_tsat_k32_s1, 20261001-035738_baseline_setfit_mmpnet_tsat_k32_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H02_setfit_mmpnet_kmeans_tsat_k32: ort 0.5729 ∈ [0.443729, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.10 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [0, 1, 2]: ort 0.543729.) |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s0 egitim_sure_sn=15.69 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s0 egitim_sure_sn=22.37 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s0 egitim_sure_sn=90.35 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s0 egitim_sure_sn=67.27 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s0 egitim_sure_sn=193.4 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s0 egitim_sure_sn=157.5 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s1 egitim_sure_sn=16.19 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s1 egitim_sure_sn=22.07 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s1 egitim_sure_sn=92.99 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s1 egitim_sure_sn=84.31 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s1 egitim_sure_sn=213.9 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s1 egitim_sure_sn=186.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s2 egitim_sure_sn=9.36 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s2 egitim_sure_sn=9.16 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s2 egitim_sure_sn=20.55 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s2 egitim_sure_sn=20.73 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s2 egitim_sure_sn=36.03 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s2 egitim_sure_sn=43.76 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s2 egitim_sure_sn=83.73 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s2 egitim_sure_sn=79.48 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s2 egitim_sure_sn=238.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s2 egitim_sure_sn=175.9 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s0 val_macro_f1=0.498 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s0 val_macro_f1=0.3838 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s0 val_macro_f1=0.5939 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s0 val_macro_f1=0.5052 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s0 val_macro_f1=0.5995 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s0 val_macro_f1=0.5614 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s1 val_macro_f1=0.4851 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s1 val_macro_f1=0.5104 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s1 val_macro_f1=0.6034 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s1 val_macro_f1=0.54 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s1 val_macro_f1=0.6464 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s1 val_macro_f1=0.5459 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s2 val_macro_f1=0.4432 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s2 val_macro_f1=0.4003 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s2 val_macro_f1=0.577 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s2 val_macro_f1=0.4157 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s2 val_macro_f1=0.5809 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s2 val_macro_f1=0.4701 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s2 val_macro_f1=0.6399 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s2 val_macro_f1=0.5255 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s2 val_macro_f1=0.5896 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s2 val_macro_f1=0.5345 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s0 valfs_macro_f1=0.5308 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s0 valfs_macro_f1=0.4341 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s0 valfs_macro_f1=0.6749 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s0 valfs_macro_f1=0.545 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s0 valfs_macro_f1=0.625 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s0 valfs_macro_f1=0.5565 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s1 valfs_macro_f1=0.5176 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s1 valfs_macro_f1=0.5352 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s1 valfs_macro_f1=0.643 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s1 valfs_macro_f1=0.5748 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s1 valfs_macro_f1=0.7 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s1 valfs_macro_f1=0.5737 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s2 valfs_macro_f1=0.5469 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s2 valfs_macro_f1=0.4351 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s2 valfs_macro_f1=0.6624 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s2 valfs_macro_f1=0.4707 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s2 valfs_macro_f1=0.669 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s2 valfs_macro_f1=0.4908 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s2 valfs_macro_f1=0.7247 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s2 valfs_macro_f1=0.5422 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s2 valfs_macro_f1=0.6779 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s2 valfs_macro_f1=0.5885 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s2 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s2 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s2 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s2 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s2 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s2 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s2 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s2 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s2 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s2 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s0 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s0 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s0 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s0 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s0 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s0 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s1 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s1 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s1 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s1 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s1 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s1 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k2/s2 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k2/s2 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k4/s2 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k4/s2 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k8/s2 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k8/s2 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k16/s2 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k16/s2 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_offe_k32/s2 secim_bos_kume_doldurma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_setfit_mmpnet_kmeans_tsat_k32/s2 secim_bos_kume_doldurma=0 ∈ [0,0] |

## Yapılacak
1. Koşum kuyruğu durdu; sıradaki aşama başlatılmadı.
2. Her İHLAL için hata hipotezi kur (beklenti-ihlali.md): kurulum/veri yolu/seed/metrik hesabı.
3. Düzeltme sonra duman aşamasından yeniden; aynı kuyruk adı tekrar koşulmaz (`<ad>-v2`).
4. Beklenti yanlışsa: kaynağıyla düzelt (eşiği sonucu geçirmek için gevşetme yasak).
