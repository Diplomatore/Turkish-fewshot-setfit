# Beklenti Kapısı — kuyruk `k4-t1-H03-p02` aşama 3 → **GEÇTİ**
*2026-10-01 22:30* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t1-H03-p02.beklenti.json` · 20 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H03_setfit_mmpnet_metasil_offe_k2 | 2 | 0.3845 | 0.3397, 0.4293 | 44.2 |
| H03_setfit_mmpnet_metasil_tsat_k2 | 2 | 0.3825 | 0.3332, 0.4317 | 23.1 |
| H03_setfit_mmpnet_metasil_offe_k4 | 2 | 0.6324 | 0.666, 0.5989 | 58.8 |
| H03_setfit_mmpnet_metasil_tsat_k4 | 2 | 0.4639 | 0.5334, 0.3944 | 34.2 |
| H03_setfit_mmpnet_metasil_offe_k8 | 2 | 0.6007 | 0.668, 0.5334 | 81.9 |
| H03_setfit_mmpnet_metasil_tsat_k8 | 2 | 0.5307 | 0.5347, 0.5266 | 53.8 |
| H03_setfit_mmpnet_metasil_offe_k16 | 2 | 0.6443 | 0.6477, 0.6408 | 135.1 |
| H03_setfit_mmpnet_metasil_tsat_k16 | 2 | 0.5416 | 0.5221, 0.5611 | 92.7 |
| H03_setfit_mmpnet_metasil_offe_k32 | 2 | 0.6543 | 0.6402, 0.6684 | 245.1 |
| H03_setfit_mmpnet_metasil_tsat_k32 | 2 | 0.5757 | 0.5263, 0.6251 | 182.4 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_offe_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_tsat_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_tsat_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_offe_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_tsat_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_offe_k32: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_setfit_mmpnet_metasil_tsat_k32: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | min_kosum | 20 başarılı koşum (en az 5) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k2: ort 0.3845 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k2: ort 0.3845 ∈ [0.0, 0.48652] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.386520 (20261001-040423_baseline_setfit_mmpnet_offe_k2_s3, 20261001-044052_baseline_setfit_mmpnet_offe_k2_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k4: ort 0.6324 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k4: ort 0.6324 ∈ [0.0, 0.735889] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.635889 (20261001-040709_baseline_setfit_mmpnet_offe_k4_s3, 20261001-044348_baseline_setfit_mmpnet_offe_k4_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k8: ort 0.6007 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k8: ort 0.6007 ∈ [0.0, 0.700267] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.600267 (20261001-041039_baseline_setfit_mmpnet_offe_k8_s3, 20261001-044726_baseline_setfit_mmpnet_offe_k8_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k16: ort 0.6443 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k16: ort 0.6443 ∈ [0.0, 0.739081] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.639081 (20261001-041525_baseline_setfit_mmpnet_offe_k16_s3, 20261001-045239_baseline_setfit_mmpnet_offe_k16_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k32: ort 0.6543 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k32: ort 0.6543 ∈ [0.0, 0.741004] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.641004 (20261001-042642_baseline_setfit_mmpnet_offe_k32_s3, 20261001-050114_baseline_setfit_mmpnet_offe_k32_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_offe_k32: ort 0.6543 ∈ [0.561004, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.08 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [3, 4]: ort 0.641004.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k2: ort 0.3825 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k2: ort 0.3825 ∈ [0.0, 0.540675] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.440675 (20261001-040609_baseline_setfit_mmpnet_tsat_k2_s3, 20261001-044247_baseline_setfit_mmpnet_tsat_k2_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k4: ort 0.4639 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k4: ort 0.4639 ∈ [0.0, 0.572552] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.472552 (20261001-040919_baseline_setfit_mmpnet_tsat_k4_s3, 20261001-044605_baseline_setfit_mmpnet_tsat_k4_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k8: ort 0.5307 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k8: ort 0.5307 ∈ [0.0, 0.654507] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.554507 (20261001-041325_baseline_setfit_mmpnet_tsat_k8_s3, 20261001-045037_baseline_setfit_mmpnet_tsat_k8_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k16: ort 0.5416 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k16: ort 0.5416 ∈ [0.0, 0.633463] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.533463 (20261001-042329_baseline_setfit_mmpnet_tsat_k16_s3, 20261001-045736_baseline_setfit_mmpnet_tsat_k16_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k32: ort 0.5757 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H03 beklenti taslağı)) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k32: ort 0.5757 ∈ [0.0, 0.647336] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.10 = kart eşiği +0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [3, 4]: ort 0.547336 (20261001-043416_baseline_setfit_mmpnet_tsat_k32_s3, 20261001-050909_baseline_setfit_mmpnet_tsat_k32_s4). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H03_setfit_mmpnet_metasil_tsat_k32: ort 0.5757 ∈ [0.467336, 1.0] (YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −0.08 (ebeveyn k=32 std 0.016–0.018; daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed [3, 4]: ort 0.547336.) |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s3 egitim_sure_sn=10.29 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s3 egitim_sure_sn=9.33 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s3 egitim_sure_sn=25.14 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s3 egitim_sure_sn=20.87 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s3 egitim_sure_sn=45.02 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s3 egitim_sure_sn=39.01 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s3 egitim_sure_sn=101.3 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s3 egitim_sure_sn=80.18 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s3 egitim_sure_sn=213.6 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s3 egitim_sure_sn=161.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s4 egitim_sure_sn=16.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s4 egitim_sure_sn=9.75 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s4 egitim_sure_sn=30.24 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s4 egitim_sure_sn=20.15 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s4 egitim_sure_sn=56.52 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s4 egitim_sure_sn=40.33 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s4 egitim_sure_sn=104.2 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s4 egitim_sure_sn=77.74 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s4 egitim_sure_sn=201.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s4 egitim_sure_sn=169.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s3 val_macro_f1=0.1857 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s3 val_macro_f1=0.3336 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s3 val_macro_f1=0.5091 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s3 val_macro_f1=0.4994 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s3 val_macro_f1=0.5283 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s3 val_macro_f1=0.5107 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s3 val_macro_f1=0.5502 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s3 val_macro_f1=0.501 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s3 val_macro_f1=0.577 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s3 val_macro_f1=0.5193 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s4 val_macro_f1=0.3021 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s4 val_macro_f1=0.4383 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s4 val_macro_f1=0.4549 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s4 val_macro_f1=0.3656 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s4 val_macro_f1=0.416 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s4 val_macro_f1=0.5213 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s4 val_macro_f1=0.5331 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s4 val_macro_f1=0.5528 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s4 val_macro_f1=0.5966 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s4 val_macro_f1=0.5779 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s3 valfs_macro_f1=0.3397 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s3 valfs_macro_f1=0.3332 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s3 valfs_macro_f1=0.666 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s3 valfs_macro_f1=0.5334 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s3 valfs_macro_f1=0.668 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s3 valfs_macro_f1=0.5347 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s3 valfs_macro_f1=0.6477 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s3 valfs_macro_f1=0.5221 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s3 valfs_macro_f1=0.6402 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s3 valfs_macro_f1=0.5263 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s4 valfs_macro_f1=0.4293 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s4 valfs_macro_f1=0.4317 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s4 valfs_macro_f1=0.5989 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s4 valfs_macro_f1=0.3944 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s4 valfs_macro_f1=0.5334 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s4 valfs_macro_f1=0.5266 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s4 valfs_macro_f1=0.6408 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s4 valfs_macro_f1=0.5611 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s4 valfs_macro_f1=0.6684 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s4 valfs_macro_f1=0.6251 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s3 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s3 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s3 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s3 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s3 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s3 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s3 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s3 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s3 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s3 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s4 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s4 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s4 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s4 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s4 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s4 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s4 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s4 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s4 onisleme_silinen_belirtec_val=2335 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s4 onisleme_silinen_belirtec_val=241 ∈ [1,1000000000.0] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s3 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s3 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s3 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s3 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s3 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s3 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s3 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s3 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s3 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s3 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s4 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s4 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s4 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s4 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s4 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s4 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s4 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s4 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s4 onisleme_bos_kalan_oran_val=0 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s4 onisleme_bos_kalan_oran_val=0.001686 ∈ [0,0.02] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s3 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s3 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s3 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s3 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s3 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s3 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s3 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s3 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s3 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s3 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k2/s4 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k2/s4 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k4/s4 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k4/s4 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k8/s4 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k8/s4 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k16/s4 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k16/s4 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_offe_k32/s4 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H03_setfit_mmpnet_metasil_tsat_k32/s4 kshot_ayni_ebeveyn=1 ∈ [1,1] |
