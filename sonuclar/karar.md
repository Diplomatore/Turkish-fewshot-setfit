# K5 karar taslağı: Türkçe az-örnekli SetFit (1.8)

*2026-10-03, deney-tahlilci (mod 3). Bu bir **TASLAKTIR**. Hangi çıkışın seçileceğine kullanıcı karar verir (dongu-pipeline K5 adım 4). Test skorları bu analizde ilk kez ve bir kez okundu. Test sonucuna bakılarak hiçbir seçim, ayar ya da kapsam değişikliği önerilmiyor (ÖN-KAYIT madde 4).*

**Sayıların kaynağı:** `scripts/k5_test_tablo.py` (sha256 `874b4b5a…`) → `sonuclar/k5_test_ozet.json`, `k5_test_ana_tablo.csv/.tex`, `k5_test_karsilastirma.csv`, `k5_test_duyarlilik.csv`, `k5_val_test_tutarlilik.csv`. Ek teşhis: `scripts/k5_test_yk_kshot.py` → `k5_test_yk_kshot.json`. Analiz CPU'da yapıldı, yeniden koşum yapılmadı ve `runs/` altına hiçbir şey yazılmadı.

**Hatırlatma:** Karar val üzerinde verilmişti. K4'te kazanan OffE+TSAT `val_fewshot` üzerinde seçildi. K5'te TTC val doğrulaması ön-kayıtlı kurala göre GENELLEŞTİ çıktı (Δ_5k +2.82, p=7.3e-4; `karar-K5-ttc.md` sha `1df39c6f…`). Aşağıdaki test istatistikleri **tanımlayıcı ve onaylayıcıdır**, yeni bir karar kuralı değildir.

---

## 0. Ön denetimler (hepsi GEÇTİ; biri bile başarısız olsaydı betik DUR rc=2 verirdi)

| # | denetim | sonuç |
|---|---|---|
| D1 | 225 = 3 yöntem × 3 set × 5 k × 5 seed. (yöntem, set, k, seed) dörtlüleri tekil ve eksiksiz | 225/225 |
| D2 | `metrics_test.json` `val_bitbit == 1` | 225/225 |
| D3–D4 | val/valfs makro-F1 ve doğruluk değerleri: test koşumu = referans val koşumu = koşumun kendi `metrics.json`'ı (Python `==`). Referanslar tekil ve (yöntem, set, k, seed) eşleşiyor | 225/225 |
| D5 | H04 OffE/TSAT referansları `karar-H04.md`'deki 50 koşum. H04-TTC ve SetFit-TTC referansları `karar-K5-ttc.md`'deki 50 koşum | uyumlu |
| D6 | `preds_test.jsonl`'den yeniden hesaplanan tam-test makro-F1 ve doğruluk `metrics_test` ile birebir (==). Test id/y kümesi her sette 75 koşumda aynı (OffE 3.528, TSAT 593, TTC 340) | 225/225 |
| D7 | Yakın kopya id'leri test kümesinin alt kümesi. Kalan belge sayıları ön-kayıtlı değerlerle aynı: TTC 302, OffE 3.504, TSAT 577 | GEÇTİ |
| bilgi | `preds_val` "val" tahminleri referans koşumla aynı | 225/225 |

---

## 1. Ana tablo: test makro-F1 (×100), ort ± std, n = 5 seed

| Set | Yöntem | k=2 | k=4 | k=8 | k=16 | k=32 | **5k ort.** |
|---|---|---|---|---|---|---|---|
| OffensEval-TR | SetFit-mmpnet | 42.4 ± 16.1 | 51.4 ± 5.3 | 53.0 ± 6.3 | 56.6 ± 5.0 | 56.9 ± 3.0 | 52.1 ± 5.9 |
| | FT-BERTurk | 42.9 ± 7.6 | 42.9 ± 10.1 | 50.3 ± 7.3 | 49.1 ± 6.0 | 58.4 ± 4.5 | 48.7 ± 4.9 |
| | **H04** | 36.9 ± 14.0 | 51.3 ± 6.8 | **63.8 ± 5.7** | **64.9 ± 6.6** | **69.0 ± 3.2** | **57.2 ± 3.4** |
| TSATweets | SetFit-mmpnet | 37.3 ± 7.8 | 38.8 ± 6.1 | 46.9 ± 3.4 | 47.3 ± 2.9 | 50.2 ± 2.6 | 44.1 ± 3.4 |
| | FT-BERTurk | 31.6 ± 4.0 | 33.4 ± 4.3 | 40.8 ± 2.9 | 46.0 ± 3.2 | 52.3 ± 2.3 | 40.8 ± 2.2 |
| | **H04** | **42.2 ± 4.3** | **48.7 ± 4.3** | **51.9 ± 1.2** | **52.7 ± 1.1** | **53.1 ± 1.7** | **49.7 ± 1.1** |
| TTC-3600 | SetFit-mmpnet | 75.5 ± 9.9 | 87.9 ± 2.2 | 91.3 ± 0.6 | 92.3 ± 1.6 | 94.0 ± 1.7 | 88.2 ± 2.4 |
| | FT-BERTurk | 46.4 ± 15.2 | 72.4 ± 17.4 | 88.7 ± 3.7 | 93.6 ± 0.9 | 94.9 ± 0.7 | 79.2 ± 6.3 |
| | **H04** | **79.4 ± 2.2** | **88.1 ± 1.9** | **93.5 ± 0.9** | **95.5 ± 0.5** | **95.4 ± 0.6** | **90.4 ± 0.3** |
| **3 set** | SetFit-mmpnet | | | | | | 61.5 ± 1.6 |
| | FT-BERTurk | | | | | | 56.3 ± 1.9 |
| | **H04** | | | | | | **65.8 ± 1.3** |

