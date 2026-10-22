# Beklenti Kapısı — kuyruk `k4-t3-H05a` aşama 2 → **GEÇTİ**
*2026-10-02 00:57* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t3-H05a.beklenti.json` · 8 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H05a_setfit_e5_h02sec_offe_k2 | 2 | 0.528 | 0.4667, 0.5893 | 45.3 |
| H05a_setfit_e5_h02sec_tsat_k2 | 2 | 0.3843 | 0.3558, 0.4128 | 25.8 |
| H05a_setfit_e5_h02sec_offe_k8 | 2 | 0.5569 | 0.5436, 0.5703 | 83.2 |
| H05a_setfit_e5_h02sec_tsat_k8 | 2 | 0.4695 | 0.46, 0.479 | 58.5 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H05a_setfit_e5_h02sec_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H05a_setfit_e5_h02sec_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H05a_setfit_e5_h02sec_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H05a_setfit_e5_h02sec_tsat_k8: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | aralik | H05a_setfit_e5_h02sec_offe_k2: ort 0.528 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H05a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H05a_setfit_e5_h02sec_offe_k2: ort 0.528 ∈ [0.0, 0.576336] (TAVAN (ebeveyn-göreli, kart H05a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H05a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük gövde etkisi +3.8 × 1.3; ebeveyn zaten Türkçe-özel güçlü gövde) × 2): H05a hücre ort. − H04_setfit_emrecan_h02sec_offe_k2 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.476336 (20261001-232945_H04_setfit_emrecan_h02sec_offe_k2_s0, 20261001-233254_H04_setfit_emrecan_h02sec_offe_k2_s1, 20261001-235858_H04_setfit_emrecan_h02sec_offe_k2_s2, 20261002-001600_H04_setfit_emrecan_h02sec_offe_k2_s3, 20261002-003128_H04_setfit_emrecan_h02sec_offe_k2_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H05a seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | aralik | H05a_setfit_e5_h02sec_offe_k8: ort 0.5569 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H05a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H05a_setfit_e5_h02sec_offe_k8: ort 0.5569 ∈ [0.0, 0.759542] (TAVAN (ebeveyn-göreli, kart H05a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H05a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük gövde etkisi +3.8 × 1.3; ebeveyn zaten Türkçe-özel güçlü gövde) × 2): H05a hücre ort. − H04_setfit_emrecan_h02sec_offe_k8 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.659542 (20261001-233048_H04_setfit_emrecan_h02sec_offe_k8_s0, 20261001-233406_H04_setfit_emrecan_h02sec_offe_k8_s1, 20261002-000245_H04_setfit_emrecan_h02sec_offe_k8_s2, 20261002-001853_H04_setfit_emrecan_h02sec_offe_k8_s3, 20261002-003435_H04_setfit_emrecan_h02sec_offe_k8_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H05a seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | aralik | H05a_setfit_e5_h02sec_tsat_k2: ort 0.3843 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H05a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H05a_setfit_e5_h02sec_tsat_k2: ort 0.3843 ∈ [0.0, 0.566917] (TAVAN (ebeveyn-göreli, kart H05a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H05a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük gövde etkisi +3.8 × 1.3; ebeveyn zaten Türkçe-özel güçlü gövde) × 2): H05a hücre ort. − H04_setfit_emrecan_h02sec_tsat_k2 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.466917 (20261001-233025_H04_setfit_emrecan_h02sec_tsat_k2_s0, 20261001-233338_H04_setfit_emrecan_h02sec_tsat_k2_s1, 20261001-235944_H04_setfit_emrecan_h02sec_tsat_k2_s2, 20261002-001653_H04_setfit_emrecan_h02sec_tsat_k2_s3, 20261002-003222_H04_setfit_emrecan_h02sec_tsat_k2_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H05a seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | aralik | H05a_setfit_e5_h02sec_tsat_k8: ort 0.4695 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H05a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H05a_setfit_e5_h02sec_tsat_k8: ort 0.4695 ∈ [0.0, 0.659644] (TAVAN (ebeveyn-göreli, kart H05a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H05a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük gövde etkisi +3.8 × 1.3; ebeveyn zaten Türkçe-özel güçlü gövde) × 2): H05a hücre ort. − H04_setfit_emrecan_h02sec_tsat_k8 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.559644 (20261001-233200_H04_setfit_emrecan_h02sec_tsat_k8_s0, 20261001-233518_H04_setfit_emrecan_h02sec_tsat_k8_s1, 20261002-000419_H04_setfit_emrecan_h02sec_tsat_k8_s2, 20261002-002006_H04_setfit_emrecan_h02sec_tsat_k8_s3, 20261002-003603_H04_setfit_emrecan_h02sec_tsat_k8_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H05a seed'leri [0, 1] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 param_sayisi=2.78e+08 ∈ [270000000.0,285000000.0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 param_sayisi=2.78e+08 ∈ [270000000.0,285000000.0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 param_sayisi=2.78e+08 ∈ [270000000.0,285000000.0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 param_sayisi=2.78e+08 ∈ [270000000.0,285000000.0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 param_sayisi=2.78e+08 ∈ [270000000.0,285000000.0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 param_sayisi=2.78e+08 ∈ [270000000.0,285000000.0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 param_sayisi=2.78e+08 ∈ [270000000.0,285000000.0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 param_sayisi=2.78e+08 ∈ [270000000.0,285000000.0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 egitim_sure_sn=9.61 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 egitim_sure_sn=8.99 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 egitim_sure_sn=46.5 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 egitim_sure_sn=43.38 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 egitim_sure_sn=10.42 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 egitim_sure_sn=12.31 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 egitim_sure_sn=50.09 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 egitim_sure_sn=42.2 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 val_macro_f1=0.4502 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 val_macro_f1=0.3666 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 val_macro_f1=0.4799 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 val_macro_f1=0.453 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 val_macro_f1=0.5436 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 val_macro_f1=0.4128 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 val_macro_f1=0.5154 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 val_macro_f1=0.479 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 valfs_macro_f1=0.4667 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 valfs_macro_f1=0.3558 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 valfs_macro_f1=0.5436 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 valfs_macro_f1=0.46 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 valfs_macro_f1=0.5893 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 valfs_macro_f1=0.4128 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 valfs_macro_f1=0.5703 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 valfs_macro_f1=0.479 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 kshot_ayni_H02=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 secim_sha_H02_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 onek_uygulandi=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 onek_uygulandi=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 onek_uygulandi=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 onek_uygulandi=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 onek_uygulandi=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 onek_uygulandi=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 onek_uygulandi=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 onek_uygulandi=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 govde_normalize=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 govde_normalize=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 govde_normalize=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 govde_normalize=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 govde_normalize=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 govde_normalize=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 govde_normalize=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 govde_normalize=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k2/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k2/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_offe_k8/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05a_setfit_e5_h02sec_tsat_k8/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
