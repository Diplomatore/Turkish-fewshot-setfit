# K5 TTC val doğrulaması — ön-kayıtlı duyarlılık analizi (yakın kopyalar çıkarılmış val alt kümesi)

*2026-10-03 · tahlilci (ikincil analiz) · betik `scripts/k5_ttc_duyarlilik.py` (sha256 `0bde581e588a90ee6001cfdf940e079b2b48ac9d10b80552d532fef7c5d1e585`) · CPU, ≤2 thread, GPU yok, yeniden koşum yok.*

**Ön-kayıt:** konu.md "TARİHLİ EK — 2026-10-02 21:06", duyarlılık (i). Madde 3'teki karar kuralı (beş k ortalaması farkı > 0 **ve** 25 (k, seed) çifti üzerinden tek yönlü Wilcoxon, `alternative="greater"`, `zero_method="wilcox"`, p < 0.05) yakın kopyaları çıkarılmış val alt kümesinde **ayrıca** uygulanır. Bu analiz **ikincildir**: birincil karar (`sonuclar/karar-K5-ttc.md`, GENELLEŞTİ) ve kazanan (H04) değişmez. Sonuçlar çelişseydi ikisi birlikte raporlanacaktı.

**Girdiler:** karar dosyasındaki 50 koşum (25 H04 + 25 baseline_setfit_mmpnet_ttc). Her koşum için yalnız `metrics.json` ile `preds_val.jsonl` dosyasının `bolme == "val"` satırları okundu. Test dosyaları açılmadı. Yakın kopya id'leri `sonuclar/yakin_kopya_idleri.json` → `ttc3600.val.yk0.8` (37 id) dosyasından alındı; yk0.9 (31 id) yalnız bilgi amaçlı kullanıldı. Metrik: `f1_score(labels=0..5, average="macro", zero_division=0)`; `rakip_kos.py` `metrikler()` ile aynı çağrı.

## 1. Doğrulama (alt küme hesabından önce)

- 50 koşumun hepsinde val 340 belge, id kümesi ve y etiketleri aynı. yk0.8 ⊂ val (37), yk0.9 ⊂ val (31).
- Tam 340 belgede yeniden hesaplanan makro-F1 ile `metrics.json` `val_macro_f1` (ve `valfs_macro_f1`) arasındaki **maksimum |fark| = 0.0**. 50/50 koşum birebir eşleşiyor, yani **GEÇTİ**.
- metrics.json'dan birincil kural yeniden üretildi: Δ_5k = +0.0282, W = 276.0, p = 0.00072637, d>0/<0 = 20/5. 25 d_i'nin hepsi karar dosyasıyla 4 ondalıkta aynı.

## 2. Sonuç — ön-kayıtlı alt küme (yk0.8 çıkarıldı, 303 belge) ve birincil ile karşılaştırma

| ölçü | birincil (tam val, 340) | **duyarlılık (yk0.8 çıkarıldı, 303)** | bilgi: yk0.9 çıkarıldı (309) |
|---|---|---|---|
| baseline — makro-F1, beş k ort. | 0.8717 | 0.8645 | 0.8671 |
| aday H04 — makro-F1, beş k ort. | 0.8999 | 0.8927 | 0.8956 |
| **Δ_5k** | +0.02817 (+2.82 puan) | **+0.02820 (+2.82 puan)** | +0.02850 (+2.85 puan) |
| d_i > 0 / < 0 / = 0 | 20 / 5 / 0 | 19 / 6 / 0 | 19 / 6 / 0 |
| Wilcoxon W (n=25) | 276.0 | 278.0 | 280.0 |
| p (tek yönlü) | 0.00072637 | **0.00057742** | 0.00045595 |
| Δ_5k > 0 ve p < 0.05 | EVET | **EVET** | EVET |

Alt küme sınıf dağılımı (303; etiket 0..5): {'0': 51, '1': 47, '2': 48, '3': 54, '4': 49, '5': 54}.

## 3. Hücre tablosu (tanımlayıcı; hücre kararı YOK) — makro-F1, n=5 ort.

| k | baseline 340 | aday 340 | Δ 340 | d>0 | baseline 303 | aday 303 | **Δ 303** | d>0 | Δ 309 (bilgi) |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.758 | 0.782 | +0.024 | 2/5 | 0.750 | 0.772 | **+0.022** | 2/5 | +0.026 |
| 4 | 0.869 | 0.874 | +0.005 | 3/5 | 0.860 | 0.862 | **+0.002** | 2/5 | +0.003 |
| 8 | 0.900 | 0.932 | +0.032 | 5/5 | 0.893 | 0.926 | **+0.034** | 5/5 | +0.033 |
| 16 | 0.905 | 0.954 | +0.049 | 5/5 | 0.898 | 0.949 | **+0.051** | 5/5 | +0.049 |
| 32 | 0.927 | 0.957 | +0.031 | 5/5 | 0.922 | 0.954 | **+0.032** | 5/5 | +0.031 |

## 4. (k, seed) çiftleri — d_i, tam val ve alt küme