"5k ort." std'si, seed başına alınan beş k ortalamasının seed'ler arası std'sidir. "3 set" satırı için aynı hesap 15 hücre üzerinden yapılır. H04 15 hücrenin 13'ünde en yüksek ortalamaya sahip. İstisnalar OffE k=2 (H04 en düşük) ve OffE k=4 (SetFit 51.4 ile H04 51.3 fiilen eşit). LaTeX: `sonuclar/k5_test_ana_tablo.tex`.

**İkincil metrikler (5k ort.):**

| | Doğruluk: SetFit / FT / H04 | ECE (15 kutu): SetFit / FT / H04 | çöküş (tahminlerin >%90'ı tek sınıf), 25 koşumda |
|---|---|---|---|
| OffE | 57.5 / 52.9 / 62.9 | 0.204 / 0.415 / 0.195 | 1 / 0 / **2** (H04'ün ikisi de k=2'de) |
| TSAT | 46.4 / 43.5 / 51.5 | 0.215 / 0.432 / **0.262** | 0 / 0 / 0 |
| TTC | 88.4 / 80.1 / 90.5 | 0.116 / 0.076 / 0.088 | 0 / 0 / 0 |

---

## 2. Eşleştirilmiş karşılaştırmalar (tanımlayıcı): test makro-F1

d_i = H04 − rakip, (k, seed) çiftleri üzerinden. Set başına n=25, üç set birlikte n=75. Test: tek yönlü Wilcoxon (`greater`, `zero_method="wilcox"`). GA: eşleştirilmiş bootstrap %95 (B=10.000; üç sette set içinde tabakalı). Holm düzeltmesi 8 testlik aile üzerinde yapıldı: 2 karşılaştırma × {OffE, TSAT, TTC, 3 set}.

| karşılaştırma | kapsam | Δ (puan) | %95 GA | d>0 / d<0 | W | p (tek y.) | **p Holm** |
|---|---|---|---|---|---|---|---|
| H04 vs SetFit-mmpnet (ön-kayıtlı kök ebeveyn) | OffE | +5.12 | [+0.48, +9.32] | 17 / 8 | 253 | 6.8e-3 | **6.8e-3** |
| | TSAT | +5.64 | [+3.61, +8.01] | 22 / 3 | 315 | 1.3e-6 | **6.4e-6** |
| | TTC | +2.14 | [+0.58, +4.17] | 19 / 6 | 265 | 2.3e-3 | **4.6e-3** |
| | **3 set** | **+4.30** | **[+2.48, +6.00]** | **58 / 17** | 2378 | 2.4e-7 | **1.7e-6** |
| H04 vs FT-BERTurk | OffE | +8.46 | [+3.05, +13.58] | 21 / 4 | 270 | 1.4e-3 | 4.2e-3 |
| | TSAT | +8.90 | [+6.25, +11.56] | 24 / 1 | 317 | 7.5e-7 | 4.5e-6 |
| | TTC | +11.15 | [+5.62, +17.65] | 23 / 2 | 314 | 1.6e-6 | 6.6e-6 |
| | **3 set** | **+9.50** | **[+6.71, +12.47]** | **68 / 7** | 2628 | 1.1e-10 | **8.5e-10** |

- Holm düzeltmesinden sonra 8 testin hepsinde p < 0.01. İki yönlü p değerleri de 0.014'ün altında (`k5_test_karsilastirma.csv`).
- **İkincil ölçü, doğruluk:** H04 vs SetFit 3 sette +4.19 puan, p_Holm 1.7e-4. Tek zayıf hücre OffE: +5.40, p=0.031 (Holm 0.031), ancak GA [−0.30, +10.86] sıfırı içeriyor ve iki yönlü p=0.063.
- **Hücre düzeyi (tanımlayıcı), H04 − SetFit:** OffE k=2 **−5.5** (2/5), k=4 −0.1 (2/5), k=8 +10.8, k=16 +8.3, k=32 +12.1 · TSAT +5.0 / +9.9 / +5.0 / +5.4 / +3.0 · TTC +3.9 (3/5) / +0.1 (3/5) / +2.2 / +3.1 / +1.4.
- **Val ile kıyas (ön-kayıtlı ana metrik ölçeği):** OffE+TSAT valfs Δ_ana (H04 − kök baseline) +5.97 puan. Aynı iki setin test ortalaması +5.38 puan.

---

## 3. Duyarlılık (ii) (ön-kayıtlı, ikincil): yakın kopyaları çıkarılmış test alt kümeleri

Kaynak: konu.md 21:06 eki. Tanım YK0.8, `yakin_kopya_idleri.json` (sha `7e97b82e…`). Alt kümelerin skorları preds'ten hesaplandı. Hesaptan önce tam kümede 225/225 birebir doğrulandı.

| Set (kalan n) | Yöntem | tam test 5k | **YK çıkarılmış 5k** | fark |
|---|---|---|---|---|
| OffE (3.504 / 3.528) | SetFit / FT / H04 | 52.07 / 48.74 / 57.19 | 52.09 / 48.79 / 57.19 | ≤ +0.06 |
| TSAT (577 / 593) | SetFit / FT / H04 | 44.09 / 40.83 / 49.73 | 44.02 / 40.70 / 49.65 | ≤ −0.12 |
| TTC (302 / 340) | SetFit / FT / H04 | 88.22 / 79.21 / 90.36 | 87.68 / 78.62 / **89.32** | −0.53 / −0.58 / **−1.04** |
| 3 set | SetFit / FT / H04 | 61.46 / 56.26 / 65.76 | 61.27 / 56.04 / 65.39 | −0.19 / −0.22 / −0.37 |

| karşılaştırma (YK çıkarılmış) | OffE | TSAT | TTC | 3 set |
|---|---|---|---|---|
| H04 vs SetFit: Δ, p_Holm | +5.09, 0.016 | +5.63, 8.7e-6 | **+1.63, 0.033** (GA [+0.02, +3.58]; iki yönlü p 0.067) | +4.12, 8.7e-6 |
| H04 vs FT: Δ, p_Holm | +8.39, 4.2e-3 | +8.95, 5.2e-6 | +10.70, 1.1e-5 | +9.35, 8.5e-10 |

**Okuma:**
- OffE ve TSAT'ta yakın kopyaların etkisi yok. Bu iki sette yakın kopya oranı %0.7 ve %2.7.
- TTC'de yakın kopyalar çıkarılınca **tüm yöntemler düşüyor**, çünkü yakın kopyalar daha kolay belgeler. H04 iki kat fazla düşüyor. Sonuçta H04'ün SetFit'e farkı +2.14'ten +1.63'e iniyor. Tek yönlü test p < 0.05'te kalıyor, ama GA'nın alt ucu sıfıra çok yakın.
- Bu durum val duyarlılığı (i) ile **aynı yönde değil**: orada fark +2.82'den +2.82'ye, yani hiç değişmemişti.
- Çıkarılan 38 TTC test belgesinde ortalama doğruluk SetFit 92.1, FT 82.7, H04 97.3. Kalan 302 belgede 87.9, 79.8, 89.6.
- Ek teşhis (`k5_test_yk_kshot.json`): k-means seçimi, bir test yakın kopyasının train ikizini k-shot kümesine biraz daha sık sokuyor. Koşum başına H04'te 1.44, rastgele seçimde 0.84 (k=32'de 4.2'ye 2.0). İkizi k-shot'ta olan belgeler her yöntemde %100 doğru. Ancak bu yalnız ≈0.6 belge/koşum ediyor. H04'ün yakın kopyalardaki üstünlüğü (≈2 belge/koşum) büyük ölçüde ikizi k-shot'ta **olmayan** yakın kopyalardan geliyor: doğruluk 97.2'ye 91.9. Yani "ikiz k-shot'ta" hipotezi farkın küçük bir kısmını açıklıyor. Geri kalanı, H04'ün bu kolay ve tipik ajans haberi alt grubunda daha iyi olmasından geliyor. 38 belge küçük bir örneklem, bu nedenle bir mekanizma iddiası önerilmiyor.
- Ön-kayıt gereği iki sonuç birlikte raporlanır. Kazanan ve kararlar değişmez.

---

## 4. Val → test tutarlılığı

Karşılaştırma tam val makro-F1 ile yapıldı, çünkü test ile aynı dağılımdan gelen kümedir. OffE ve TSAT'ta `val_fewshot` dengeli olduğu için ayrıca verildi. Hücre gürültüsü belge düzeyinde bootstrap ile tahmin edildi (B=1000). Burada val ve test bağımsız örneklemlerdir. Seed'ler aynı belgeleri paylaştığı için seed düzeyindeki Wilcoxon anti-konservatif olur, bu yüzden z değerleri esas alınır.

| Set | 5k ort. sıralaması: valfs / val / test | Δ(H04 − SetFit): valfs → val → **test** | Δ(H04 − FT): val → **test** | Açık (test − val), 5k: SetFit / FT / H04 (z) |
|---|---|---|---|---|
| OffE | H04 > SetFit > FT (üçünde de) | +3.50 → +4.42 → **+5.12** | +7.32 → **+8.46** | −0.17 (−0.2) / −0.60 (−0.8) / +0.54 (+0.7) |
| TSAT | H04 > SetFit > FT (üçünde de) | +8.45 → +8.14 → **+5.64** | +11.56 → **+8.90** | −1.36 (−1.0) / −1.20 (−1.3) / **−3.86 (−2.46)** |
| TTC | H04 > SetFit > FT (üçünde de) | +2.82 → +2.82 → **+2.14** | +9.08 → **+11.15** | +1.04 (+0.7) / −1.70 (−1.3) / +0.37 (+0.3) |

- **Sıralama 3 sette de korunuyor.** Seed-eşleşik Δ'ların val ile test arasındaki Spearman korelasyonu H04 vs SetFit için OffE 0.98, TSAT 0.86, TTC 0.53. Aynı işaret oranı sırasıyla 24/25, 22/25, 20/25.
- **"Test > val" yönünde sistematik bir eğilim yok.** 45 hücreden 18'inde açık pozitif (işaret testi p=0.93). Bunun tersi olsaydı, yani test sistematik olarak val'den yüksek çıksaydı, bu bir sızıntı işareti olurdu.
- **Genelleme açığı 45 hücrenin 41'inde |z| ≤ 2.** Dört istisnanın üçü TSAT-H04'te: k=2 z=−2.39, k=16 z=−3.20, k=32 z=−2.23. Dördüncüsü TTC-FT k=4 (z=−2.42). Şans eseri yaklaşık 2/45 beklenir. TSAT-H04'te yoğunlaşma rastlantı değil.
- **TSAT'ta seçim iyimserliği (aşırı-ayar işareti; D2 gereği raporlanır).** H04, TSAT'ta val'e göre 3.9 puan düşüyor. Rakipler de 1.2–1.4 puan düşüyor, yani TSAT testi bu split'te biraz daha zor. H04'ün **fazladan** düşüşü −2.5 puan (z=−1.70, SetFit'e göre) ve −2.7 puan (z=−2.00, FT'ye göre). Beklenen bir mekanizma: TSAT bir seçim setiydi ve val'i küçük (593; valfs 300). Altı varyant arasından seçim yapıldı. H04'ün H02 üzerindeki kazancının çoğu TSAT'tan geliyordu (+3.99; tahlil-tur2). TSAT k=16'da H04'ün val değeri tavandaydı (H06a tahlilinde k=16 5/5 negatifti). Buna karşılık seçimden bağımsız TTC'de (+0.4) ve büyük val'li OffE'de (+0.5) böyle bir düşüş yok. H04 TSAT'ta düşüşten sonra da rakiplerin belirgin üstünde: +5.6 puan, 22/25, p_Holm 6e-6.
- **TTC'de FT'ye karşı farkın büyümesi** (+9.1'den +11.2'ye, z=+2.47), FT'nin küçük k'daki dengesizliğinden geliyor: k=2 açığı −3.5, k=4 açığı −4.5, FT k=4 std'si 17.4. H04 bu farkın kaynağı değil (açığı +0.4).

---

## 5. Kırmızı bayrak taraması

| kural | sonuç |
|---|---|
| OffE hücre ortalaması ≥ 0.80 (tam-veri SOTA 0.8258, Zampieri ve ark. 2020 Tab.11; BERTurk 0.823, Safaya ve ark. 2022 Tab.8) | **0**. En yüksek değer H04 k=32: 0.690. Tek koşum düzeyinde de 0 |
| TSAT hücre ortalaması ≥ 0.70 (BERTurk-LoRA 0.706 wF1, Najafi ve Varol 2023 Tab.6) | **0**. En yüksek değer H04 k=32: 0.531 |
| TTC hücre ortalaması ≥ 0.98 (K5 beklenti eki; teshis-k3-ttc-tavan: aynı-protokol TF-IDF+SVM 0.962 [0.940, 0.980]) | **0** |
| TTC hücre ortalaması ≥ 0.96 (dikkat düzeyi; aynı-protokol tam-veri doğrusal model referansı) | **0**. En yüksek hücre H04 k=16: 0.9547. Tek bir koşum 0.962'ye ulaşıyor (H04 TTC, bilgi) |
| Test > val sistematik | **Yok** (18/45, p=0.93) |
| Bit-bit dışında herhangi bir şey (val eşitliği, yeniden hesap, id/y kümesi, referans eşlemesi, çift/eksik) | **0** (D1–D7) |
| K3 ön-kayıtlı şans kuralı (k≥4 hücresi < şans − 0.057 marj) | **0** |
| Literatür yön kuralı (k≤8'de FT − SetFit > +10, ya da \|SetFit − FT\| > 30) | **0**. En yakın durum: TTC k=2'de SetFit − FT = +29.1 (val'de +25.9) |
| Çoğunluk/şans tabanının altındaki hücreler | 5 hücre, **bilgi**: OffE k=2 (SetFit 42.4, FT 42.9, H04 36.9), OffE FT k=4 (42.9), TSAT FT k=2 (31.6). Hepsi val'de de aynı düzeydeydi (\|açık\| ≤ 1.2) ve K3.5'te teşhis edildi (hata-analizi §142, Z3). K3 ön-kayıtlı beklentisine göre k=2'de meşru. **Testte yeni bir şey değil** |

**Kırmızı bayrak: 0.**

**Sarı (ödünleşim / sınırlılık; makalede gizlenmez, M7):**

| | sarı bulgu | ayrıntı |
|---|---|---|
| S1 | TSAT seçim iyimserliği | Fazladan −2.5 puanlık val → test düşüşü (§4) |
| S2 | TTC duyarlılığında farkın zayıflaması | H04 vs SetFit +2.14'ten +1.63'e iniyor; p_Holm 0.033, GA alt ucu +0.02 (§3) |
| S3 | OffE k ≤ 4'te kazanç yok | k=2'de H04 −5.5 puan ve 2 OFF çöküşü. Val'deki ödünleşim (tahlil-tur2 §3–4) testte tekrarlandı |
| S4 | TSAT'ta kalibrasyon bedeli | ECE SetFit 0.215 → H04 0.262. Val'de ECE +7.3 puan öngörülmüş ve ölçülmüştü |

---

## 6. Üç çıkış: kanıt tablosu (karar kullanıcıda)

### A. GEÇTİ → iyileştirme makalesi

| lehte | aleyhte |
|---|---|
| Ön-kayıtlı kök ebeveyn SetFit-mmpnet'e karşı testte 3 sette **+4.30 puan** [+2.48, +6.00], 58/75, p_Holm 1.7e-6. Her sette ayrı ayrı p_Holm < 0.01 | TTC farkı (+2.14) ölçülen MDE düzeyinde (≈2.1; tahlil-tur2 §1c). YK duyarlılığında +1.63'e, p_Holm 0.033'e iniyor (S2) |
| Pratik marj: 3 set farkı MDE'nin ≈2 katı. FT-BERTurk'e karşı +9.50 [+6.71, +12.47] | OffE k ≤ 4'te kazanç yok; k=2'de kayıp ve çöküş var (S3). "Her k'da iyileştirir" yazılamaz |
| Seçimden bağımsız 3. sette (TTC) iki aşamalı onay var: ön-kayıtlı val kuralı GENELLEŞTİ (p=7.3e-4), testte de +2.14 (p=2.3e-3) | TSAT'ta seçim iyimserliği (S1). Seçim setlerindeki val etkisi kısmen şişkin |
| Kırmızı bayrak 0. Sıralama val'den teste 3/3 sette korunuyor. Test > val sistematiği yok. 225/225 bit-bit | Ablasyon yalnız val'de (2×2 faktöriyel, `tur2_faktoriyel.csv`): gövde +2.85, seçim +3.12, etkileşim −1.91 (p=0.91, alt-toplamsal). Bileşenler testte koşulmadı. `ablasyon.csv` henüz yok |
| Replikasyon kapıları A, A2 ve B YEŞİL. Rakipler "çürük baseline" değil | Yöntemsel yenilik sınırlı: iki bilinen bileşenin birleşimi (Türkçe NLI-STS gövdesi + k-means k-shot seçimi). H06a (aynı uzayda seçim, +1.74) İNCELE durumunda kaldı |
| Konu kartındaki hedefle uyumlu: "2/4/8/16/32 eğrisinde net sıralama". 15 hücrenin 13'ünde H04 birinci | TSAT'ta kalibrasyon bedeli (S4) |

**Tez cümlesi taslağı (A):**
> "Türkçe az-örnekli metin sınıflandırmada, SetFit'in çok dilli parafraz gövdesini Türkçe NLI-STS ile eğitilmiş bir BERTurk gövdesiyle değiştirmek ve k-shot örneklerini rastgele değil k-means ile seçmek, üç Türkçe görevde (haber, duygu, saldırgan dil) sınıf başına 2–32 örnek aralığında çok dilli SetFit baseline'ını test makro-F1'de ortalama 4,3 puan (%95 GA 2,5–6,0), standart BERTurk ince ayarını 9,5 puan geçer. Kazanç seçime katılmayan üçüncü sette de korunur, ancak çok düşük örnek sayısında (k ≤ 4) dengesiz saldırgan-dil görevinde kaybolur."

**Katkı listesi (A):**
1. Türkçe için ilk sistematik az-örnekli referans tablo: 3 set × 5 k × 5 seed. Çok dilli SetFit, BERTurk FT ve önerilen varyant ön-kayıtlı protokolle karşılaştırıldı ve test bir kez açıldı.
2. Gövde değişikliği ve k-means seçimi bileşeninin val'de ayrıştırılmış katkısı. Alt-toplamsallık ve mekanizması (k=2'de uzaylar arası tipiklik uyuşmazlığı) gösterildi.
3. Seçimden bağımsız üçüncü sette ön-kayıtlı genelleme sınaması ve yakın kopya duyarlılık analizi.
4. Başarısız denemelerin mekanizma düzeyinde analizi: H03 kısayol silme, H05a e5 anizotropisi, H06a.

### B. GEÇEMEDİ ama NEDEN anlaşıldı → analiz makalesi

| lehte | aleyhte |
|---|---|
| Etki k'ya ve sete göre heterojen: OffE k ≤ 4'te sıfır veya negatif, TTC k=4'te ≈0, TTC k ≥ 16'da tavana yakın | **Ana karşılaştırmalarda "geçemedi" yok.** 8/8 test p_Holm < 0.01, pratik marj MDE'nin üstünde. Çıkış B'nin tanımı ("kazanç yok/anlamsız") testle uyuşmuyor |
| Mekanizma bulguları zengin: alt-toplamsallık, k=2'de OFF çöküşü (vekil ρ=0.82–0.85), e5 anizotropisi, kısayol önseli (H03), TSAT seçim iyimserliği | B'yi seçmek olumlu ve ön-kayıtlı bir sonucu küçümsemek olur. D3 "skor makyajı yok" ilkesi iki yönlüdür |
| Analiz içeriği A makalesinin Tartışma ve Başarısız denemeler bölümlerine zaten giriyor | — |

**Tez cümlesi taslağı (B, ancak A'nın alt anlatısı olarak kullanılmalı):**
> "Türkçe az-örnekli sınıflandırmada gövde ve örnek seçimi iyileştirmeleri alt-toplamsaldır. Kazanç, sınıf başına çok az örnekte (k ≤ 4) ve dengesiz görevlerde gövde uzayları arasındaki tipiklik uyuşmazlığı nedeniyle kaybolur. Ortalama üstünlük ise örnekleme varyansının azalmasından gelir."

**Katkı listesi (B):** 1) heterojen etki haritası (set × k); 2) alt-toplamsallık ve çöküş mekanizması (geometri vekili ön-kaydı); 3) seçim setinde val → test iyimserliğinin ölçümü; 4) başarısız denemeler tablosu.

