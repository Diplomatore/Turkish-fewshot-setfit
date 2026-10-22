# Ablasyon: kazanan zinciri (H04), yalnız VALIDATION

*deney-tahlilci, 2026-10-03 (K6 devri öncesi kanıt paketi, teslim-kontrol-listesi A). Yeniden koşum yapılmadı, GPU kullanılmadı.
Üretici: `scripts/k5_ablasyon_leaderboard.py` → `sonuclar/ablasyon.csv` (102 satır: 6 sistem × 17 kapsam) + `ablasyon_kontrol.json`.
Bu dosya tabloları yorumlar, karar vermez. K5 çıkışı kullanıcı kararıyla **A (GEÇTİ)** (günlük 2026-10-03 23:13).*

**Önemli beyan.** Ablasyon **yalnız validation'da** yapıldı: OffE + TSAT `val_fewshot`, ön-kayıtlı ana metrik, 10 hücre × 5 seed = 50 eşleştirilmiş üçlü.
Bütün koşumlar K4'te zaten mevcuttu (EB K3, H01/H02 tur-1, H04 tur-2, H05a/H06a tur-3). **Testte ablasyon yok.** Testte yalnız kök baseline (SetFit-mmpnet),
rakip FT-BERTurk ve H04 koşuldu (`leaderboard_test.md`). H01/H02 bileşenleri ile H05a/H06a testte koşulmadı. Makalede şöyle yazılır:
"bileşen katkıları doğrulama kümesinde ölçülmüştür; test kümesi yalnız nihai sistem ve rakipler için bir kez açılmıştır".

## 1. Zincir

