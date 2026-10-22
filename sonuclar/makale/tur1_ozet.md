# Hakem tur-1 ek istatistikleri (makale için sonradan eklendi, 2026-10-04; açıklayıcı/duyarlılık, ön-kayıtsız)

Üretici: `scripts/makale_tur1_istatistik.py`. Model çalıştırılmadı, teste yeni tahmin üretilmedi. Karar (A — GEÇTİ) değişmez.

## A1 — Tohum-kümeli duyarlılık (review 9.3)

Bootstrap: set içinde 5 tohum yerine koyarak yeniden örneklenir, tohumun 5 k hücresi birlikte taşınır; üç sette set-tabakalı. B=10000, rng 20261004. Wilcoxon: (set,tohum) başına 5 k ortalaması üzerinde (set başına n=5, üç sette n=15); tam dağılım. Holm: aynı 8 testlik aile.

| karşılaştırma | kapsam | Δ (puan) | tohum-kümeli %95 GA | t-GA | +/− küme | p tek | p iki | p tek Holm8 | p iki Holm8 |
|---|---|---|---|---|---|---|---|---|---|
| H04 vs setfit_mmpnet | offe | +5.12 | [+0.82, +9.42] | [-1.74, +11.98] | 4/1 | 0.0938 | 0.188 | 0.188 | 0.375 |
| H04 vs setfit_mmpnet | tsat | +5.64 | [+2.63, +8.65] | [+0.90, +10.38] | 5/0 | 0.0312 | 0.0625 | 0.188 | 0.375 |
| H04 vs setfit_mmpnet | ttc | +2.14 | [+0.81, +4.05] | [-0.60, +4.88] | 5/0 | 0.0312 | 0.0625 | 0.188 | 0.375 |
| H04 vs setfit_mmpnet | uc_set | +4.30 | [+2.47, +6.16] | [+2.03, +6.57] | 14/1 | 0.000427 | 0.000854 | 0.00299 | 0.00598 |
| H04 vs ft_berturk | offe | +8.46 | [+2.45, +14.27] | [-0.87, +17.78] | 4/1 | 0.0625 | 0.125 | 0.188 | 0.375 |
| H04 vs ft_berturk | tsat | +8.90 | [+6.56, +11.06] | [+5.35, +12.45] | 5/0 | 0.0312 | 0.0625 | 0.188 | 0.375 |
| H04 vs ft_berturk | ttc | +11.15 | [+6.29, +17.00] | [+2.98, +19.33] | 5/0 | 0.0312 | 0.0625 | 0.188 | 0.375 |
| H04 vs ft_berturk | uc_set | +9.50 | [+6.86, +12.25] | [+6.35, +12.65] | 14/1 | 6.1e-05 | 0.000122 | 0.000488 | 0.000977 |

Not: n=5 ile tek yönlü Wilcoxon'un alabileceği en küçük p 1/32 = 0,03125, iki yönlü 0,0625'tir. 5 kümeli yüzdelik bootstrap GA'sı dar kalma eğilimindedir; t-GA birlikte verilir.

## A2 — İki yönlü p ve Holm (review 9.5)

