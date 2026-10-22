# Leaderboard — metrik `valfs_macro_f1` (yüksek iyi), baseline `YOK_hucre_bazli`

| # | varyant | n seed | ort ± std | min / max | Δ vs baseline | p (eşleştirilmiş) | durum |
|---|---|---|---|---|---|---|---|
| 1 | baseline_ft_berturk_offe_k32 | 5 | 0.6534 ± 0.0324 | 0.6124 / 0.6889 | — | p=— (n=0) | OK |
| 2 | baseline_setfit_mmpnet_offe_k32 | 5 | 0.6498 ± 0.0175 | 0.6248 / 0.6726 | — | p=— (n=0) | OK |
| 3 | baseline_setfit_mmpnet_offe_k8 | 5 | 0.627 ± 0.0367 | 0.5815 / 0.67 | — | p=— (n=0) | OK |
| 4 | baseline_setfit_mmpnet_offe_k16 | 5 | 0.6247 ± 0.0524 | 0.5665 / 0.6848 | — | p=— (n=0) | OK |
| 5 | duman_setfit_mmpnet_offe_k2 | 1 | 0.605 ± 0 | 0.605 / 0.605 | — | p=— (n=0) | YETERSİZ SEED (<3) |
| 6 | baseline_ft_berturk_offe_k16 | 5 | 0.5951 ± 0.065 | 0.5088 / 0.6714 | — | p=— (n=0) | OK |
| 7 | baseline_ft_berturk_tsat_k32 | 5 | 0.5759 ± 0.0185 | 0.5566 / 0.6052 | — | p=— (n=0) | OK |
| 8 | baseline_setfit_mmpnet_offe_k4 | 5 | 0.5691 ± 0.0742 | 0.4851 / 0.644 | — | p=— (n=0) | OK |
| 9 | baseline_ft_berturk_offe_k2 | 5 | 0.5646 ± 0.0383 | 0.5334 / 0.6086 | — | p=— (n=0) | OK |
| 10 | baseline_ft_berturk_offe_k8 | 5 | 0.5493 ± 0.0704 | 0.4399 / 0.6317 | — | p=— (n=0) | OK |
| 11 | baseline_setfit_mmpnet_tsat_k32 | 5 | 0.5452 ± 0.0164 | 0.5253 / 0.5636 | — | p=— (n=0) | OK |
| 12 | baseline_ft_berturk_offe_k4 | 5 | 0.5269 ± 0.0779 | 0.4172 / 0.5885 | — | p=— (n=0) | OK |
| 13 | baseline_setfit_mmpnet_tsat_k16 | 5 | 0.5238 ± 0.0201 | 0.494 / 0.5446 | — | p=— (n=0) | OK |
| 14 | baseline_setfit_mmpnet_tsat_k8 | 5 | 0.4947 ± 0.0641 | 0.4073 / 0.5649 | — | p=— (n=0) | OK |
| 15 | baseline_ft_berturk_tsat_k16 | 5 | 0.4934 ± 0.0365 | 0.4357 / 0.5325 | — | p=— (n=0) | OK |
| 16 | baseline_setfit_mmpnet_offe_k2 | 5 | 0.4695 ± 0.0993 | 0.3528 / 0.5739 | — | p=— (n=0) | OK |
| 17 | baseline_ft_berturk_tsat_k8 | 5 | 0.4221 ± 0.0276 | 0.3913 / 0.452 | — | p=— (n=0) | OK |
| 18 | baseline_setfit_mmpnet_tsat_k4 | 5 | 0.408 ± 0.0689 | 0.322 / 0.4998 | — | p=— (n=0) | OK |
| 19 | baseline_setfit_mmpnet_tsat_k2 | 5 | 0.3779 ± 0.0836 | 0.2648 / 0.5006 | — | p=— (n=0) | OK |
| 20 | duman_ft_berturk_offe_k2 | 1 | 0.3736 ± 0 | 0.3736 / 0.3736 | — | p=— (n=0) | YETERSİZ SEED (<3) |
| 21 | baseline_ft_berturk_tsat_k4 | 5 | 0.3713 ± 0.0567 | 0.2958 / 0.4268 | — | p=— (n=0) | OK |
| 22 | kapiB_duman | 1 | 0.3333 ± 0 | 0.3333 / 0.3333 | — | p=— (n=0) | YETERSİZ SEED (<3) |
| 23 | baseline_ft_berturk_tsat_k2 | 5 | 0.2996 ± 0.0417 | 0.268 / 0.3681 | — | p=— (n=0) | OK |

_Yalnız damgalı (rc=0, metrics var) koşumlar sayıldı. n<3 varyant makaleye giremez._