### C. TEKRARLANAMADI → tekrarlanabilirlik raporu

| lehte | aleyhte |
|---|---|
| Türkçe veride doğrudan az-örnekli SetFit replikasyon çıpası yok (literatur-cipa §2.3) | **Replikasyon kapıları üçü de YEŞİL:** A (SST-5 k=8) 0.4289 ± 0.0194, lit. [0.436, 0.444] ± 0.03; A2 (CR) 0.8943, lit. 0.885 ± 0.02; B (BERTurk OffE tam veri) 0.8084 ± 0.0046, lit. [0.814, 0.823] ± 0.01 |
| TTC'deki 0.92 çıpası uygunsuz bulundu (teshis-k3-ttc-tavan). Ancak bu bir tavan kuralıydı, replikasyon kapısı değildi | 225/225 test koşumu val'i bit-bit yeniden üretti (FT dahil). Determinizm testi GEÇTİ |
| — | **C'nin tanımı karşılanmıyor.** Bu çıkış önerilmiyor |

**Tez cümlesi taslağı (C, yalnız eksiksizlik için):** "Türkçe az-örnekli SetFit için yayımlanmış bir çıpa bulunmadığından, İngilizce protokol replikasyonu ve tam-veri BERTurk replikasyonu üzerinden kurulan bir referans protokol sunulmaktadır." Bu, A makalesinin Deneysel Kurulum bölümüne girer. Tek başına bir çıkış değildir.