| ölçü | karşılaştırma | kapsam | p tek | p tek Holm | p iki | p iki Holm |
|---|---|---|---|---|---|---|
| tam_test_f1 | H04 vs setfit_mmpnet | offe | 0.00678 | 0.00678 | 0.0136 | 0.0136 |
| tam_test_f1 | H04 vs setfit_mmpnet | tsat | 1.28e-06 | 6.41e-06 | 2.56e-06 | 1.28e-05 |
| tam_test_f1 | H04 vs setfit_mmpnet | ttc | 0.0023 | 0.0046 | 0.0046 | 0.00921 |
| tam_test_f1 | H04 vs setfit_mmpnet | uc_set | 2.42e-07 | 1.7e-06 | 4.84e-07 | 3.39e-06 |
| tam_test_f1 | H04 vs ft_berturk | offe | 0.00139 | 0.00418 | 0.00278 | 0.00835 |
| tam_test_f1 | H04 vs ft_berturk | tsat | 7.45e-07 | 4.47e-06 | 1.49e-06 | 8.94e-06 |
| tam_test_f1 | H04 vs ft_berturk | ttc | 1.64e-06 | 6.56e-06 | 3.28e-06 | 1.31e-05 |
| tam_test_f1 | H04 vs ft_berturk | uc_set | 1.06e-10 | 8.47e-10 | 2.12e-10 | 1.69e-09 |
| ykc_test_f1 | H04 vs setfit_mmpnet | offe | 0.00799 | 0.016 | 0.016 | 0.0319 |
| ykc_test_f1 | H04 vs setfit_mmpnet | tsat | 1.64e-06 | 8.67e-06 | 3.28e-06 | 1.73e-05 |
| ykc_test_f1 | H04 vs setfit_mmpnet | ttc | 0.0334 | 0.0334 | 0.0667 | 0.0667 |
| ykc_test_f1 | H04 vs setfit_mmpnet | uc_set | 1.44e-06 | 8.67e-06 | 2.89e-06 | 1.73e-05 |
| ykc_test_f1 | H04 vs ft_berturk | offe | 0.00139 | 0.00418 | 0.00278 | 0.00835 |
| ykc_test_f1 | H04 vs ft_berturk | tsat | 7.45e-07 | 5.22e-06 | 1.49e-06 | 1.04e-05 |
| ykc_test_f1 | H04 vs ft_berturk | ttc | 2.62e-06 | 1.05e-05 | 5.25e-06 | 2.1e-05 |
| ykc_test_f1 | H04 vs ft_berturk | uc_set | 1.06e-10 | 8.47e-10 | 2.12e-10 | 1.69e-09 |

Holm ailesi: 8 test: {H04 vs setfit_mmpnet, H04 vs ft_berturk} x {offe, tsat, ttc, uc_set}; ölçü başına ayrı aile (k5_test_tablo.py:575). Yakın kopyasız test (ykc) için aynı yapıda ayrı 8 testlik aile.

## A3 — MDE (review 4.1)

| fark | bölme | kapsam | birim | n | sd (hücre-içi) | MDE (puan) |
|---|---|---|---|---|---|---|
| H04 - H02 | valfs | OffE+TSAT | ana metrik (50 üçlü ortalaması) — KAYNAK, tahlil-tur2 §1c | 50 | 6.05 | 2.13 |
| H04 - H02 | valfs | OffE+TSAT | set düzeyi (25 çift) | 25 | 6.05 | 3.01 |
| H04 - H02 | valfs | OffE+TSAT | tek hücre (5 tohum) | 5 | 6.05 | 6.73 |
| H04 - setfit_mmpnet | test | offe | set düzeyi (25 çift) | 25 | 10.02 | 4.99 |
| H04 - setfit_mmpnet | test | offe | tek hücre (5 tohum) | 5 | 10.02 | 11.15 |
| H04 - setfit_mmpnet | test | tsat | set düzeyi (25 çift) | 25 | 5.69 | 2.83 |
| H04 - setfit_mmpnet | test | tsat | tek hücre (5 tohum) | 5 | 5.69 | 6.33 |
| H04 - setfit_mmpnet | test | ttc | set düzeyi (25 çift) | 25 | 4.96 | 2.47 |
| H04 - setfit_mmpnet | test | ttc | tek hücre (5 tohum) | 5 | 4.96 | 5.52 |
| H04 - setfit_mmpnet | test | uc_set | üç set (75 çift) | 75 | 7.24 | 2.08 |
| H04 - ft_berturk | test | offe | set düzeyi (25 çift) | 25 | 12.28 | 6.11 |
| H04 - ft_berturk | test | offe | tek hücre (5 tohum) | 5 | 12.28 | 13.66 |
| H04 - ft_berturk | test | tsat | set düzeyi (25 çift) | 25 | 5.17 | 2.57 |
| H04 - ft_berturk | test | tsat | tek hücre (5 tohum) | 5 | 5.17 | 5.75 |
| H04 - ft_berturk | test | ttc | set düzeyi (25 çift) | 25 | 10.69 | 5.32 |
| H04 - ft_berturk | test | ttc | tek hücre (5 tohum) | 5 | 10.69 | 11.89 |
| H04 - ft_berturk | test | uc_set | üç set (75 çift) | 75 | 9.86 | 2.83 |

Yöntem: MDE = (1.645 + 0.842) * sd_hucre_ici / sqrt(n) * 100 (tek yönlü alfa=0.05, güç 0.80; analiz_tur2.py:287-291)

## A4 — Kalibrasyon (review 9.1)

