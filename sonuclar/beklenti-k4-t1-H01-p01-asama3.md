# Beklenti Kapısı — kuyruk `k4-t1-H01-p01` aşama 3 → **GEÇTİ**
*2026-10-01 19:00* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t1-H01-p01.beklenti.json` · 22 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H01_setfit_emrecan_offe_k4 | 3 | 0.5614 | 0.4833, 0.5292, 0.6716 | 52.9 |
| H01_setfit_emrecan_tsat_k4 | 3 | 0.4756 | 0.5223, 0.4901, 0.4144 | 31.5 |
| H01_setfit_emrecan_offe_k16 | 3 | 0.6338 | 0.5728, 0.64, 0.6885 | 117.3 |
| H01_setfit_emrecan_tsat_k16 | 3 | 0.5629 | 0.5464, 0.5343, 0.6079 | 89.5 |
| H01_setfit_emrecan_offe_k32 | 3 | 0.7175 | 0.7398, 0.7097, 0.7029 | 212.1 |
| H01_setfit_emrecan_tsat_k32 | 3 | 0.5829 | 0.6207, 0.5379, 0.5902 | 169.9 |
| H01_setfit_emrecan_offe_k2 | 1 | 0.5265 | 0.5265 | 38.3 |
| H01_setfit_emrecan_tsat_k2 | 1 | 0.4238 | 0.4238 | 20.7 |
| H01_setfit_emrecan_offe_k8 | 1 | 0.6963 | 0.6963 | 77.8 |
| H01_setfit_emrecan_tsat_k8 | 1 | 0.5276 | 0.5276 | 50.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_offe_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_tsat_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_offe_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_tsat_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_offe_k32: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_tsat_k32: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | min_kosum | 22 başarılı koşum (en az 5) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k2: ort 0.5265 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k2: ort 0.5265 ∈ [0.0, 0.773197] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.573197 (20261001-033051_baseline_setfit_mmpnet_offe_k2_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k4: ort 0.5614 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k4: ort 0.5614 ∈ [0.0, 0.724508] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.524508 (20261001-023714_baseline_setfit_mmpnet_offe_k4_s0, 20261001-030437_baseline_setfit_mmpnet_offe_k4_s1, 20261001-033341_baseline_setfit_mmpnet_offe_k4_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k8: ort 0.6963 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k8: ort 0.6963 ∈ [0.0, 0.869967] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.669967 (20261001-033703_baseline_setfit_mmpnet_offe_k8_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k16: ort 0.6338 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k16: ort 0.6338 ∈ [0.0, 0.815149] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.615149 (20261001-024048_baseline_setfit_mmpnet_offe_k16_s0, 20261001-030807_baseline_setfit_mmpnet_offe_k16_s1, 20261001-034207_baseline_setfit_mmpnet_offe_k16_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k32: ort 0.7175 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k32: ort 0.7175 ∈ [0.0, 0.855717] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.655717 (20261001-024904_baseline_setfit_mmpnet_offe_k32_s0, 20261001-031610_baseline_setfit_mmpnet_offe_k32_s1, 20261001-035022_baseline_setfit_mmpnet_offe_k32_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k32: ort 0.7175 ∈ [0.555717, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.10 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [0, 1, 2]: ort 0.655717.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k2: ort 0.4238 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k2: ort 0.4238 ∈ [0.0, 0.464754] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.264754 (20261001-033240_baseline_setfit_mmpnet_tsat_k2_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k4: ort 0.4756 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k4: ort 0.4756 ∈ [0.0, 0.564926] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.364926 (20261001-023926_baseline_setfit_mmpnet_tsat_k4_s0, 20261001-030649_baseline_setfit_mmpnet_tsat_k4_s1, 20261001-033543_baseline_setfit_mmpnet_tsat_k4_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k8: ort 0.5276 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k8: ort 0.5276 ∈ [0.0, 0.700273] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [2]: ort 0.500273 (20261001-034000_baseline_setfit_mmpnet_tsat_k8_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k16: ort 0.5629 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k16: ort 0.5629 ∈ [0.0, 0.71737] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.517370 (20261001-024513_baseline_setfit_mmpnet_tsat_k16_s0, 20261001-031223_baseline_setfit_mmpnet_tsat_k16_s1, 20261001-034642_baseline_setfit_mmpnet_tsat_k16_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k32: ort 0.5829 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k32: ort 0.5829 ∈ [0.0, 0.743729] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1, 2]: ort 0.543729 (20261001-025719_baseline_setfit_mmpnet_tsat_k32_s0, 20261001-032357_baseline_setfit_mmpnet_tsat_k32_s1, 20261001-035738_baseline_setfit_mmpnet_tsat_k32_s2). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k32: ort 0.5829 ∈ [0.443729, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.10 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [0, 1, 2]: ort 0.543729.) |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s0 egitim_sure_sn=23.07 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s0 egitim_sure_sn=19.38 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s0 egitim_sure_sn=82.32 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s0 egitim_sure_sn=76.85 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s0 egitim_sure_sn=161.9 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s0 egitim_sure_sn=158.2 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s1 egitim_sure_sn=22.15 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s1 egitim_sure_sn=14.84 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s1 egitim_sure_sn=82.55 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s1 egitim_sure_sn=70.79 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s1 egitim_sure_sn=190.6 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s1 egitim_sure_sn=147.6 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s2 egitim_sure_sn=7.56 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s2 egitim_sure_sn=7.06 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s2 egitim_sure_sn=15.6 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s2 egitim_sure_sn=18.57 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s2 egitim_sure_sn=46.28 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s2 egitim_sure_sn=36.16 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s2 egitim_sure_sn=92.01 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s2 egitim_sure_sn=77.79 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s2 egitim_sure_sn=175 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s2 egitim_sure_sn=155.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s0 val_macro_f1=0.3895 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s0 val_macro_f1=0.5215 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s0 val_macro_f1=0.5275 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s0 val_macro_f1=0.5395 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s0 val_macro_f1=0.6959 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s0 val_macro_f1=0.5885 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s1 val_macro_f1=0.4944 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s1 val_macro_f1=0.4778 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s1 val_macro_f1=0.5488 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s1 val_macro_f1=0.5282 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s1 val_macro_f1=0.6325 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s1 val_macro_f1=0.5243 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s2 val_macro_f1=0.4063 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s2 val_macro_f1=0.4282 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s2 val_macro_f1=0.4807 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s2 val_macro_f1=0.4031 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s2 val_macro_f1=0.6102 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s2 val_macro_f1=0.497 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s2 val_macro_f1=0.672 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s2 val_macro_f1=0.5409 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s2 val_macro_f1=0.6205 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s2 val_macro_f1=0.5772 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s0 valfs_macro_f1=0.4833 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s0 valfs_macro_f1=0.5223 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s0 valfs_macro_f1=0.5728 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s0 valfs_macro_f1=0.5464 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s0 valfs_macro_f1=0.7398 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s0 valfs_macro_f1=0.6207 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s1 valfs_macro_f1=0.5292 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s1 valfs_macro_f1=0.4901 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s1 valfs_macro_f1=0.64 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s1 valfs_macro_f1=0.5343 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s1 valfs_macro_f1=0.7097 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s1 valfs_macro_f1=0.5379 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s2 valfs_macro_f1=0.5265 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s2 valfs_macro_f1=0.4238 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s2 valfs_macro_f1=0.6716 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s2 valfs_macro_f1=0.4144 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s2 valfs_macro_f1=0.6963 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s2 valfs_macro_f1=0.5276 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s2 valfs_macro_f1=0.6885 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s2 valfs_macro_f1=0.6079 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s2 valfs_macro_f1=0.7029 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s2 valfs_macro_f1=0.5902 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s0 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s0 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s0 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s0 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s0 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s0 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s1 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s1 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s1 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s1 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s1 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s1 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s2 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s2 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s2 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s2 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s2 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s2 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s2 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s2 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s2 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s2 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s2 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s2 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s2 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s2 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s2 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s2 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s2 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s2 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s2 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s2 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s0 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s0 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s0 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s0 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s0 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s0 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s1 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s1 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s1 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s1 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s1 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s1 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s2 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s2 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k4/s2 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k4/s2 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s2 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s2 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k16/s2 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k16/s2 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k32/s2 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k32/s2 govde_sozluk=3.2e+04 ∈ [32000,32000] |
