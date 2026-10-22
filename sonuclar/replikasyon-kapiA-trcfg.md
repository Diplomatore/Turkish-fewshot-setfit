# Replikasyon Kapısı — YEŞİL
*2026-10-01 02:21* · metrik `rep_accuracy` (yüksek iyi)

| | değer |
|---|---|
| Literatür değeri/aralığı | 0.436 – 0.444 |
| Kaynak | aynı (kapı A), TR SetFit ayarı: dondurulmuş sözcük gömmesi + grad checkpointing |
| Tolerans (mutlak) | ±0.03 → kabul aralığı [0.406, 0.474] |
| Bizim baseline (kapiA_setfit_sst5_k8_trcfg) | **0.4302 ± 0.018** (n=5 seed: 0, 1, 2, 3, 4) |
| Seed değerleri | 0.4163, 0.4511, 0.4122, 0.4475, 0.424 |

**Karar:** YEŞİL — Baseline literatür aralığını tolerans içinde tekrarlıyor. Manipülasyon fazı açılabilir.

Bu tablo makalenin Deneysel Kurulum bölümüne "baseline replikasyonu" olarak girer
(literatür değeri `kaynak: literatur` etiketiyle evidence.json'a alınır).
