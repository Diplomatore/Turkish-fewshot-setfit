# Replikasyon Kapısı — YEŞİL
*2026-10-01 18:13* · metrik `rep_macro_f1` (yüksek iyi)

| | değer |
|---|---|
| Literatür değeri/aralığı | 0.814 – 0.823 |
| Kaynak | Safaya et al. 2022 Mukayese Tab.8 (BERTurk 0.823) + Zampieri et al. 2020 OffensEval Tab.11 (KUISAIL BERTurk-CNN 0.8141; top-4 0.8101–0.8258) |
| Tolerans (mutlak) | ±0.01 → kabul aralığı [0.804, 0.833] |
| Bizim baseline (kapiB_ft_berturk_offe_full) | **0.8084 ± 0.00455** (n=3 seed: 0, 1, 2) |
| Seed değerleri | 0.808, 0.8132, 0.8041 |

**Karar:** YEŞİL — Baseline literatür aralığını tolerans içinde tekrarlıyor. Manipülasyon fazı açılabilir.

Bu tablo makalenin Deneysel Kurulum bölümüne "baseline replikasyonu" olarak girer
(literatür değeri `kaynak: literatur` etiketiyle evidence.json'a alınır).