| bölme | kapsam | karşılaştırma | n | ECE H04 | ECE ref | Δ (puan) | +/− | p iki |
|---|---|---|---|---|---|---|---|---|
| test | offe | H04 vs setfit_mmpnet | 25 | 0.195 | 0.204 | -0.87 | 11/14 | 0.34 |
| test | offe | H04 vs ft_berturk | 25 | 0.195 | 0.415 | -22.01 | 2/23 | 4.2e-06 |
| test | tsat | H04 vs setfit_mmpnet | 25 | 0.262 | 0.215 | +4.74 | 20/5 | 0.0015 |
| test | tsat | H04 vs ft_berturk | 25 | 0.262 | 0.432 | -17.03 | 1/24 | 1.1e-06 |
| test | ttc | H04 vs setfit_mmpnet | 25 | 0.088 | 0.116 | -2.86 | 7/18 | 0.0046 |
| test | ttc | H04 vs ft_berturk | 25 | 0.088 | 0.076 | +1.15 | 9/16 | 0.92 |
| test | uc_set | H04 vs setfit_mmpnet | 75 | 0.182 | 0.178 | +0.34 | 38/37 | 0.99 |
| test | uc_set | H04 vs ft_berturk | 75 | 0.182 | 0.308 | -12.63 | 12/63 | 2.7e-08 |
| val | OffE+TSAT | H04 vs H02 | 50 | 0.209 | 0.136 | +7.32 | 38/12 | 2.8e-06 |
| val | offe_k2 | H04 vs H02 | 5 | 0.317 | 0.068 | +24.85 | / | — |
| valfs | OffE+TSAT | H04 vs H02 | 50 | 0.209 | 0.145 | +6.36 | 42/8 | 2.1e-09 |
| valfs | offe_k2 | H04 vs H02 | 5 | 0.188 | 0.057 | +13.08 | / | — |

## A5 — Eşit etiket bütçesi (review 5.1)

| set | H04 k (aday etiketi/sınıf) | rakip k | rakip | H04 | rakip | Δ (puan) | +/5 | H04 k-shot ⊂ rakip k-shot |
|---|---|---|---|---|---|---|---|---|
| offe | 2 (20) | 16 | setfit_mmpnet | 36.9 ± 14.0 | 56.6 ± 5.0 | -19.68 | 0/5 | 1/5 |
| offe | 2 (20) | 16 | ft_berturk | 36.9 ± 14.0 | 49.1 ± 6.0 | -12.21 | 1/5 | 1/5 |
| tsat | 2 (20) | 16 | setfit_mmpnet | 42.2 ± 4.3 | 47.3 ± 2.9 | -5.09 | 1/5 | 1/5 |
| tsat | 2 (20) | 16 | ft_berturk | 42.2 ± 4.3 | 46.0 ± 3.2 | -3.79 | 1/5 | 1/5 |
| ttc | 2 (20) | 16 | setfit_mmpnet | 79.4 ± 2.2 | 92.3 ± 1.6 | -12.93 | 0/5 | 0/5 |
| ttc | 2 (20) | 16 | ft_berturk | 79.4 ± 2.2 | 93.6 ± 0.9 | -14.15 | 0/5 | 0/5 |
| offe | 2 (20) | 32 | setfit_mmpnet | 36.9 ± 14.0 | 56.9 ± 3.0 | -20.00 | 0/5 | 5/5 |
| offe | 2 (20) | 32 | ft_berturk | 36.9 ± 14.0 | 58.4 ± 4.5 | -21.51 | 0/5 | 5/5 |
| tsat | 2 (20) | 32 | setfit_mmpnet | 42.2 ± 4.3 | 50.2 ± 2.6 | -7.96 | 0/5 | 5/5 |
| tsat | 2 (20) | 32 | ft_berturk | 42.2 ± 4.3 | 52.3 ± 2.3 | -10.13 | 0/5 | 5/5 |
| ttc | 2 (20) | 32 | setfit_mmpnet | 79.4 ± 2.2 | 94.0 ± 1.7 | -14.56 | 0/5 | 5/5 |
| ttc | 2 (20) | 32 | ft_berturk | 79.4 ± 2.2 | 94.9 ± 0.7 | -15.51 | 0/5 | 5/5 |
| offe | 4 (40) | 32 | setfit_mmpnet | 51.3 ± 6.8 | 56.9 ± 3.0 | -5.59 | 1/5 | 1/5 |
| offe | 4 (40) | 32 | ft_berturk | 51.3 ± 6.8 | 58.4 ± 4.5 | -7.10 | 1/5 | 1/5 |
| tsat | 4 (40) | 32 | setfit_mmpnet | 48.7 ± 4.3 | 50.2 ± 2.6 | -1.47 | 2/5 | 1/5 |
| tsat | 4 (40) | 32 | ft_berturk | 48.7 ± 4.3 | 52.3 ± 2.3 | -3.64 | 1/5 | 1/5 |
| ttc | 4 (40) | 32 | setfit_mmpnet | 88.1 ± 1.9 | 94.0 ± 1.7 | -5.92 | 0/5 | 0/5 |
| ttc | 4 (40) | 32 | ft_berturk | 88.1 ± 1.9 | 94.9 ± 0.7 | -6.87 | 0/5 | 0/5 |
| offe | 8 (80) | 32 | setfit_mmpnet | 63.8 ± 5.7 | 56.9 ± 3.0 | +6.83 | 4/5 | 0/5 |
| offe | 8 (80) | 32 | ft_berturk | 63.8 ± 5.7 | 58.4 ± 4.5 | +5.32 | 4/5 | 0/5 |
| tsat | 8 (80) | 32 | setfit_mmpnet | 51.9 ± 1.2 | 50.2 ± 2.6 | +1.74 | 4/5 | 0/5 |
| tsat | 8 (80) | 32 | ft_berturk | 51.9 ± 1.2 | 52.3 ± 2.3 | -0.43 | 2/5 | 0/5 |
| ttc | 8 (80) | 32 | setfit_mmpnet | 93.5 ± 0.9 | 94.0 ± 1.7 | -0.48 | 1/5 | 0/5 |
| ttc | 8 (80) | 32 | ft_berturk | 93.5 ± 0.9 | 94.9 ± 0.7 | -1.44 | 0/5 | 0/5 |