### Tahlilcinin önerisi (KARAR DEĞİL)

**Önerilen: A (GEÇTİ), kapsamı sınırlanmış bir tez cümlesiyle.** Ön-kayıtlı kriterlerin tamamı sağlanıyor: anlamlı, pratik marj var, bayraksız, ablasyon val'de tutarlı. B'nin mekanizma bulguları Tartışma'ya ve Başarısız denemeler bölümüne girer. Makalede şu dört cümle **zorunlu**: (i) OffE k ≤ 4 ödünleşimi; (ii) TSAT seçim iyimserliği; (iii) TTC yakın kopya duyarlılığı; (iv) ablasyonun yalnız val'de yapılmış olması. Sınırlanmış kapsam cümlesi için öneri:

> "Önerilen yapılandırma, üç Türkçe görevde ortalama ve 15 (set, k) hücresinin 13'ünde rakiplerini geçer. Dengesiz saldırgan-dil görevinde sınıf başına 2–4 örnekte üstünlük yoktur."

---

## 7. D5 deney kanıt paketi kontrolü

| kalem | durum | eksik / K6 öncesi kim tamamlar |
|---|---|---|
| (1) deney günlüğü | VAR (`gunluk/deney-gunlugu.md`) | **"Bütçe sayacı" bölümü boş** (satır 40–43). Tur tablosunda K5 satırı (TTC val + test) yok. **Şef** doldurur |
| (2) replikasyon tablosu | VAR (`replikasyon-kapiA.md`, `replikasyon.md` (A2), `replikasyon-kapiB.md`, `replikasyon-kapiA-trcfg.md`) | Protokol farkları tek bir tabloda birleştirilmeli: kapı B'de mikro-batch 8×4, OffE train'den 14 satır çıkarılması, %10 val; gömme dondurma eşdeğerliği. **Tahlilci veya yazar**, CPU |
| (3) ablasyon tablosu | **EKSİK: `sonuclar/ablasyon.csv` yok.** İçerik val'de mevcut: `tur2_faktoriyel.csv` (EB / H01 / H02 / H04) ve H06a (seçim uzayı) | `ablasyon.csv` mevcut val koşumlarından derlenmeli. Yeniden koşum gerekmez. Makalede "ablasyon val'de; testte yalnız kazanan ve rakipler" diye beyan edilir. **Deney-tahlilci**, CPU |
| (4) ≥3 seed istatistik | VAR: 5 seed, eşleştirilmiş Wilcoxon, bootstrap GA, Holm (`k5_test_karsilastirma.csv`) | — |
| (5) başarısız denemeler | VAR (günlük tablosu: H03, H05a, H06a, H04 alt bulgusu, H02-p01 operasyon hatası) | H05b ve H06b "KAPANDI — dal seçilmedi" satırları tabloya eklenmeli (koşulmadı). **Şef** |

