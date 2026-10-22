# Beklenti Kapısı — kuyruk `k4-t2-H04` aşama 2 → **GEÇTİ**
*2026-10-01 23:36* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t2-H04.beklenti.json` · 8 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H04_setfit_emrecan_h02sec_offe_k2 | 2 | 0.5694 | 0.5192, 0.6197 | 38.0 |
| H04_setfit_emrecan_h02sec_tsat_k2 | 2 | 0.472 | 0.4754, 0.4685 | 21.2 |
| H04_setfit_emrecan_h02sec_offe_k8 | 2 | 0.6043 | 0.6371, 0.5716 | 68.2 |
| H04_setfit_emrecan_h02sec_tsat_k8 | 2 | 0.5259 | 0.5555, 0.4962 | 50.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H04_setfit_emrecan_h02sec_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H04_setfit_emrecan_h02sec_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H04_setfit_emrecan_h02sec_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H04_setfit_emrecan_h02sec_tsat_k8: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_offe_k2: ort 0.5694 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H04 beklenti taslağı 'aralik')) |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_offe_k2: ort 0.5694 ∈ [0.0, 0.727575] (TAVAN (ebeveyn-göreli, kart H04 'tavan' en_cok +0.14 = kart eşiği +0.07 (kart H04 İNCELE eşiği Δ_ana > +7.0 puan: tam toplamsallık sınırı +3.8 × ≈2; kök baseline'a göre +11.1 = gövde değişiminin literatür maksimumu +10'u aşan toplam, çıpa §5 satır 2 / kütüphane A4) × 2): H04 hücre ort. − H02 hücre ort. ≤ +0.14. H02 referansı = 5 seed'lik hücre ortalaması 0.587575 (20261001-193528_H02_setfit_mmpnet_kmeans_offe_k2_s0, 20261001-193855_H02_setfit_mmpnet_kmeans_offe_k2_s1, 20261001-200809_H02_setfit_mmpnet_kmeans_offe_k2_s2, 20261001-202607_H02_setfit_mmpnet_kmeans_offe_k2_s3, 20261001-204423_H02_setfit_mmpnet_kmeans_offe_k2_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi. Bu aşamada H04 seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (gunluk 2026-10-01 19:31/20:26/21:00 arıza kayıtları; k4_karar.py).) |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_offe_k8: ort 0.6043 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H04 beklenti taslağı 'aralik')) |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_offe_k8: ort 0.6043 ∈ [0.0, 0.748942] (TAVAN (ebeveyn-göreli, kart H04 'tavan' en_cok +0.14 = kart eşiği +0.07 (kart H04 İNCELE eşiği Δ_ana > +7.0 puan: tam toplamsallık sınırı +3.8 × ≈2; kök baseline'a göre +11.1 = gövde değişiminin literatür maksimumu +10'u aşan toplam, çıpa §5 satır 2 / kütüphane A4) × 2): H04 hücre ort. − H02 hücre ort. ≤ +0.14. H02 referansı = 5 seed'lik hücre ortalaması 0.608942 (20261001-193636_H02_setfit_mmpnet_kmeans_offe_k8_s0, 20261001-194008_H02_setfit_mmpnet_kmeans_offe_k8_s1, 20261001-201104_H02_setfit_mmpnet_kmeans_offe_k8_s2, 20261001-202929_H02_setfit_mmpnet_kmeans_offe_k8_s3, 20261001-204744_H02_setfit_mmpnet_kmeans_offe_k8_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi. Bu aşamada H04 seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (gunluk 2026-10-01 19:31/20:26/21:00 arıza kayıtları; k4_karar.py).) |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_tsat_k2: ort 0.472 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H04 beklenti taslağı 'aralik')) |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_tsat_k2: ort 0.472 ∈ [0.0, 0.565312] (TAVAN (ebeveyn-göreli, kart H04 'tavan' en_cok +0.14 = kart eşiği +0.07 (kart H04 İNCELE eşiği Δ_ana > +7.0 puan: tam toplamsallık sınırı +3.8 × ≈2; kök baseline'a göre +11.1 = gövde değişiminin literatür maksimumu +10'u aşan toplam, çıpa §5 satır 2 / kütüphane A4) × 2): H04 hücre ort. − H02 hücre ort. ≤ +0.14. H02 referansı = 5 seed'lik hücre ortalaması 0.425312 (20261001-193612_H02_setfit_mmpnet_kmeans_tsat_k2_s0, 20261001-193941_H02_setfit_mmpnet_kmeans_tsat_k2_s1, 20261001-200855_H02_setfit_mmpnet_kmeans_tsat_k2_s2, 20261001-202701_H02_setfit_mmpnet_kmeans_tsat_k2_s3, 20261001-204519_H02_setfit_mmpnet_kmeans_tsat_k2_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi. Bu aşamada H04 seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (gunluk 2026-10-01 19:31/20:26/21:00 arıza kayıtları; k4_karar.py).) |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_tsat_k8: ort 0.5259 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H04 beklenti taslağı 'aralik')) |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_tsat_k8: ort 0.5259 ∈ [0.0, 0.657768] (TAVAN (ebeveyn-göreli, kart H04 'tavan' en_cok +0.14 = kart eşiği +0.07 (kart H04 İNCELE eşiği Δ_ana > +7.0 puan: tam toplamsallık sınırı +3.8 × ≈2; kök baseline'a göre +11.1 = gövde değişiminin literatür maksimumu +10'u aşan toplam, çıpa §5 satır 2 / kütüphane A4) × 2): H04 hücre ort. − H02 hücre ort. ≤ +0.14. H02 referansı = 5 seed'lik hücre ortalaması 0.517768 (20261001-193756_H02_setfit_mmpnet_kmeans_tsat_k8_s0, 20261001-194130_H02_setfit_mmpnet_kmeans_tsat_k8_s1, 20261001-201219_H02_setfit_mmpnet_kmeans_tsat_k8_s2, 20261001-203056_H02_setfit_mmpnet_kmeans_tsat_k8_s3, 20261001-204924_H02_setfit_mmpnet_kmeans_tsat_k8_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi. Bu aşamada H04 seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (gunluk 2026-10-01 19:31/20:26/21:00 arıza kayıtları; k4_karar.py).) |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 govde_gomme_donuk=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 govde_gomme_donuk=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 govde_gomme_donuk=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 govde_gomme_donuk=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 govde_gomme_donuk=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 govde_gomme_donuk=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 govde_gomme_donuk=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 govde_gomme_donuk=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 egitim_sure_sn=6.06 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 egitim_sure_sn=6.55 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 egitim_sure_sn=38.25 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 egitim_sure_sn=36.45 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 egitim_sure_sn=7.95 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 egitim_sure_sn=8.43 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 egitim_sure_sn=35.41 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 egitim_sure_sn=35.8 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 val_macro_f1=0.4534 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 val_macro_f1=0.4608 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 val_macro_f1=0.6477 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 val_macro_f1=0.5564 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 val_macro_f1=0.5449 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 val_macro_f1=0.4889 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 val_macro_f1=0.5577 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 val_macro_f1=0.525 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 valfs_macro_f1=0.5192 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 valfs_macro_f1=0.4754 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 valfs_macro_f1=0.6371 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 valfs_macro_f1=0.5555 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 valfs_macro_f1=0.6197 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 valfs_macro_f1=0.4685 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 valfs_macro_f1=0.5716 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 valfs_macro_f1=0.4962 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 kshot_ayni_ebeveyn=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s0 metrik_ayni_H02=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s0 metrik_ayni_H02=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s0 metrik_ayni_H02=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s0 metrik_ayni_H02=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k2/s1 metrik_ayni_H02=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k2/s1 metrik_ayni_H02=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_offe_k8/s1 metrik_ayni_H02=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_tsat_k8/s1 metrik_ayni_H02=0 ∈ [0,0] |