H04 k=8 ↔ k=32: ızgara 32'de biter; 80 aday etiketine eşit bütçeli rakip koşumu yok (sınırda).

## A6 — Yeniden üretilebilirlik (review 9.8)

```json
{
 "kutuphaneler": {
  "setfit": {
   "surum": "1.2.0",
   "kaynak": "env/requirements.lock satır 46"
  },
  "torch": {
   "surum": "2.5.1+cu121",
   "kaynak": "env/requirements.lock satır 51"
  },
  "transformers": {
   "surum": "4.57.6",
   "kaynak": "env/requirements.lock satır 53"
  },
  "sentence-transformers": {
   "surum": "5.7.0",
   "kaynak": "env/requirements.lock satır 45"
  },
  "scikit-learn": {
   "surum": "1.9.1",
   "kaynak": "env/requirements.lock satır 43"
  },
  "scipy": {
   "surum": "1.17.1",
   "kaynak": "env/requirements.lock satır 44"
  },
  "numpy": {
   "surum": "2.4.6",
   "kaynak": "env/requirements.lock satır 32"
  },
  "datasets": {
   "surum": "4.8.5",
   "kaynak": "env/requirements.lock satır 12"
  }
 },
 "rakip_setfit": {
  "tag": "v1.2.0",
  "commit": "6cb5556359ca558c6321e34986cf0b37320042af",
  "kaynak": "rakip/KURULUM.md satır 9"
 },
 "modeller": {
  "dbmdz/bert-base-turkish-cased": {
   "sha": "b6e1de16c983e0f2c70664591ea3f22810072608",
   "kosum_sayisi": 160,
   "kaynak": "runs/*/metrics.json model_sha; rakip/KURULUM.md satır 17"
  },
  "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr": {
   "sha": "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe",
   "kosum_sayisi": 258,
   "kaynak": "runs/*/metrics.json model_sha"
  },
  "intfloat/multilingual-e5-base": {
   "sha": "d128750597153bb5987e10b1c3493a34e5a4502a",
   "kosum_sayisi": 51,
   "kaynak": "runs/*/metrics.json model_sha"
  },
  "sentence-transformers/paraphrase-mpnet-base-v2": {
   "sha": "6cc9279c672dc57f94445ef259b28a1b736fec8f",
   "kosum_sayisi": 22,
   "kaynak": "runs/*/metrics.json model_sha; rakip/KURULUM.md satır 15"
  },
  "sentence-transformers/paraphrase-multilingual-mpnet-base-v2": {
   "sha": "4328cf26390c98c5e3c738b4460a05b95f4911f5",
   "kosum_sayisi": 257,
   "kaynak": "runs/*/metrics.json model_sha; rakip/KURULUM.md satır 16"
  }
 },
 "bolmeler": {
  "offenseval_tr_seed42.json": {
   "sha256": "1dfd94c760f31697f28056ef67662bb02ff4e54e5bd81d824f2f92da3bb3ab3f",
   "kaynak": "data/data_manifest.md (Split dosyaları satırı) ile birebir"
  },
  "tsatweets_seed42.json": {
   "sha256": "8d4fb9c1e20923f6bc70d8f8ac853c9e6f0bb8fb91f74500d5c274c949a86f1e",
   "kaynak": "data/data_manifest.md (Split dosyaları satırı) ile birebir"
  },
  "ttc3600_seed42.json": {
   "sha256": "cb6c65a270fe67ee9c4aa5d4667f3ecd8a85afbb350f694ec1fece164d581c08",
   "kaynak": "data/data_manifest.md (Split dosyaları satırı) ile birebir"
  }
 },
 "kshot_dondurulmus": {
  "varyantlar/H02_kmeans/kshot": {
   "dosya_sayisi": 50,
   "dizin_ozeti_sha256": "d428dbcbe5ef80e329e4052607182399276e3817cf192bbf06818c0011a4aa94",
   "ozet_tanimi": "sha256( sıralı '<dosya> <sha256>' satırları, '\\n' ile birleştirilmiş, UTF-8 )",
   "tek_tek": "her dosyanın sha256'sı _ozet.json'daki kayıtla birebir"
  },
  "varyantlar/K5_H04_ttc/kshot": {
   "dosya_sayisi": 25,
   "dizin_ozeti_sha256": "825107fe5809a4b484c951924dcd4f40bbcf44929094084429bbe467ea835fe5",
   "ozet_tanimi": "sha256( sıralı '<dosya> <sha256>' satırları, '\\n' ile birleştirilmiş, UTF-8 )",
   "tek_tek": "her dosyanın sha256'sı _ozet.json'daki kayıtla birebir"
  }
 },
 "kshot_test_kosumlari": {
  "setfit_mmpnet": {
   "kosum": 75,
   "ozet_sha256": "d4e76ab2f3577664062d1be17b99ec14652ac84963a17bacca8d1f44c17b8202",
   "ozet_tanimi": "sha256( '<set> <k> <tohum> <id1,id2,...>' satırları (set offe,tsat,ttc; k artan; tohum artan), '\\n', UTF-8 ) — runs/<kosum_id>/kshot_ids.json"
  },
  "ft_berturk": {
   "kosum": 75,
   "ozet_sha256": "d4e76ab2f3577664062d1be17b99ec14652ac84963a17bacca8d1f44c17b8202",
   "ozet_tanimi": "sha256( '<set> <k> <tohum> <id1,id2,...>' satırları (set offe,tsat,ttc; k artan; tohum artan), '\\n', UTF-8 ) — runs/<kosum_id>/kshot_ids.json"
  },
  "H04": {
   "kosum": 75,
   "ozet_sha256": "90d0e7b7531dfab6f988be80b237ff9d7b30c3b3c54df74310d4fd9dba48afd2",
   "ozet_tanimi": "sha256( '<set> <k> <tohum> <id1,id2,...>' satırları (set offe,tsat,ttc; k artan; tohum artan), '\\n', UTF-8 ) — runs/<kosum_id>/kshot_ids.json"
  }
 },
 "ic_ice_kshot_denetimi": {
  "setfit_mmpnet": {
   "ic_ice": 60,
   "toplam": 60,
   "tanim": "aynı (set,tohum) için S(k) ⊂ S(2k), k ∈ {2,4,8,16}"
  },
  "ft_berturk": {
   "ic_ice": 60,
   "toplam": 60,
   "tanim": "aynı (set,tohum) için S(k) ⊂ S(2k), k ∈ {2,4,8,16}"
  },
  "H04": {
   "ic_ice": 0,
   "toplam": 60,
   "tanim": "aynı (set,tohum) için S(k) ⊂ S(2k), k ∈ {2,4,8,16}"
  }
 }
}
```
