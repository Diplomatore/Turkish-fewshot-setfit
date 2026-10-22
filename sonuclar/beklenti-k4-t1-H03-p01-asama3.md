# Beklenti Kapısı — kuyruk `k4-t1-H03-p01` aşama 3 → **GEÇTİ**
*2026-10-01 21:56* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t1-H03-p01.beklenti.json` · 22 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H03_setfit_mmpnet_metasil_offe_k4 | 3 | 0.4913 | 0.5773, 0.4347, 0.4621 | 60.2 |
| H03_setfit_mmpnet_metasil_tsat_k4 | 3 | 0.3862 | 0.3802, 0.4385, 0.34 | 38.9 |
| H03_setfit_mmpnet_metasil_offe_k16 | 3 | 0.6203 | 0.5832, 0.6089, 0.6688 | 127.2 |
| H03_setfit_mmpnet_metasil_tsat_k16 | 3 | 0.511 | 0.4808, 0.5163, 0.536 | 95.9 |
| H03_setfit_mmpnet_metasil_offe_k32 | 3 | 0.6516 | 0.6471, 0.6535, 0.6542 | 238.6 |
| H03_setfit_mmpnet_metasil_tsat_k32 | 3 | 0.5696 | 0.5715, 0.5951, 0.5423 | 190.7 |
| H03_setfit_mmpnet_metasil_offe_k2 | 1 | 0.5146 | 0.5146 | 40.4 |
| H03_setfit_mmpnet_metasil_tsat_k2 | 1 | 0.271 | 0.271 | 23.5 |
| H03_setfit_mmpnet_metasil_offe_k8 | 1 | 0.6418 | 0.6418 | 76.0 |
| H03_setfit_mmpnet_metasil_tsat_k8 | 1 | 0.5235 | 0.5235 | 53.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_offe_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_tsat_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_offe_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_tsat_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_offe_k32: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_tsat_k32: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | min_kosum | 22 başarılı koşum (en az 5) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k2: ort 0.5146 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k2: ort 0.5146 ∈ [0.0, 0.673197] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.573197 (20261001-033051_baseline_setfit_mmpnet_offe_k2_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k4: ort 0.4913 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k4: ort 0.4913 ∈ [0.0, 0.624508] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.524508 (20261001-023714_baseline_setfit_mmpnet_offe_k4_s0, 20261001-030437_baseline_setfit_mmpnet_offe_k4_s1, 20261001-033341_baseline_setfit_mmpnet_offe_k4_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k8: ort 0.6418 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k8: ort 0.6418 ∈ [0.0, 0.769967] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.669967 (20261001-033703_baseline_setfit_mmpnet_offe_k8_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k16: ort 0.6203 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k16: ort 0.6203 ∈ [0.0, 0.715149] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.615149 (20261001-024048_baseline_setfit_mmpnet_offe_k16_s0, 20261001-030807_baseline_setfit_mmpnet_offe_k16_s1, 20261001-034207_baseline_setfit_mmpnet_offe_k16_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k32: ort 0.6516 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k32: ort 0.6516 ∈ [0.0, 0.755717] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.655717 (20261001-024904_baseline_setfit_mmpnet_offe_k32_s0, 20261001-031610_baseline_setfit_mmpnet_offe_k32_s1, 20261001-035022_baseline_setfit_mmpnet_offe_k32_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k32: ort 0.6516 ∈ [0.575717, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.08 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [0, 1, 2]: ort 0.655717.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k2: ort 0.271 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k2: ort 0.271 ∈ [0.0, 0.364754] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.264754 (20261001-033240_baseline_setfit_mmpnet_tsat_k2_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k4: ort 0.3862 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k4: ort 0.3862 ∈ [0.0, 0.464926] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.364926 (20261001-023926_baseline_setfit_mmpnet_tsat_k4_s0, 20261001-030649_baseline_setfit_mmpnet_tsat_k4_s1, 20261001-033543_baseline_setfit_mmpnet_tsat_k4_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k8: ort 0.5235 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k8: ort 0.5235 ∈ [0.0, 0.600273] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.500273 (20261001-034000_baseline_setfit_mmpnet_tsat_k8_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k16: ort 0.511 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k16: ort 0.511 ∈ [0.0, 0.61737] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.517370 (20261001-024513_baseline_setfit_mmpnet_tsat_k16_s0, 20261001-031223_baseline_setfit_mmpnet_tsat_k16_s1, 20261001-034642_baseline_setfit_mmpnet_tsat_k16_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k32: ort 0.5696 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k32: ort 0.5696 ∈ [0.0, 0.643729] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.543729 (20261001-025719_baseline_setfit_mmpnet_tsat_k32_s0, 20261001-032357_baseline_setfit_mmpnet_tsat_k32_s1, 20261001-035738_baseline_setfit_mmpnet_tsat_k32_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k32: ort 0.5696 ∈ [0.463729, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.08 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [0, 1, 2]: ort 0.543729.) |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s0 egitim_sure_sn=30.34 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s0 egitim_sure_sn=24.55 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s0 egitim_sure_sn=97.04 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s0 egitim_sure_sn=82.38 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s0 egitim_sure_sn=181.4 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s0 egitim_sure_sn=179.4 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s1 egitim_sure_sn=19.83 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s1 egitim_sure_sn=18.31 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s1 egitim_sure_sn=80.75 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s1 egitim_sure_sn=81.2 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s1 egitim_sure_sn=225.1 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s1 egitim_sure_sn=173.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s2 egitim_sure_sn=9.57 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s2 egitim_sure_sn=9.65 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s2 egitim_sure_sn=17.54 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s2 egitim_sure_sn=18.22 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s2 egitim_sure_sn=44.46 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s2 egitim_sure_sn=38.75 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s2 egitim_sure_sn=100.4 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s2 egitim_sure_sn=76.27 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s2 egitim_sure_sn=188.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s2 egitim_sure_sn=164.9 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s0 val_macro_f1=0.5635 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s0 val_macro_f1=0.4154 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s0 val_macro_f1=0.5531 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s0 val_macro_f1=0.471 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s0 val_macro_f1=0.58 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s0 val_macro_f1=0.5472 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s1 val_macro_f1=0.55 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s1 val_macro_f1=0.405 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s1 val_macro_f1=0.5996 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s1 val_macro_f1=0.5052 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s1 val_macro_f1=0.6013 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s1 val_macro_f1=0.5545 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s2 val_macro_f1=0.4641 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s2 val_macro_f1=0.2431 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s2 val_macro_f1=0.5097 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s2 val_macro_f1=0.3373 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s2 val_macro_f1=0.5988 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s2 val_macro_f1=0.5022 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s2 val_macro_f1=0.6443 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s2 val_macro_f1=0.4868 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s2 val_macro_f1=0.5573 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s2 val_macro_f1=0.5021 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s0 valfs_macro_f1=0.5773 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s0 valfs_macro_f1=0.3802 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s0 valfs_macro_f1=0.5832 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s0 valfs_macro_f1=0.4808 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s0 valfs_macro_f1=0.6471 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s0 valfs_macro_f1=0.5715 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s1 valfs_macro_f1=0.4347 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s1 valfs_macro_f1=0.4385 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s1 valfs_macro_f1=0.6089 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s1 valfs_macro_f1=0.5163 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s1 valfs_macro_f1=0.6535 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s1 valfs_macro_f1=0.5951 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s2 valfs_macro_f1=0.5146 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s2 valfs_macro_f1=0.271 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s2 valfs_macro_f1=0.4621 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s2 valfs_macro_f1=0.34 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s2 valfs_macro_f1=0.6418 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s2 valfs_macro_f1=0.5235 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s2 valfs_macro_f1=0.6688 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s2 valfs_macro_f1=0.536 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s2 valfs_macro_f1=0.6542 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s2 valfs_macro_f1=0.5423 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s0 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s0 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s0 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s0 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s0 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s0 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s1 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s1 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s1 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s1 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s1 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s1 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s2 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s2 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s2 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s2 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s2 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s2 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s2 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s2 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s2 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s2 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s0 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s0 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s0 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s0 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s0 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s0 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s1 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s1 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s1 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s1 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s1 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s1 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s2 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s2 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s2 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s2 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s2 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s2 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s2 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s2 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s2 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s2 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s1 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s1 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s1 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s1 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s1 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s1 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s2 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s2 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s2 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s2 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s2 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s2 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s2 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s2 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s2 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s2 kshot_ayni_ebeveyn=1 ∈ [1,1] |