Nihai sistem H04 = gövde `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr@7e10e2fb` + k-shot seçimi k-means (mmpnet ön-eğitimli uzayında, merkeze en yakın; H02'nin dondurulmuş dosyaları).
Değişiklikler birer birer geri alınır. Ablasyon kolları K4'te koşulmuş varyantlardır ve tek değişken farkları dosya düzeyinde doğrulandı:

| satır | sistem | gövde | k-shot seçimi | H04'ten farkı | k-shot id'leri |
|---|---|---|---|---|---|
| tam | **H04** `H04_setfit_emrecan_h02sec` | emrecan | k-means / mmpnet | — | = H02 (50/50, sıra dahil) |
| − seçim | H01 `H01_setfit_emrecan` | emrecan | rastgele (`create_samples`) | seçim geri | = EB (50/50) |
| − gövde | H02 `H02_setfit_mmpnet_kmeans` | mmpnet | k-means / mmpnet | gövde geri | = H04 (50/50) |
| − ikisi | EB `baseline_setfit_mmpnet` (kök) | mmpnet | rastgele | ikisi de geri | = H01 |
| bilgi | H06a `H06a_setfit_emrecan_emsec` (İNCELE) | emrecan | k-means / **emrecan** | seçim uzayı | ≠ H04 (0/50; farklı uzay) |
| bilgi | H05a `H05a_setfit_e5_h02sec` (ÖLDÜR) | **e5** | k-means / mmpnet | gövde e5 | = H04 (50/50) |

Diğer hiperparametreler bütün kollarda aynı: `num_iterations=20`, 1 epoch, batch 16, lr 2e-5, CosineSimilarityLoss, LR başlığı, max_len 256, fp32, gömme donuk + grad ckpt.

## 2. Ana tablo: valfs makro-F1 (OffE + TSAT, 2 set × 5 k eşit ağırlık; n = 50 üçlü, 5 seed)

Δ = sistem − H04, aynı (set, k, seed). p iki yönlü Wilcoxon (`zero_method="wilcox"`). "p (H04 üstün)" tek yönlüdür.
%95 GA hücre-tabakalı eşleştirilmiş bootstrap (B = 10.000). std = seed-düzeyi ana metriğin std'si (n = 5).

| satır | sistem | ana metrik ± std | Δ vs H04 (puan) | %95 GA | d>0 / d<0 | p iki y. | p (H04 üstün) | tam-val (ikincil) Δ | valfs çöküş /50 |
|---|---|---|---|---|---|---|---|---|---|
| tam | **H04** | **0.5887 ± 0.0099** | — | — | — | — | — | 0.5512 | 2 |
| − seçim | H01 | 0.5670 ± 0.0216 | **−2.17** | [−3.76, −0.55] | 14 / 36 | 0.0076 | 0.0038 | −3.48 | 0 |
| − gövde | H02 | 0.5697 ± 0.0208 | **−1.89** | [−3.40, −0.39] | 13 / 37 | 0.0034 | 0.0017 | −1.84 | 0 |
| − ikisi | EB | 0.5290 ± 0.0205 | **−5.97** | [−7.88, −3.99] | 10 / 40 | 4.3e-6 | 2.1e-6 | −6.28 | 2 |
| bilgi | H06a | 0.6061 ± 0.0103 | +1.74 | [+0.34, +3.10] | 31 / 19 | 0.079 | — (tek yönlü "H06a > H04" p = 0.039; `karar-H06a.md`) | +0.84 | 0 |
| bilgi | H05a | 0.5282 ± 0.0184 | −6.05 | [−7.30, −4.80] | 4 / 46 | 1.1e-8 | 5.3e-9 | −6.27 | 0 |

**Okuma.**
- **İki değişiklik de tek tek gerekli.** H04'ten seçimi geri almak −2.17, gövdeyi geri almak −1.89, ikisini birden geri almak −5.97 puan. Üçünde de GA sıfırı dışlıyor.
- **Alt-toplamsallık.** Tek tek geri almanın toplamı (−4.06) ikisini birden geri almanın (−5.97) altında. Fark −1.91 puan, `tur2_faktoriyel.csv`'deki etkileşim terimiyle aynı (I = (H04 − H02) − (H01 − EB) = −1.91; üçlü düzeyinde p = 0.91).
  Bileşenlerin kök baseline üzerindeki tek başına kazancı (H01 +3.80, H02 +4.08) H04 bağlamındaki marjinal katkılarından büyük (+2.17, +1.89). Ortak kısım kök baseline'ın kötü seed'lerinin onarımı (tahlil-tur2 §3).
- **Seçim gövdeye göre ayarlanmadı.** H04'ün seçimi mmpnet uzayında yapılıyor. Seçimi emrecan uzayına taşımak (H06a) +1.74 veriyor (İNCELE, testte koşulmadı). Kazancın çoğu H04'ün OffE k=2 çöküşlerinin onarımı: kötü-5 hariç +0.76, p = 0.154 (`tahlil-tur3-H06a.md`). Bu satır zincirin parçası değil, bilgi satırıdır (Sınırlılıklar madde 4).
- **Gövde seçimi belirleyici, yönü benchmark'tan okunamıyor.** emrecan yerine e5 −6.05 (H05a ÖLDÜR; e5 ≈ kök baseline, −0.08). Teşhiste kurulum hatası bulunmadı (`tahlil-tur3-H05a.md`).

## 3. Set ve k bantları (Δ = sistem − H04, puan; 25 / 10 / 15 üçlü)

| kapsam | H04 | − seçim (H01) | − gövde (H02) | − ikisi (EB) | H06a (bilgi) | H05a (bilgi) |
|---|---|---|---|---|---|---|
| OffE (25) | 0.6230 | +0.14 (10/15, p = 0.73) | +0.20 (9/16, p = 0.62) | −3.50 (8/17, p = 0.052) | +3.66 (p = 0.015) | −5.99 (p = 9e-4) |
| OffE k ≤ 4 (10) | 0.5159 | **+5.08** (6/4, p = 0.19) | **+7.70** (7/3, p = 0.084) | +0.34 (p = 0.92) | +6.21 | −1.23 |
| OffE k ≥ 8 (15) | 0.6944 | −3.16 (4/11, p = 0.041) | −4.80 (2/13, p = 0.0043) | −6.06 (p = 0.0067) | +1.97 | −9.17 |
| TSAT (25) | 0.5544 | **−4.47** (4/21, p = 1.2e-4) | **−3.99** (4/21, p = 1.2e-5) | −8.45 (2/23, p = 4.2e-7) | −0.19 (p = 0.96) | −6.11 |
| TSAT k ≤ 4 (10) | 0.4884 | −4.89 (p = 0.11) | −3.69 (p = 0.0098) | −9.54 (p = 0.0098) | +2.62 | −6.02 |
| TSAT k ≥ 8 (15) | 0.5984 | −4.19 (1/14, p = 1.2e-4) | −4.19 (2/13, p = 6.1e-4) | −7.71 (0/15, p = 6.1e-5) | −2.06 | −6.17 |

Hücre bazında (5 seed; p ≥ 0.0625 olduğundan hücre kararı yok; `ablasyon.csv` `kapsam = <set>_k<k>`):

| hücre | H04 | − seçim | − gövde | − ikisi | H06a | H05a |
|---|---|---|---|---|---|---|
| OffE k=2 | 0.476 | +8.1 | +11.1 | −0.7 | +11.4 | +3.8 |
| OffE k=4 | 0.555 | +2.0 | +4.3 | +1.4 | +1.0 | −6.3 |
| OffE k=8 | 0.660 | −2.0 | −5.1 | −3.3 | +1.9 | −9.6 |
| OffE k=16 | 0.680 | −3.9 | −1.4 | −5.5 | +2.6 | −7.7 |
| OffE k=32 | 0.744 | −3.5 | −7.9 | −9.4 | +1.4 | −10.2 |
| TSAT k=2 | 0.467 | −6.1 | −4.2 | −8.9 | +2.9 | −7.6 |
| TSAT k=4 | 0.510 | −3.7 | −3.2 | −10.2 | +2.4 | −4.4 |
| TSAT k=8 | 0.560 | −3.0 | −4.2 | −6.5 | −3.0 | −5.5 |
| TSAT k=16 | 0.626 | −7.0 | −6.1 | −10.2 | −4.6 | −8.1 |
| TSAT k=32 | 0.609 | −2.6 | −2.3 | −6.4 | +1.5 | −4.9 |

**Okuma.**
- TSAT'ta zincir tam tutarlı: 5 hücrenin hepsinde iki geri almanın her biri skoru düşürüyor (−2.3 ile −7.0 arası). Etki yaklaşık toplamsal (−4.5 / −4.0 → ikisi birden −8.5).
- OffE'de zincir yalnız k ≥ 8'de tutarlı (her iki geri alma da düşürüyor, p < 0.05). **OffE k ≤ 4'te bileşenlerden birini geri almak H04'ten daha iyi** (+5.1 / +7.7). Bu, H04'ün bilinen ödünleşimi: k=2'de iki OFF çöküşü, mmpnet uzayında seçilen örnekler emrecan uzayında tipik değil (tahlil-tur2 §4, vekil ρ = 0.82). Testte de aynı yerde görüldü: OffE k=2 H04 − SetFit −5.5 (karar.md S3).
- Makale cümlesi önerisi: "Her iki bileşen de ortalamada gereklidir. Ancak dengesiz saldırgan-dil görevinde sınıf başına 2–4 örnekte birleşim tek bileşenlerin gerisinde kalır."

## 4. Tutarlılık denetimi (`ablasyon_kontrol.json`, hata = 0)

| denetim | sonuç |
|---|---|
| EB/H01/H02/H04 kapsam ortalamaları ↔ `tur2_faktoriyel.csv` (ortak 15 kapsam × 4 kol) | 60/60 eşleşti (fark < 6e-6; iki dosyanın yuvarlama payı) |
| türetilmiş `govde_kmeans` (H04 − H02) ve `secim_emrecan` (H04 − H01) ↔ faktöriyel | 30/30 eşleşti (tumu: +1.895 / +2.167) |
| ana metrikler ↔ karar dosyaları (H01 0.5670, H02 0.5697, H04 0.5887, EB 0.5290, H05a 0.5282, H06a 0.6061) | 6/6 |
| H02 satırı tek yönlü p ↔ `karar-H04.md` p = 0.001714 · H06a Δ +0.0174 · H05a Δ −0.0605 | 3/3 |
| tek-değişken: k-shot id'leri EB = H01, H02 = H04, H05a = H04 | 50/50, 50/50, 50/50 (H06a ≠ H04: 0/50, beklenen) |
| koşum seçimi | `analiz_tur1.topla` kuralı, her kol 50/50, çift yok; `test_` önekli koşum kullanılmadı (0) |

## 5. Test tarafı (ablasyon değil; bağlam)

Testte yalnız uçlar var: kök baseline vs H04 OffE + TSAT test ortalaması +5.38 puan (val'de +5.97); üç set +4.30 (p_Holm 1.7e-6).
Ara kolların (H01, H02) test değeri yok. Bu nedenle "bileşen katkısının testte de tuttuğu" yazılamaz. Testte ancak iki değişikliğin birlikte etkisi gösterildi.