---

## 8. Sınırlılıklar taslağı

1. **Test bir kez açıldı.** Kilit 2026-10-03 03:06'da açıldı (`test-kilidi.json` sha `73ee2fd6…`). 225 koşum vardı, test sonrası arama yapılmadı. Test kipi model kaydetmediği için yeniden eğitim gerektirdi. Her koşum val'i bit-bit yeniden üretti.
2. **Seed sayısı 5.** Küçük k'da varyans yüksek. OffE k=2 std'si 14–16 puan, ve ölçülen MDE ≈2.1 puan ana metrik ölçeğinde. TTC farkı bu düzeyde.
3. **Durma kuralı ve MDE.** K4 durma kuralıyla değil bütçe kuralıyla kapandı: 8 tur sınırının 3'ü kullanıldı, durma sayacı 1. Kuralın 1.0 puanlık eşiği MDE'nin (≈2.0–2.4) altında (konu.md ek 3a). Seçim arama uzayı 6 kart ile sınırlı (H01–H04, H05a, H06a).
4. **H06a İNCELE** (kullanıcı kararı, 2026-10-02 07:40). Δ +1.74, p=0.039. OffE k=2 hücre tavanı +0.114 > +0.10. Teşhiste hata bulunmadı. Kazancın çoğu H04 çöküşlerinin onarımı. Kötü-5 hariç Δ +0.76 (p=0.154). TUT-eşdeğeri sayılmadı, testte koşulmadı.
5. **TTC çıpası.** 0.92 tavanı uygunsuz bulundu (protokolü belirsiz; Doğru ve ark. 2021: 94.17 acc; aynı-protokol TF-IDF+SVM 0.962). K5 beklentisi koşumdan önce 0.98'e güncellendi (kullanıcı kararı, 2026-10-02 21:05). Testte en yüksek hücre 0.955. TTC'deki hücreler aynı-protokol tam-veri doğrusal referansının ≈1 puan altında.
6. **Yakın kopyalar** korpusun özelliği. Train'deki yakın kopya oranı TTC'de val %10.9 / test %11.2, TSAT'ta %4.4 / %2.7, OffE'de %0.8 / %0.7. Kaynak bilgisi olmadığı için grup temelli bölme yapılamadı. TTC test duyarlılığında H04'ün SetFit üstünlüğü zayıflıyor (§3).
7. **FT bit-bit üretimi.** FT-BERTurk koşumları testte ilk kez yeniden üretildi ve 75/75 bit-bit tuttu. GTX 1650'de AMP kapalı; görev notundaki fp16 talimatından ölçümle gerekçelendirilmiş bir sapma.
8. **"True few-shot" değildir** (Perez ve ark. 2021). Val kümesi k-shot eğitim kümesinden büyük. Seçim OffE+TSAT val'inde yapıldı ve TSAT'ta seçim iyimserliği ölçüldü (§4).
9. **Donanım ve protokol.** Tek GTX 1650 4 GB kullanıldı. SetFit gövdelerinde sözcük gömme matrisi donduruldu ve gradient checkpointing açıldı (VRAM nedeniyle). Kapı A'nın `_trcfg` kolu ile eşdeğerlik gösterildi. max_seq_length tüm gövdelerde eşit (TTC 256). setfit 1.2.0'da `use_amp` etkisiz.
10. **Bütçe.** 20 → 32 → 51 saat (iki kullanıcı kararı). Günlük kalemlerinden türetilen harcama ≈17.0 + TTC baseline 9.2 + K5 TTC val 6.0 + test 19.7 ≈ **51.9 saat**. Bu, 51 saatlik bütçenin ≈0.9 saat (%2) üstünde. Günlükteki bütçe sayacı boş olduğu için **şef doğrulamalı**.
11. **Veri sürümü ve lisans.** TSATweets'in lisansı belirtilmemiş (araştırma amaçlı kullanım beyanı). Emojiler ham veride "?" olarak kaybolmuş. TTC'de sınıf içi 193 tekrar düşüldü. OffE train'den 14 satır çıkarıldı. Tam-veri literatür değerleriyle doğrudan kıyas yapılmaz.
12. **Kapsam dışı:** tam-veri SOTA iddiası, LLM sıfır-atış karşılaştırması (konu 1.9), ürün yorumu seti. Kapanan kartlar (H05b, H06b) ve K4'te kapalı tutulan önsel/eşik kart sınıfı (ek 3b) da kapsam dışında.
13. **Süre metrikleri.** Bazı aralıklarda CPU'da paralel iş vardı: H04 00:00–00:35, H05a 00:55–01:10, TTC baseline 03:59–04:45. Bu aralıklarda `egitim_sure_sn` şişmiş olabilir. Doğruluk metrikleri etkilenmez.

