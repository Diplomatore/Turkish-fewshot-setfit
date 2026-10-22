# Replikasyon Kapısı — YEŞİL
*2026-10-01 02:21* · metrik `rep_accuracy` (yüksek iyi)

| | değer |
|---|---|
| Literatür değeri/aralığı | 0.436 – 0.444 |
| Kaynak | Tunstall et al. 2022 arXiv:2209.11055 Tab.2 (SST-5,N=8,43.6±3.0,10 split) + Helmeczi et al. 2023 arXiv:2306.08058 Tab.10 (44.4±0.8,3 split) |
| Tolerans (mutlak) | ±0.03 → kabul aralığı [0.406, 0.474] |
| Bizim baseline (kapiA_setfit_sst5_k8) | **0.4289 ± 0.0194** (n=5 seed: 0, 1, 2, 3, 4) |
| Seed değerleri | 0.4122, 0.4516, 0.4113, 0.4475, 0.4217 |

**Karar:** YEŞİL — Baseline literatür aralığını tolerans içinde tekrarlıyor. Manipülasyon fazı açılabilir.

Bu tablo makalenin Deneysel Kurulum bölümüne "baseline replikasyonu" olarak girer
(literatür değeri `kaynak: literatur` etiketiyle evidence.json'a alınır).
