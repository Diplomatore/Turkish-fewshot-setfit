# Beklenti Kapısı — kuyruk `k4-t1-H01-p01` aşama 2 → **GEÇTİ**
*2026-10-01 18:21* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t1-H01-p01.beklenti.json` · 8 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H01_setfit_emrecan_offe_k2 | 2 | 0.5389 | 0.493, 0.5847 | 41.8 |
| H01_setfit_emrecan_tsat_k2 | 2 | 0.3247 | 0.3497, 0.2998 | 25.9 |
| H01_setfit_emrecan_offe_k8 | 2 | 0.6186 | 0.6124, 0.6248 | 74.6 |
| H01_setfit_emrecan_tsat_k8 | 2 | 0.4988 | 0.513, 0.4845 | 53.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_setfit_emrecan_tsat_k8: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k2: ort 0.5389 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k2: ort 0.5389 ∈ [0.0, 0.700665] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.500665 (20261001-022203_baseline_setfit_mmpnet_offe_k2_s0, 20261001-022940_baseline_setfit_mmpnet_offe_k2_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k8: ort 0.6186 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_offe_k8: ort 0.6186 ∈ [0.0, 0.832193] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.632193 (20261001-022457_baseline_setfit_mmpnet_offe_k8_s0, 20261001-023224_baseline_setfit_mmpnet_offe_k8_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k2: ort 0.3247 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k2: ort 0.3247 ∈ [0.0, 0.571717] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.371717 (20261001-022353_baseline_setfit_mmpnet_tsat_k2_s0, 20261001-023123_baseline_setfit_mmpnet_tsat_k2_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k8: ort 0.4988 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H01 beklenti taslağı)) |
| 🟢 OK | aralik | H01_setfit_emrecan_tsat_k8: ort 0.4988 ∈ [0.0, 0.63222] (TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +0.20 = kart eşiği +0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10) × 2 (hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler [0, 1]: ort 0.432220 (20261001-022743_baseline_setfit_mmpnet_tsat_k8_s0, 20261001-023509_baseline_setfit_mmpnet_tsat_k8_s1). beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi.) |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s0 egitim_sure_sn=10.71 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s0 egitim_sure_sn=11.82 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s0 egitim_sure_sn=40.95 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s0 egitim_sure_sn=35.95 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s1 egitim_sure_sn=6.62 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s1 egitim_sure_sn=8.03 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s1 egitim_sure_sn=41.64 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s1 egitim_sure_sn=37.93 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s0 val_macro_f1=0.3576 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s0 val_macro_f1=0.3451 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s0 val_macro_f1=0.5234 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s0 val_macro_f1=0.5377 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s1 val_macro_f1=0.4997 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s1 val_macro_f1=0.3208 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s1 val_macro_f1=0.5199 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s1 val_macro_f1=0.4597 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s0 valfs_macro_f1=0.493 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s0 valfs_macro_f1=0.3497 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s0 valfs_macro_f1=0.6124 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s0 valfs_macro_f1=0.513 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s1 valfs_macro_f1=0.5847 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s1 valfs_macro_f1=0.2998 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s1 valfs_macro_f1=0.6248 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s1 valfs_macro_f1=0.4845 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s0 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s0 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s0 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s0 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s1 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s1 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s1 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s1 grad_ckpt=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s0 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s0 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s0 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s0 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k2/s1 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k2/s1 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_offe_k8/s1 govde_sozluk=3.2e+04 ∈ [32000,32000] |
| 🟢 OK | ikincil_aralik | H01_setfit_emrecan_tsat_k8/s1 govde_sozluk=3.2e+04 ∈ [32000,32000] |