---

## 9. Ön-kayıt sapmaları ve tarihli ekler (makalede listelenecek)

| tarih | tür | içerik | sonuca etkisi |
|---|---|---|---|
| 2026-10-01 | bütçe (kullanıcı) | 20 → 32 saat; eleme protokolü (seçim OffE+TSAT, TTC yalnız K5) | Ön-kayıtla aynı anda yazıldı |
| 2026-10-01 | tarihli ek 3a/3b (kullanıcı; K4 öncesi) | Durma kuralı yalnız TUT almış varyantın Δ'sıyla işler. Tam val yalnız ikincil. Önsel/eşik kartları K4'te kapalı | Hiçbir koşum yokken yazıldı |
| 2026-10-01 | protokol (ölçümle) | SetFit gövdelerinde gömme dondurma + grad ckpt. AMP kapalı. Kapı B'de mikro-batch 8×4 (kullanıcı kararı) | Kapı A'nın `_trcfg` kolu eşdeğer. Kapı B YEŞİL |
| 2026-10-01 | karar betiği | `k4_karar.py` sürüm geçmişi. Önceki sha'lar **kaydedilmedi**. Eşikler karta özgü yapıldı | Kararlar yeniden üretildi, değişmedi |
| 2026-10-01/02 | operasyon | H02-p01 kapı okunmadan başlatıldı (rc=96, geçersiz). TSAT k16 s3 yetim koşum yeniden koşuldu. Parça kapılarında kısmi seed artefaktı oluştu | Geçersiz koşumlar dışlandı |
| 2026-10-02 07:40 | kullanıcı kararı 1 | Nihai aday H04. H06a İNCELE notuyla Sınırlılıklar'a | TTC sonuçları görülmeden alındı |
| 2026-10-02 ~07:45 | tarihli ek "Karar 2: A" | Bütçe 32 → 51 saat. Test ızgarası daraltılmadı. Bit-bit şartı konuldu. Test kipi (`rakip_kos.py` e0cd0a69 → 0f7b5bee, kuru deneme 8/8) | Test yolu eğitimi değiştirmedi. 225/225 bit-bit |
| 2026-10-02 21:05 | kullanıcı kararı (beklenti) | K5 TTC beklentisinde mutlak üst sınır 0.92 → 0.98, baseline-göreli T=+0.10 (koşumdan önce) | Karar kuralı (madde 3) değişmedi |
| 2026-10-02 21:06 | tarihli ek (ikincil ön-kayıt) | Yakın kopya tanımı ve duyarlılık analizleri (i) ve (ii) | H04-TTC ve test sonuçları görülmeden yazıldı |
| 2026-10-02 22:40 | kullanıcı kararı | İnce sarmalayıcı (`K5_H04_ttc_test`, sha f09d8f29…). TTC SetFit test kuyruğu ikiye bölündü | Dondurulmuş dosya değişmedi |
| K2/QC | görülme beyanı | QC'de TTC testinden 2 kısa belge okundu. OffE testinin ilk satırının yalnız alan adları yazdırıldı | Seçime etkisi yok |
| K5 hazırlığı | tekrarlanabilirlik notu | k-means'te eşit uzaklık durumunda belgelenen "eşitlikte ilk" kuralı uygulanmıyor, seçim kayan nokta yuvarlamasıyla belirleniyor (deterministik) | Sonuçlar etkilenmez |
| K5 test | bütçe | ≈51.9 saat, 51 saatlik bütçenin ≈0.9 saat üstünde (§8.10) | Beyan edilir; şef doğrular |