## Hücre bazlı tablo (set × k × yöntem; n=5 seed, ort ± std) — `scripts/analiz_leaderboard_hucre.py`

Ana metrik `valfs_macro_f1` (val_fewshot, sınıf-dengeli; OffE 200, TSAT 300). `val_*` = tam val (doğal sınıf önseli; OffE 3.174, TSAT 593).
Süre = `egitim_sure_sn` (yalnız eğitim, GTX 1650).

| set | k | yöntem | n | valfs makro-F1 | val makro-F1 | valfs acc | val acc | eğitim s |
|---|---|---|---|---|---|---|---|---|
| offe | 2 | ft_berturk | 5 | 0.565 ± 0.038 | 0.442 ± 0.080 | 0.583 ± 0.023 | 0.466 ± 0.106 | 10 |
| offe | 2 | setfit_mmpnet | 5 | 0.469 ± 0.099 | 0.421 ± 0.168 | 0.526 ± 0.056 | 0.487 ± 0.218 | 12 |
| offe | 4 | ft_berturk | 5 | 0.527 ± 0.078 | 0.437 ± 0.100 | 0.557 ± 0.051 | 0.468 ± 0.136 | 19 |
| offe | 4 | setfit_mmpnet | 5 | 0.569 ± 0.074 | 0.513 ± 0.054 | 0.588 ± 0.065 | 0.599 ± 0.107 | 25 |
| offe | 8 | ft_berturk | 5 | 0.549 ± 0.070 | 0.509 ± 0.079 | 0.567 ± 0.074 | 0.585 ± 0.134 | 36 |
| offe | 8 | setfit_mmpnet | 5 | 0.627 ± 0.037 | 0.533 ± 0.065 | 0.635 ± 0.030 | 0.577 ± 0.096 | 50 |
| offe | 16 | ft_berturk | 5 | 0.595 ± 0.065 | 0.498 ± 0.063 | 0.603 ± 0.062 | 0.546 ± 0.089 | 75 |
| offe | 16 | setfit_mmpnet | 5 | 0.625 ± 0.052 | 0.569 ± 0.047 | 0.630 ± 0.051 | 0.624 ± 0.071 | 102 |
| offe | 32 | ft_berturk | 5 | 0.653 ± 0.032 | 0.581 ± 0.046 | 0.657 ± 0.030 | 0.637 ± 0.064 | 157 |
| offe | 32 | setfit_mmpnet | 5 | 0.650 ± 0.018 | 0.577 ± 0.018 | 0.654 ± 0.015 | 0.624 ± 0.029 | 209 |
| tsat | 2 | ft_berturk | 5 | 0.300 ± 0.042 | 0.314 ± 0.025 | 0.339 ± 0.034 | 0.388 ± 0.042 | 15 |
| tsat | 2 | setfit_mmpnet | 5 | 0.378 ± 0.084 | 0.377 ± 0.093 | 0.418 ± 0.061 | 0.436 ± 0.107 | 10 |
| tsat | 4 | ft_berturk | 5 | 0.371 ± 0.057 | 0.348 ± 0.039 | 0.377 ± 0.058 | 0.354 ± 0.042 | 22 |
| tsat | 4 | setfit_mmpnet | 5 | 0.408 ± 0.069 | 0.399 ± 0.074 | 0.436 ± 0.045 | 0.433 ± 0.080 | 20 |
| tsat | 8 | ft_berturk | 5 | 0.422 ± 0.028 | 0.415 ± 0.022 | 0.430 ± 0.029 | 0.443 ± 0.032 | 43 |
| tsat | 8 | setfit_mmpnet | 5 | 0.495 ± 0.064 | 0.483 ± 0.049 | 0.502 ± 0.059 | 0.513 ± 0.062 | 41 |
| tsat | 16 | ft_berturk | 5 | 0.493 ± 0.036 | 0.476 ± 0.036 | 0.496 ± 0.040 | 0.485 ± 0.036 | 97 |
| tsat | 16 | setfit_mmpnet | 5 | 0.524 ± 0.020 | 0.495 ± 0.033 | 0.526 ± 0.019 | 0.506 ± 0.051 | 79 |
| tsat | 32 | ft_berturk | 5 | 0.576 ± 0.018 | 0.549 ± 0.024 | 0.579 ± 0.018 | 0.567 ± 0.024 | 197 |
| tsat | 32 | setfit_mmpnet | 5 | 0.545 ± 0.016 | 0.520 ± 0.018 | 0.545 ± 0.017 | 0.527 ± 0.017 | 169 |

**Ana metrik (ön-kayıt: 2 set × 5 k eşit ağırlık) — ft_berturk: 0.5052**

**Ana metrik (ön-kayıt: 2 set × 5 k eşit ağırlık) — setfit_mmpnet: 0.5290**
