# Replikasyon Kapısı — YEŞİL
*2026-10-01 02:21* · metrik `rep_accuracy` (yüksek iyi)

| | değer |
|---|---|
| Literatür değeri/aralığı | 0.885 – 0.885 |
| Kaynak | Tunstall et al. 2022 arXiv:2209.11055 Tab.2 (CR,N=8,88.5±1.9,10 split) |
| Tolerans (mutlak) | ±0.02 → kabul aralığı [0.865, 0.905] |
| Bizim baseline (kapiA2_setfit_cr_k8) | **0.8943 ± 0.00992** (n=5 seed: 0, 1, 2, 3, 4) |
| Seed değerleri | 0.9017, 0.8792, 0.9031, 0.8898, 0.8977 |

**Karar:** YEŞİL — Baseline literatür aralığını tolerans içinde tekrarlıyor. Manipülasyon fazı açılabilir.

Bu tablo makalenin Deneysel Kurulum bölümüne "baseline replikasyonu" olarak girer
(literatür değeri `kaynak: literatur` etiketiyle evidence.json'a alınır).
