# Beklenti Kapısı — kuyruk `k4-t3-H06a-a3` aşama 3 → **İHLAL — BÜYÜK KOŞUMA GEÇİLMEZ**
*2026-10-02 03:35* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t3-H06a-a3.beklenti.json` · 42 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H06a_setfit_emrecan_emsec_offe_k4 | 5 | 0.5656 | 0.4521, 0.6397, 0.5756, 0.626, 0.5347 | 50.6 |
| H06a_setfit_emrecan_emsec_tsat_k4 | 5 | 0.5335 | 0.5717, 0.5096, 0.5392, 0.5367, 0.5103 | 35.2 |
| H06a_setfit_emrecan_emsec_offe_k16 | 5 | 0.7054 | 0.6732, 0.7349, 0.6842, 0.71, 0.7249 | 125.0 |
| H06a_setfit_emrecan_emsec_tsat_k16 | 5 | 0.5802 | 0.5686, 0.6278, 0.5724, 0.5951, 0.5371 | 88.8 |
| H06a_setfit_emrecan_emsec_offe_k32 | 5 | 0.7579 | 0.74, 0.7999, 0.75, 0.7348, 0.7649 | 211.9 |
| H06a_setfit_emrecan_emsec_tsat_k32 | 5 | 0.6239 | 0.6338, 0.6092, 0.6278, 0.6173, 0.6316 | 164.2 |
| H06a_setfit_emrecan_emsec_offe_k2 | 3 | 0.5769 | 0.6226, 0.4751, 0.6329 | 44.4 |
| H06a_setfit_emrecan_emsec_tsat_k2 | 3 | 0.517 | 0.4163, 0.5684, 0.5663 | 26.0 |
| H06a_setfit_emrecan_emsec_offe_k8 | 3 | 0.6775 | 0.6289, 0.6985, 0.7049 | 74.2 |
| H06a_setfit_emrecan_emsec_tsat_k8 | 3 | 0.5624 | 0.5873, 0.548, 0.5518 | 53.9 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_offe_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_tsat_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_offe_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_tsat_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_offe_k32: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_tsat_k32: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06a_setfit_emrecan_emsec_tsat_k8: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | min_kosum | 42 başarılı koşum (en az 5) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k2: ort 0.5769 ∈ [0.333, 0.8] (alt: k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🔴 İHLAL | aralik | H06a_setfit_emrecan_emsec_offe_k2: ort 0.5769 ∉ [0.0, 0.576336] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_offe_k2 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.476336 (20261001-232945_H04_setfit_emrecan_h02sec_offe_k2_s0, 20261001-233254_H04_setfit_emrecan_h02sec_offe_k2_s1, 20261001-235858_H04_setfit_emrecan_h02sec_offe_k2_s2, 20261002-001600_H04_setfit_emrecan_h02sec_offe_k2_s3, 20261002-003128_H04_setfit_emrecan_h02sec_offe_k2_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H06a seed'leri [2, 3, 4] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k4: ort 0.5656 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k4: ort 0.5656 ∈ [0.0, 0.655425] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_offe_k4 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.555425 (20261001-233613_H04_setfit_emrecan_h02sec_offe_k4_s0, 20261001-234701_H04_setfit_emrecan_h02sec_offe_k4_s1, 20261002-000027_H04_setfit_emrecan_h02sec_offe_k4_s2, 20261002-001720_H04_setfit_emrecan_h02sec_offe_k4_s3, 20261002-003252_H04_setfit_emrecan_h02sec_offe_k4_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada 5 seed'in hepsi var.) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k8: ort 0.6775 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k8: ort 0.6775 ∈ [0.0, 0.759542] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_offe_k8 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.659542 (20261001-233048_H04_setfit_emrecan_h02sec_offe_k8_s0, 20261001-233406_H04_setfit_emrecan_h02sec_offe_k8_s1, 20261002-000245_H04_setfit_emrecan_h02sec_offe_k8_s2, 20261002-001853_H04_setfit_emrecan_h02sec_offe_k8_s3, 20261002-003435_H04_setfit_emrecan_h02sec_offe_k8_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H06a seed'leri [2, 3, 4] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k16: ort 0.7054 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k16: ort 0.7054 ∈ [0.0, 0.779923] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_offe_k16 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.679923 (20261001-233742_H04_setfit_emrecan_h02sec_offe_k16_s0, 20261001-234834_H04_setfit_emrecan_h02sec_offe_k16_s1, 20261002-000532_H04_setfit_emrecan_h02sec_offe_k16_s2, 20261002-002103_H04_setfit_emrecan_h02sec_offe_k16_s3, 20261002-003700_H04_setfit_emrecan_h02sec_offe_k16_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada 5 seed'in hepsi var.) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k32: ort 0.7579 ∈ [0.443, 0.8] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k32: ort 0.7579 ∈ [0.0, 0.843779] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_offe_k32 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.743779 (20261001-234051_H04_setfit_emrecan_h02sec_offe_k32_s0, 20261001-235209_H04_setfit_emrecan_h02sec_offe_k32_s1, 20261002-000902_H04_setfit_emrecan_h02sec_offe_k32_s2, 20261002-002453_H04_setfit_emrecan_h02sec_offe_k32_s3, 20261002-004024_H04_setfit_emrecan_h02sec_offe_k32_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada 5 seed'in hepsi var.) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_offe_k32: ort 0.7579 ∈ [0.643779, 1.0] (YÖN/TEŞHİS (kart H06a, k=32): varyant − H04 ≥ −0.10 (daha büyük düşüş ≈ seçim hatası: sınıf etiketi karışması, yinelenen id, yanlış önbellek) → İHLAL = teşhis, ÖLDÜR değil. H04 5-seed ort 0.743779.) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k2: ort 0.517 ∈ [0.167, 0.7] (alt: k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k2: ort 0.517 ∈ [0.0, 0.566917] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_tsat_k2 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.466917 (20261001-233025_H04_setfit_emrecan_h02sec_tsat_k2_s0, 20261001-233338_H04_setfit_emrecan_h02sec_tsat_k2_s1, 20261001-235944_H04_setfit_emrecan_h02sec_tsat_k2_s2, 20261002-001653_H04_setfit_emrecan_h02sec_tsat_k2_s3, 20261002-003222_H04_setfit_emrecan_h02sec_tsat_k2_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H06a seed'leri [2, 3, 4] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k4: ort 0.5335 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k4: ort 0.5335 ∈ [0.0, 0.609792] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_tsat_k4 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.509792 (20261001-233703_H04_setfit_emrecan_h02sec_tsat_k4_s0, 20261001-234753_H04_setfit_emrecan_h02sec_tsat_k4_s1, 20261002-000143_H04_setfit_emrecan_h02sec_tsat_k4_s2, 20261002-001817_H04_setfit_emrecan_h02sec_tsat_k4_s3, 20261002-003356_H04_setfit_emrecan_h02sec_tsat_k4_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada 5 seed'in hepsi var.) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k8: ort 0.5624 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k8: ort 0.5624 ∈ [0.0, 0.659644] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_tsat_k8 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.559644 (20261001-233200_H04_setfit_emrecan_h02sec_tsat_k8_s0, 20261001-233518_H04_setfit_emrecan_h02sec_tsat_k8_s1, 20261002-000419_H04_setfit_emrecan_h02sec_tsat_k8_s2, 20261002-002006_H04_setfit_emrecan_h02sec_tsat_k8_s3, 20261002-003603_H04_setfit_emrecan_h02sec_tsat_k8_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada H06a seed'leri [2, 3, 4] (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i teşhis edilir, karar 5 seed'le verilir (k4_karar.py).) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k16: ort 0.5802 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k16: ort 0.5802 ∈ [0.0, 0.726165] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_tsat_k16 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.626165 (20261001-233931_H04_setfit_emrecan_h02sec_tsat_k16_s0, 20261001-235030_H04_setfit_emrecan_h02sec_tsat_k16_s1, 20261002-000722_H04_setfit_emrecan_h02sec_tsat_k16_s2, 20261002-002318_H04_setfit_emrecan_h02sec_tsat_k16_s3, 20261002-003857_H04_setfit_emrecan_h02sec_tsat_k16_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada 5 seed'in hepsi var.) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k32: ort 0.6239 ∈ [0.276, 0.7] (alt: k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5) (kart H06a beklenti taslağı 'aralik' — H01–H04 ile aynı)) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k32: ort 0.6239 ∈ [0.0, 0.709363] (TAVAN (ebeveyn-göreli, kart H06a 'tavan' en_cok +0.10 = kart hücre tavanı, İNCELE eşiği +0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2) × 2): H06a hücre ort. − H04_setfit_emrecan_h02sec_tsat_k32 hücre ort. ≤ +0.10. H04 referansı = 5 seed'lik hücre ortalaması 0.609363 (20261001-234408_H04_setfit_emrecan_h02sec_tsat_k32_s0, 20261001-235601_H04_setfit_emrecan_h02sec_tsat_k32_s1, 20261002-001316_H04_setfit_emrecan_h02sec_tsat_k32_s2, 20261002-002902_H04_setfit_emrecan_h02sec_tsat_k32_s3, 20261002-004327_H04_setfit_emrecan_h02sec_tsat_k32_s4); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi (tur-2 ile aynı). Bu aşamada 5 seed'in hepsi var.) |
| 🟢 OK | aralik | H06a_setfit_emrecan_emsec_tsat_k32: ort 0.6239 ∈ [0.509363, 1.0] (YÖN/TEŞHİS (kart H06a, k=32): varyant − H04 ≥ −0.10 (daha büyük düşüş ≈ seçim hatası: sınıf etiketi karışması, yinelenen id, yanlış önbellek) → İHLAL = teşhis, ÖLDÜR değil. H04 5-seed ort 0.609363.) |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s2 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s3 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s4 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s2 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s3 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s4 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s2 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s3 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s4 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s0 egitim_sure_sn=13.05 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s0 egitim_sure_sn=18.5 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s0 egitim_sure_sn=84.84 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s0 egitim_sure_sn=73.23 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s0 egitim_sure_sn=165.5 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s0 egitim_sure_sn=158.8 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s1 egitim_sure_sn=19.45 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s1 egitim_sure_sn=21 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s1 egitim_sure_sn=105.1 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s1 egitim_sure_sn=81.23 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s1 egitim_sure_sn=176.8 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s1 egitim_sure_sn=143.8 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s2 egitim_sure_sn=10.43 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s2 egitim_sure_sn=10.99 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s2 egitim_sure_sn=16.57 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s2 egitim_sure_sn=18.18 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s2 egitim_sure_sn=32.16 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s2 egitim_sure_sn=39.84 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s2 egitim_sure_sn=81.56 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s2 egitim_sure_sn=65.89 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s2 egitim_sure_sn=176.1 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s2 egitim_sure_sn=149.5 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s3 egitim_sure_sn=9.82 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s3 egitim_sure_sn=10.93 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s3 egitim_sure_sn=17.55 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s3 egitim_sure_sn=20.06 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s3 egitim_sure_sn=43.48 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s3 egitim_sure_sn=40.27 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s3 egitim_sure_sn=100.2 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s3 egitim_sure_sn=74.77 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s3 egitim_sure_sn=182.1 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s3 egitim_sure_sn=150.4 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s4 egitim_sure_sn=8.75 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s4 egitim_sure_sn=9.19 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s4 egitim_sure_sn=21.97 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s4 egitim_sure_sn=18.61 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s4 egitim_sure_sn=48.5 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s4 egitim_sure_sn=35.44 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s4 egitim_sure_sn=89.05 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s4 egitim_sure_sn=71.97 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s4 egitim_sure_sn=192.2 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s4 egitim_sure_sn=140.4 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s0 val_macro_f1=0.4939 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s0 val_macro_f1=0.5316 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s0 val_macro_f1=0.6142 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s0 val_macro_f1=0.5579 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s0 val_macro_f1=0.6653 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s0 val_macro_f1=0.5913 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s1 val_macro_f1=0.5376 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s1 val_macro_f1=0.4884 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s1 val_macro_f1=0.6944 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s1 val_macro_f1=0.5949 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s1 val_macro_f1=0.732 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s1 val_macro_f1=0.5568 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s2 val_macro_f1=0.5461 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s2 val_macro_f1=0.3969 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s2 val_macro_f1=0.4598 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s2 val_macro_f1=0.5345 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s2 val_macro_f1=0.4641 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s2 val_macro_f1=0.5886 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s2 val_macro_f1=0.6736 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s2 val_macro_f1=0.565 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s2 val_macro_f1=0.6895 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s2 val_macro_f1=0.6023 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s3 val_macro_f1=0.3162 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s3 val_macro_f1=0.5237 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s3 val_macro_f1=0.5171 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s3 val_macro_f1=0.5021 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s3 val_macro_f1=0.6215 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s3 val_macro_f1=0.5281 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s3 val_macro_f1=0.6741 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s3 val_macro_f1=0.5802 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s3 val_macro_f1=0.6719 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s3 val_macro_f1=0.5972 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s4 val_macro_f1=0.5613 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s4 val_macro_f1=0.5214 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s4 val_macro_f1=0.4324 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s4 val_macro_f1=0.4871 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s4 val_macro_f1=0.6239 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s4 val_macro_f1=0.5577 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s4 val_macro_f1=0.6778 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s4 val_macro_f1=0.5173 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s4 val_macro_f1=0.68 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s4 val_macro_f1=0.6128 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s2 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s3 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s4 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s0 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s0 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s0 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s0 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s0 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s0 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s1 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s1 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s1 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s1 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s1 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s1 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s2 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s2 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s2 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s2 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s2 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s2 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s2 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s2 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s2 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s2 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s3 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s3 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s3 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s3 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s3 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s3 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s3 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s3 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s3 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s3 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s4 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s4 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s4 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s4 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s4 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s4 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s4 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s4 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s4 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s4 secim_gomme_emrecan=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s2 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s2 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s2 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s2 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s2 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s2 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s2 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s2 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s2 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s2 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s3 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s3 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s3 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s3 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s3 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s3 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s3 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s3 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s3 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s3 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s4 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s4 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s4 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s4 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s4 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s4 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s4 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s4 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s4 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s4 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s0 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s1 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s2 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s2 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s2 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s2 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s2 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s2 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s2 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s2 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s2 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s2 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s3 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s3 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s3 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s3 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s3 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s3 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s3 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s3 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s3 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s3 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k2/s4 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k2/s4 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k4/s4 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k4/s4 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k8/s4 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k8/s4 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k16/s4 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k16/s4 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_offe_k32/s4 plasebo_metrik_ayni_H04=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06a_setfit_emrecan_emsec_tsat_k32/s4 plasebo_metrik_ayni_H04=0 ∈ [0,0] |

## Yapılacak
1. Koşum kuyruğu durdu; sıradaki aşama başlatılmadı.
2. Her İHLAL için hata hipotezi kur (beklenti-ihlali.md): kurulum/veri yolu/seed/metrik hesabı.
3. Düzeltme sonra duman aşamasından yeniden; aynı kuyruk adı tekrar koşulmaz (`<ad>-v2`).
4. Beklenti yanlışsa: kaynağıyla düzelt (eşiği sonucu geçirmek için gevşetme yasak).