---

## 10. Veri bölümü paragrafının son cümlesi için taslak (yakin_kopya_oranlari.md; o dosyaya ekleme yapılmadı)

> "Bu nedenle ana sonuçların yanında, yakın kopyaları çıkarılmış değerlendirme alt kümelerindeki sonuçları da duyarlılık analizi olarak raporluyoruz. TTC-3600 val doğrulamasında (303 belge) önerilen varyantın baseline'a üstünlüğü değişmemiştir (+2,8 puan; p = 0,00058). Test kümelerinde ise OffensEval-TR (3.504) ve TSATweets (577) sonuçları pratikte aynı kalırken (fark ≤ 0,1 puan), TTC-3600 testinde (302 belge) yakın kopyalar çıkarıldığında tüm yöntemlerin skoru düşmekte ve önerilen varyantın çok dilli SetFit'e üstünlüğü +2,1'den +1,6 puana gerilemektedir (tek yönlü Wilcoxon p = 0,033, Holm düzeltmeli)."

---

## Künye

- Betikler: `scripts/k5_test_tablo.py` sha256 `874b4b5a1a9324616b8dea45fe3e82811ddf749bd859580b8f2d66506a2e1ad9`; `scripts/k5_test_yk_kshot.py` `c173a052fb40297b26a6b39837b4691b2c5d2658b4c12a77b693d4ac5560d168`.
- Girdiler: `konu.md` `48dc36a6…` (değişmedi), `karar-K5-ttc.md` `1df39c6f…`, `test-kilidi.json` `73ee2fd6…`, `yakin_kopya_idleri.json` `7e97b82e…`.
- python 3.11 (env/.venv), scikit-learn ve scipy sürümleri `k5-ttc-duyarlilik.md` ile aynı ortamdan.