| k | seed | d (340) | d (303) | d (309) |
|---|---|---|---|---|
| 2 | 0 | +0.1996 | +0.1781 | +0.1938 |
| 2 | 1 | -0.0731 | -0.0651 | -0.0674 |
| 2 | 2 | -0.0096 | -0.0121 | -0.0111 |
| 2 | 3 | +0.0373 | +0.0356 | +0.0363 |
| 2 | 4 | -0.0331 | -0.0248 | -0.0240 |
| 4 | 0 | +0.0064 | -0.0040 | -0.0006 |
| 4 | 1 | +0.0216 | +0.0237 | +0.0246 |
| 4 | 2 | -0.0108 | -0.0124 | -0.0122 |
| 4 | 3 | -0.0082 | -0.0064 | -0.0065 |
| 4 | 4 | +0.0165 | +0.0097 | +0.0112 |
| 8 | 0 | +0.0315 | +0.0352 | +0.0344 |
| 8 | 1 | +0.0211 | +0.0199 | +0.0198 |
| 8 | 2 | +0.0244 | +0.0297 | +0.0291 |
| 8 | 3 | +0.0131 | +0.0086 | +0.0078 |
| 8 | 4 | +0.0703 | +0.0746 | +0.0738 |
| 16 | 0 | +0.0535 | +0.0590 | +0.0574 |
| 16 | 1 | +0.0237 | +0.0262 | +0.0256 |
| 16 | 2 | +0.0265 | +0.0261 | +0.0254 |
| 16 | 3 | +0.0609 | +0.0615 | +0.0592 |
| 16 | 4 | +0.0797 | +0.0817 | +0.0798 |
| 32 | 0 | +0.0301 | +0.0335 | +0.0323 |
| 32 | 1 | +0.0264 | +0.0260 | +0.0251 |
| 32 | 2 | +0.0211 | +0.0235 | +0.0229 |
| 32 | 3 | +0.0231 | +0.0229 | +0.0224 |
| 32 | 4 | +0.0521 | +0.0544 | +0.0534 |

## 5. Tanımlayıcı: çıkarılan 37 yakın kopya belgede doğruluk (karara girmez)

Doğruluk beş k ortalamasıdır (her k'de 5 seed ortalaması). 37 belge 6 sınıfa dağıldığı için makro-F1 kararsız olurdu; bu yüzden doğruluk verildi.

| alt küme | baseline | aday H04 | fark |
|---|---|---|---|
| 37 yakın kopya | 0.9427 | 0.9654 | +0.0227 |
| 303 kalan | 0.8653 | 0.8929 | +0.0276 |

## 6. Tek cümlelik sonuç

Yakın kopyaları çıkarılmış TTC val alt kümesinde (303 belge), H04'ün baseline'a üstünlüğü aynı ön-kayıtlı kuralla Δ_5k = +2.82 puan, 19/25 pozitif çift, tek yönlü Wilcoxon p = 0.00058 çıktı. Bu sonuç GENELLEŞTİ ölçütünü karşılar; dolayısıyla birincil sonuçla (Δ_5k = +2.82 puan, p = 0.00073) **aynı yöndedir**. Birincil GENELLEŞTİ kararı yakın kopyalara dayanmıyor.

## 7. Makale veri bölümü paragrafının son cümlesi için taslak

*(`sonuclar/yakin_kopya_oranlari.md` paragrafının son cümlesinin yerine geçecek taslaktır. O dosyaya ekleme yapılmadı. Test duyarlılığı (ii) test kuyrukları bittikten sonra hesaplanacak; aşağıdaki köşeli parantezli kısım o zaman doldurulmalı.)*

> Bu nedenle ana sonuçların yanında, yakın kopyaları çıkarılmış değerlendirme alt kümelerindeki sonuçları da duyarlılık analizi olarak raporluyoruz (Bölüm X). TTC-3600 val doğrulamasında yakın kopyalar çıkarıldığında (303 belge) önerilen varyantın baseline'a üstünlüğü korunmaktadır: beş k ortalamasında +2.8 puan (tam val'de +2.8), 25 (k, seed) çiftinden 19 tanesinde fark pozitif, tek yönlü Wilcoxon p = 0.00058. [Test alt kümeleri (TTC 302, OffensEval-TR 3.504, TSATweets 577 belge) için sonuçlar Tablo Y'dedir.]

## Sürüm ve girdi künyesi

- `sonuclar/karar-K5-ttc.md` sha256 `1df39c6f2839d4ad98feee7b493caf6f19edcb8bc669ba7d937e363f6cd19b85`
- `sonuclar/yakin_kopya_idleri.json` sha256 `7e97b82eb22ae1873aa2c29a8914550e0851db965ce1095f88b01150c3405708`
- `scripts/k5_ttc_duyarlilik.py` sha256 `0bde581e588a90ee6001cfdf940e079b2b48ac9d10b80552d532fef7c5d1e585`
- python 3.11.16, sklearn 1.9.1, scipy 1.17.1
