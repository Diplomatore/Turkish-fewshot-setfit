# Beklenti Kapısı — kuyruk `k4-t3-H06a` aşama 2 → **İHLAL — BÜYÜK KOŞUMA GEÇİLMEZ**
*2026-10-02 02:25* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t3-H06a.beklenti.json` · 8 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H06a_setfit_emrecan_emsec_offe_k2 | 2 | 0.6105 | 0.6122, 0.6089 | 45.0 |
| H06a_setfit_emrecan_emsec_tsat_k2 | 2 | 0.4637 | 0.5025, 0.4248 | 26.4 |
| H06a_setfit_emrecan_emsec_offe_k8 | 2 | 0.6811 | 0.6976, 0.6646 | 76.0 |
| H06a_setfit_emrecan_emsec_tsat_k8 | 2 | 0.4794 | 0.4567, 0.5022 | 57.7 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_tsat_k8: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k2: ort 0.6105 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🔴 İHLAL | aralik | H06a_setfit_emrecan_emsec_offe_k2: ort 0.6105 ∉ [0.0, 0.576336] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_offe_k2 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.476336 (20261001-232945_H04_setfit_emrecan_h02sec_offe_k2_s0, 20261001-233254_H04_setfit_emrecan_h02sec_offe_k2_s1, 20261001-235858_H04_setfit_emrecan_h02sec_offe_k2_s2, 20261002-001600_H04_setfit_emrecan_h02sec_offe_k2_s3, 20261002-003128_H04_setfit_emrecan_h02sec_offe_k2_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H06a seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k8: ort 0.6811 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k8: ort 0.6811 ∈ [0.0, 0.759542] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_offe_k8 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.659542 (20261001-233048_H04_setfit_emrecan_h02sec_offe_k8_s0, 20261001-233406_H04_setfit_emrecan_h02sec_offe_k8_s1, 20261002-000245_H04_setfit_emrecan_h02sec_offe_k8_s2, 20261002-001853_H04_setfit_emrecan_h02sec_offe_k8_s3, 20261002-003435_H04_setfit_emrecan_h02sec_offe_k8_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H06a seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k2: ort 0.4637 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k2: ort 0.4637 ∈ [0.0, 0.566917] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_tsat_k2 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.466917 (20261001-233025_H04_setfit_emrecan_h02sec_tsat_k2_s0, 20261001-233338_H04_setfit_emrecan_h02sec_tsat_k2_s1, 20261001-235944_H04_setfit_emrecan_h02sec_tsat_k2_s2, 20261002-001653_H04_setfit_emrecan_h02sec_tsat_k2_s3, 20261002-003222_H04_setfit_emrecan_h02sec_tsat_k2_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H06a seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k8: ort 0.4794 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k8: ort 0.4794 ∈ [0.0, 0.659644] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_tsat_k8 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.559644 (20261001-233200_H04_setfit_emrecan_h02sec_tsat_k8_s0, 20261001-233518_H04_setfit_emrecan_h02sec_tsat_k8_s1, 20261002-000419_H04_setfit_emrecan_h02sec_tsat_k8_s2, 20261002-002006_H04_setfit_emrecan_h02sec_tsat_k8_s3, 20261002-003603_H04_setfit_emrecan_h02sec_tsat_k8_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H06a seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s0 egitim_sure_sn=10.01 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s0 egitim_sure_sn=7.64 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s0 egitim_sure_sn=42.94 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s0 egitim_sure_sn=37.6 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s1 egitim_sure_sn=8.84 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s1 egitim_sure_sn=9.13 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s1 egitim_sure_sn=33.9 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s1 egitim_sure_sn=38.55 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s0 val_macro_f1=0.591 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s0 val_macro_f1=0.4492 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s0 val_macro_f1=0.6009 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s0 val_macro_f1=0.4572 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s1 val_macro_f1=0.5554 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s1 val_macro_f1=0.404 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s1 val_macro_f1=0.6333 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s1 val_macro_f1=0.5059 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s0 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s0 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s0 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s0 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s1 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s1 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s1 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s1 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |

## Yapılacak
1. Koşum kuyruğu durdu; sıradaki aşama başlatılmadı.
2. Her İHLAL için hata hipotezi kur (beklenti-ihlali.md): kurulum/veri yolu/seed/metrik hesabı.
3. Düzeltme sonra duman aşamasından yeniden; aynı kuyruk adı tekrar koşulmaz (`<ad>-v2`).
4. Beklenti yanlışsa: kaynağıyla düzelt (eşiği sonucu geçirmek için gevşetme yasak).
