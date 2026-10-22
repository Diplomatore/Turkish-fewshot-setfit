# Leaderboard — VALIDATION (K6 devri sürümü, 2026-10-03)

*Üretici: `scripts/k5_ablasyon_leaderboard.py` (CPU; runs/ salt-okunur). Önceki sürüm `sonuclar/_arsiv/leaderboard.99d3c918.md` / `leaderboard.aded516d.csv` (K3 sonu, yalnız baseline'lar).*

**Kapsam.** Yalnız damgalı (`.done` rc=0 + metrics_var) validation koşumları: 523 koşum (`leaderboard_kosum.csv`). `test_` önekli 225 K5 test koşumu bu tabloya **girmez** → `leaderboard_test.md`. Karar metriği `valfs_macro_f1` (OffE 200 / TSAT 300 dengeli `val_fewshot`; TTC'de val = val_fewshot, 340). Koşum seçimi `analiz_tur1.topla` kuralı (varyant tam eşleşme, aşama 2–3; duman/kontrol hariç). Yetim `20261001-041953_baseline_setfit_mmpnet_tsat_k16_s3` (rc=96) dışlandı.

## 1. Sistem düzeyi — ön-kayıtlı ana metrik (OffE + TSAT `val_fewshot`, 2 set × 5 k eşit ağırlık; n = 50 üçlü, 5 seed)

| # | sistem | varyant | ana metrik | std (seed, n=5) | min / max (seed) | ebeveyn | Δ vs ebeveyn (puan) | d>0/d<0 | p (tek yönlü, kart) | Δ vs kök (puan) | p vs kök (iki yönlü) | tam-val (ikincil) | karar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | H06a | `H06a_setfit_emrecan_emsec` | **0.6061** | 0.0103 | 0.5908 / 0.6159 | H04 | +1.74 | 31/19 | 0.0394 | +7.71 | 6.3e-09 | 0.5596 | İNCELE (TUT-eşdeğeri sayılmadı; kullanıcı 2026-10-02 07:40) |
| 2 | H04 | `H04_setfit_emrecan_h02sec` | **0.5887** | 0.0099 | 0.5803 / 0.6044 | H02 | +1.89 | 37/13 | 0.0017 | +5.97 | 4.3e-06 | 0.5512 | TUT (nihai) |
| 3 | H02 | `H02_setfit_mmpnet_kmeans` | **0.5697** | 0.0208 | 0.5409 / 0.5957 | EB | +4.08 | 35/15 | 0.00017 | +4.08 | 0.00034 | 0.5328 | TUT |
| 4 | H01 | `H01_setfit_emrecan` | **0.5670** | 0.0216 | 0.5435 / 0.5894 | EB | +3.80 | 38/12 | 0.00032 | +3.80 | 0.00065 | 0.5164 | TUT |
| 5 | EB | `baseline_setfit_mmpnet` | **0.5290** | 0.0205 | 0.5002 / 0.5551 | — | — | — | — | — | — | 0.4884 | kök baseline (rakip) |
| 6 | H05a | `H05a_setfit_e5_h02sec` | **0.5282** | 0.0184 | 0.5046 / 0.5485 | H04 | -6.05 | 4/46 | 1.0000 | -0.08 | 0.9771 | 0.4885 | ÖLDÜR |
| 7 | H03 | `H03_setfit_mmpnet_metasil` | **0.5255** | 0.0148 | 0.5091 / 0.5411 | EB | -0.35 | 24/26 | 0.7332 | -0.35 | 0.5399 | 0.4885 | ÖLDÜR |
| 8 | FT | `baseline_ft_berturk` | **0.5051** | 0.0189 | 0.4799 / 0.5303 | — | — | — | — | -2.38 | 0.0145 | 0.4568 | rakip |

- Karar kuralı (kartlar): TUT ⇔ 50/50 üçlü, Δ_ana > 0, tek yönlü Wilcoxon p < 0.05 ve İNCELE tetiklenmedi. Değerler `karar-H0x.md` ile birebir (denetim `ablasyon_kontrol.json`).
- FT-BERTurk karar zincirinde değildir (rakip). H03/H05a ÖLDÜR, H06a İNCELE: ebeveyn olmadılar; H06a testte koşulmadı (Sınırlılıklar).
- Ana metrikte sıralama ≠ seçim: H06a'nın ana metriği H04'ten yüksek, ancak İNCELE'de kaldı (OffE k=2 hücre tavanı +0.114 > +0.10); kullanıcı kararı 2026-10-02 07:40 ile nihai sistem H04.

## 2. TTC-3600 val — seçimden bağımsız doğrulama (K5, ön-kayıt madde 3; 5 k × 5 seed = 25 çift)

| sistem | varyant | 5k ort. | std (seed) | Δ vs SetFit-mmpnet (puan) | d>0/d<0 | p (tek yönlü) | karar |
|---|---|---|---|---|---|---|---|
| EB | `baseline_setfit_mmpnet_ttc` | 0.8717 | 0.0281 | — | — | — | rakip |
| FT | `baseline_ft_berturk_ttc` | 0.8091 | 0.0607 | — | — | — | rakip |
| H04 | `H04_setfit_emrecan_h02sec_ttc` | 0.8999 | 0.0072 | +2.82 | 20/5 | 0.00073 | GENELLEŞTİ |

## 3. Hücre tablosu — valfs makro-F1, ort ± std (n = 5 seed); Δ hücre ebeveynine göre, p iki yönlü Wilcoxon (n=5'te en küçük olası p = 0.0625 → hücre kararı YOK)

**OffensEval-TR**

| sistem (ebeveyn) | k=2 | k=4 | k=8 | k=16 | k=32 |
|---|---|---|---|---|---|
| EB (—) | 0.470 ± 0.099 | 0.569 ± 0.074 | 0.627 ± 0.037 | 0.625 ± 0.052 | 0.650 ± 0.018 |
| FT (—) | 0.565 ± 0.038 | 0.527 ± 0.078 | 0.549 ± 0.070 | 0.595 ± 0.065 | 0.653 ± 0.032 |
| H01 (EB) | 0.558 ± 0.046 (+8.8; 3/5; p=0.3125) | 0.576 ± 0.072 (+0.7; 2/5; p=0.8125) | 0.639 ± 0.033 (+1.2; 4/5; p=0.4375) | 0.641 ± 0.046 (+1.6; 4/5; p=0.4375) | 0.708 ± 0.019 (+5.9; 5/5; p=0.0625) |
| H02 (EB) | 0.588 ± 0.051 (+11.8; 3/5; p=0.3125) | 0.598 ± 0.080 (+2.9; 3/5; p=0.6250) | 0.609 ± 0.065 (-1.8; 1/5; p=0.4375) | 0.666 ± 0.036 (+4.1; 4/5; p=0.1250) | 0.664 ± 0.029 (+1.5; 4/5; p=0.4375) |
| H03 (EB) | 0.463 ± 0.102 (-0.6; 2/5; p=0.8125) | 0.548 ± 0.097 (-2.1; 1/5; p=0.1875) | 0.610 ± 0.051 (-1.7; 1/5; p=0.4375) | 0.630 ± 0.034 (+0.5; 3/5; p=0.8125) | 0.653 ± 0.010 (+0.3; 4/5; p=0.6250) |
| H04 (H02) | 0.476 ± 0.103 (-11.1; 1/5; p=0.1875) | 0.555 ± 0.032 (-4.3; 2/5; p=0.4375) | 0.660 ± 0.060 (+5.1; 5/5; p=0.0625) | 0.680 ± 0.040 (+1.4; 3/5; p=0.8125) | 0.744 ± 0.029 (+7.9; 5/5; p=0.0625) |
| H05a (H04) | 0.514 ± 0.046 (+3.8; 3/5; p=0.6250) | 0.493 ± 0.019 (-6.3; 0/5; p=0.0625) | 0.564 ± 0.028 (-9.6; 0/5; p=0.0625) | 0.603 ± 0.047 (-7.7; 0/5; p=0.0625) | 0.642 ± 0.049 (-10.2; 0/5; p=0.0625) |
| H06a (H04) | 0.590 ± 0.065 (+11.4; 4/5; p=0.1250) | 0.566 ± 0.076 (+1.0; 3/5; p=0.8125) | 0.679 ± 0.032 (+1.9; 3/5; p=0.6250) | 0.705 ± 0.026 (+2.6; 4/5; p=0.3125) | 0.758 ± 0.026 (+1.4; 3/5; p=0.3125) |

**TSATweets**

| sistem (ebeveyn) | k=2 | k=4 | k=8 | k=16 | k=32 |
|---|---|---|---|---|---|
| EB (—) | 0.378 ± 0.084 | 0.408 ± 0.069 | 0.495 ± 0.064 | 0.524 ± 0.020 | 0.545 ± 0.016 |
| FT (—) | 0.300 ± 0.042 | 0.371 ± 0.057 | 0.422 ± 0.028 | 0.493 ± 0.037 | 0.576 ± 0.019 |
| H01 (EB) | 0.406 ± 0.082 (+2.8; 2/5; p=0.8125) | 0.473 ± 0.057 (+6.5; 4/5; p=0.1875) | 0.530 ± 0.034 (+3.5; 4/5; p=0.1250) | 0.556 ± 0.029 (+3.2; 5/5; p=0.0625) | 0.584 ± 0.030 (+3.8; 5/5; p=0.0625) |
| H02 (EB) | 0.425 ± 0.023 (+4.7; 4/5; p=0.3125) | 0.478 ± 0.037 (+7.0; 4/5; p=0.1250) | 0.518 ± 0.022 (+2.3; 2/5; p=0.8125) | 0.565 ± 0.024 (+4.2; 5/5; p=0.0625) | 0.586 ± 0.023 (+4.1; 5/5; p=0.0625) |
| H03 (EB) | 0.343 ± 0.062 (-3.5; 2/5; p=0.3125) | 0.417 ± 0.074 (+0.9; 3/5; p=0.8125) | 0.495 ± 0.046 (+0.0; 2/5; p=1.0000) | 0.523 ± 0.029 (-0.1; 3/5; p=1.0000) | 0.572 ± 0.040 (+2.7; 3/5; p=0.3125) |
| H04 (H02) | 0.467 ± 0.030 (+4.2; 4/5; p=0.1250) | 0.510 ± 0.037 (+3.2; 4/5; p=0.1250) | 0.560 ± 0.038 (+4.2; 4/5; p=0.1250) | 0.626 ± 0.021 (+6.1; 5/5; p=0.0625) | 0.609 ± 0.018 (+2.3; 4/5; p=0.1875) |
| H05a (H04) | 0.391 ± 0.045 (-7.6; 0/5; p=0.0625) | 0.465 ± 0.084 (-4.4; 1/5; p=0.3125) | 0.504 ± 0.037 (-5.5; 0/5; p=0.0625) | 0.545 ± 0.023 (-8.1; 0/5; p=0.0625) | 0.561 ± 0.019 (-4.9; 0/5; p=0.0625) |
| H06a (H04) | 0.496 ± 0.074 (+2.9; 3/5; p=0.4375) | 0.533 ± 0.026 (+2.4; 4/5; p=0.4375) | 0.529 ± 0.051 (-3.0; 2/5; p=0.3125) | 0.580 ± 0.034 (-4.6; 0/5; p=0.0625) | 0.624 ± 0.010 (+1.5; 5/5; p=0.0625) |

**TTC-3600 (val; yalnız EB, FT, H04)**

| sistem (ebeveyn) | k=2 | k=4 | k=8 | k=16 | k=32 |
|---|---|---|---|---|---|
| EB (—) | 0.758 ± 0.100 | 0.869 ± 0.030 | 0.900 ± 0.016 | 0.905 ± 0.024 | 0.927 ± 0.012 |
| FT (—) | 0.499 ± 0.167 | 0.769 ± 0.159 | 0.900 ± 0.023 | 0.924 ± 0.012 | 0.952 ± 0.008 |
| H04 (EB) | 0.782 ± 0.030 (+2.4; 2/5; p=1.0000) | 0.874 ± 0.023 (+0.5; 3/5; p=0.6250) | 0.932 ± 0.008 (+3.2; 5/5; p=0.0625) | 0.954 ± 0.007 (+4.9; 5/5; p=0.0625) | 0.957 ± 0.003 (+3.1; 5/5; p=0.0625) |

## 4. Replikasyon kapıları ve yardımcı koşumlar

| tür | varyant | n | metrik | ort ± std | durum |
|---|---|---|---|---|---|
| yardimci | `duman_H01_setfit_emrecan_tsat_k2` | 1 | valfs_macro_f1 | 0.2938 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `duman_H02_setfit_mmpnet_kmeans_tsat_k2` | 1 | valfs_macro_f1 | 0.1621 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `duman_H03_setfit_mmpnet_metasil_tsat_k2` | 1 | valfs_macro_f1 | 0.2731 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `duman_H04_setfit_emrecan_h02sec_tsat_k2` | 1 | valfs_macro_f1 | 0.4344 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `duman_H05a_setfit_e5_h02sec_tsat_k2` | 1 | valfs_macro_f1 | 0.3526 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `duman_H06a_setfit_emrecan_emsec_tsat_k2` | 1 | valfs_macro_f1 | 0.3188 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `duman_K5_H04_setfit_emrecan_h02sec_ttc_k2` | 1 | valfs_macro_f1 | 0.3725 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `duman_ft_berturk_offe_k2` | 1 | valfs_macro_f1 | 0.3736 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `duman_ft_berturk_ttc_k2` | 1 | valfs_macro_f1 | 0.0128 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `duman_setfit_mmpnet_offe_k2` | 1 | valfs_macro_f1 | 0.6050 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `duman_setfit_mmpnet_ttc_k2` | 1 | valfs_macro_f1 | 0.3913 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| replikasyon | `kapiA2_setfit_cr_k8` | 5 | rep_accuracy | 0.8943 ± 0.0099 | replikasyon kapısı (replikasyon*.md) |
| replikasyon | `kapiA_duman` | 1 | rep_accuracy | 0.3533 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| replikasyon | `kapiA_onucus_cr_R5` | 2 | rep_accuracy | 0.8871 ± 0.0056 | YETERSİZ SEED (<3) — makaleye girmez |
| replikasyon | `kapiA_onucus_sst5_R5` | 2 | rep_accuracy | 0.4057 ± 0.0202 | YETERSİZ SEED (<3) — makaleye girmez |
| replikasyon | `kapiA_onucus_sst5_R5_trcfg` | 2 | rep_accuracy | 0.4066 ± 0.0202 | YETERSİZ SEED (<3) — makaleye girmez |
| replikasyon | `kapiA_setfit_sst5_k8` | 5 | rep_accuracy | 0.4289 ± 0.0194 | replikasyon kapısı (replikasyon*.md) |
| replikasyon | `kapiA_setfit_sst5_k8_trcfg` | 5 | rep_accuracy | 0.4302 ± 0.0180 | replikasyon kapısı (replikasyon*.md) |
| replikasyon | `kapiB_duman` | 2 | valfs_macro_f1 | 0.3333 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| replikasyon | `kapiB_ft_berturk_offe_full` | 3 | rep_macro_f1 | 0.8084 ± 0.0046 | replikasyon kapısı (replikasyon*.md) |
| replikasyon | `kapiB_onucus_1ep` | 3 | valfs_macro_f1 | 0.7931 ± 0.0080 | ön-uçuş/yardımcı — makaleye girmez |
| yardimci | `kontrol_H02_ilkk_offe_k8` | 1 | valfs_macro_f1 | 0.6061 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `kontrol_H03_onislemeyok_offe_k8` | 1 | valfs_macro_f1 | 0.6061 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `kontrol_H04_ilkk_offe_k8` | 1 | valfs_macro_f1 | 0.6124 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `kontrol_H05a_emrecan_onekyok_offe_k8` | 1 | valfs_macro_f1 | 0.6371 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `kontrol_H06a_h02kshot_offe_k8` | 1 | valfs_macro_f1 | 0.6371 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `kontrol_K5_H04_ilkk_mmpnet_ttc_k2` | 1 | valfs_macro_f1 | 0.5829 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |
| yardimci | `tekrar_H04_setfit_emrecan_h02sec_offe_k2` | 1 | valfs_macro_f1 | 0.3837 ± 0.0000 | YETERSİZ SEED (<3) — makaleye girmez |

_Kapı ön-uçuş koşumlarında (`kapiA_onucus_*`, `kapiB_onucus_1ep`, `kapiB_duman`) `rep_*` metriği olmayanlarda `valfs_macro_f1` gösterilir (metrik sütunu); bunlar ölçüm/kurulum denemesidir._

_n<3 varyantlar (duman_/kontrol_/tekrar_, kapı dumanları) bilgi amaçlıdır; makaleye girmez. Kontrol satırları ebeveyn yolunu bit-bit üretmek için tasarlanmış tek koşumlardır (ilgili tahlil dosyalarında denetlendi). Replikasyon değerleri `rep_*` metriğidir (İngilizce resmî test / OffE tam-veri), `replikasyon*.md` ile aynı kaynak._

## 5. Kaynak ve denetim

- Tüm sayılar `runs/*/metrics.json` (seçilen koşumlar) → `leaderboard.csv` (özet) ve `leaderboard_kosum.csv` (koşum satırları).
- Ablasyon (kazanan zinciri) `ablasyon.csv` / `ablasyon.md`; test `leaderboard_test.md`.
