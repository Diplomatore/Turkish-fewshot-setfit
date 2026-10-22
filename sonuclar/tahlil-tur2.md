# K4 Tur-2 Tahlili — H04 (birleşim A: H02'nin dondurulmuş k-means seçimi + emrecan gövdesi)

*deney-tahlilci (mod 2: tur tahlili) · 2026-10-02 · yalnız CPU (torch import edilmedi, GPU'ya dokunulmadı), mevcut `runs/` çıktıları.
Karar şefindir ve burada yeniden verilmez: `scripts/k4_karar.py` (sha c9088d96…) → **H04 TUT** (`sonuclar/karar-H04.md`: Δ_ana +1.89 puan
vs H02, p = 0.0017, 37/50). Bu belge kararın denetimi (S/D/I), kartın ön-kayıtlı öngörüleri, 2×2 faktöriyel okuma, OffE k≤4 teşhisi
ve tur-3 bağlantısıdır.*

**Kapsam kilitleri.** Setler OffE + TSAT, bölmeler `val` / `val_fewshot` (`preds_val.jsonl`, `metrics.json`). **TTC ve test okunmadı.**
H05a koşumlarının sonuçlarına bakılmadı (yalnız dizin adları görüldü). Koşum seçimi `analiz_tur1.topla` ile aynı kural: `config.varyant`
tam eşleşme, `.done rc=0` + `metrics_var`, aşama 2–3. Dört kolun her biri 50/50 üçlü, çift koşum yok: EB `baseline_setfit_mmpnet`,
H01 `H01_setfit_emrecan`, H02 `H02_setfit_mmpnet_kmeans`, H04 `H04_setfit_emrecan_h02sec`. Dışarıda kalanlar: `duman_H04_…_tsat_k2_s0`,
`kontrol_H04_ilkk_offe_k8_s0` (bu ikincisi §1a'da ayrıca denetlendi).

**Tekrar üretim:** `OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/analiz_tur2.py` (≈17 sn, CPU). Betik
`analiz_tur1.py`'nin yardımcılarını içe aktarır ve koşum başına ölçüleri aynı tanımlarla hesaplar. `analiz_tur1*.py` dosyalarına ve `tur1_*`
çıktılarına dokunulmadı. Çıktılar: `sonuclar/tur2_kosum.csv` (200 koşum × tüm ölçüler), `tur2_eslesik.csv` (H04−H02, H04−H01, H04−EB, H01−EB,
H02−EB; her ikincil metrik için Δ, +/− ve iki yönlü Wilcoxon), `tur2_hucre.csv`, `tur2_faktoriyel.csv`, `tur2_offe_kucukk.csv` (koşum başına
k-shot geometrisi), `tur2_ozet.json`. İkincil p değerleri **iki yönlü, düzeltmesiz ve yalnız tanımlayıcıdır** (≈45 metrik × 5 karşılaştırma).
"Anlamlı" sözcüğü yalnız kartın ana metrik kuralı için kullanılır.

---

## 0. Leaderboard (valfs makro-F1, 2 set × 5 k eşit ağırlık; n = 50 üçlü)

| Varyant | Ana metrik | Δ vs kendi ebeveyni (puan) | d>0 | p (tek yönlü, kart) | tam-val (ikincil) | Karar (şef) |
|---|---|---|---|---|---|---|
| `baseline_setfit_mmpnet` (kök) | 0.5290 | — | — | — | 0.4884 | — |
| H01 `H01_setfit_emrecan` | 0.5670 | +3.80 (vs kök) | 38/50 | 3.2e-4 | 0.5164 | TUT |
| H02 `H02_setfit_mmpnet_kmeans` | 0.5697 | +4.08 (vs kök) | 35/50 | 1.7e-4 | 0.5328 | TUT |
| H03 `H03_setfit_mmpnet_metasil` | 0.5255 | −0.35 (vs kök) | 24/50 | 0.73 | 0.4885 | ÖLDÜR |
| **H04** `H04_setfit_emrecan_h02sec` | **0.5887** | **+1.89 (vs H02)** | 37/50 | **0.0017** | 0.5512 (+1.84, p=0.006) | **TUT** |
| H04 − H01 (doğrudan, aynı üçlü) | — | +2.17 | 36/50 | 0.0076 (iki yönlü) | +3.48 | — |
| H04 − kök (doğrudan) | — | +5.97 | 40/50 | 4e-6 (iki yönlü) | +6.28 | — |

---

## 1. S/D/I denetimi

### 1a. S — uygulama doğru mu? (bağımsız denetim: dosyalardan, kartın metrik alanlarına güvenmeden)

| Denetim | Sonuç |
|---|---|
| `metrics.json` ↔ `preds_val.jsonl` yeniden hesap (valfs ve val makro-F1) | en büyük fark **0.0** (4 kol × 50 koşum = 200/200) |
| `.done` içindeki metrik ↔ `metrics.json` | 0 fark |
| `karisiklik.json` ↔ tahminlerden kurulan karışıklık matrisi | 0 uyumsuz |
| preds `y` alanı ↔ veri dosyasındaki etiket; `olasilik` argmax ↔ `tahmin` | 0 / 0 uyumsuz |
| Bölme içeriği | yalnız `val` / `val_fewshot` (bölme dışı satır 0); örnek sayıları OffE 3174/200, TSAT 593/300, 200/200 koşumda doğru |
| k-shot id'leri (H04 `kshot_ids.json`) = H02 (sıra dahil) | **50/50**. Kök ile aynı olan: 0/50 |
| Seçim dosyasının sha256'sı (diskte yeniden hesaplandı) = H04 `secim_sha256` = H02 `secim_sha256`; dosyadaki id'ler = koşumun id'leri | **50/50**, 50/50 |
| `h02_run` alanı = analizin bağımsız bulduğu H02 koşumu | 50/50 |
| Bit-bit aynı valfs: H04 = H02 / H04 = H01; valfs tahmin vektörü H04 = H02 | 0/50 / 0/50; 0/50 → **plasebo yok** |
| `model_sha` = emrecan `7e10e2fb…`; `param_sayisi` ∈ [1.10e8, 1.12e8] (110,617,344) | 50/50; 50/50 |
| `n_adim`, `n_cift` = H02 | 50/50 (tek değişken korunmuş: aynı çift sayısı, aynı adım) |
| `gpu_tasma` = 0, `govde_gomme_donuk` = 1, `kshot_gecerli` = 1 | 50/50 |
| Kontrol satırı `kontrol_H04_ilkk_offe_k8_s0` (`--secim ilk_k`) ↔ `20261001-181515_H01_setfit_emrecan_offe_k8_s0` | valfs 0.6124031007751938 = 0.6124031007751938 (**bit-bit**), val 0.5233717… = aynı; **3174+200 tahminin tamamı aynı** → sarmalayıcı H01 yolunu bozmuyor, hat deterministik |
| Kart istatistiğinin bağımsız yeniden hesabı | Δ +0.018946, 37/13, p_tek 0.001714, en büyük hücre +0.0793 → `karar-H04.md` ile aynı |

**S hükmü: temiz.** Şefin mekanik sayımı (50/50 `kshot_ayni_H02`=1, `secim_sha_H02_ayni`=1, `metrik_ayni_H02`=0) dosya düzeyinde doğrulandı.

### 1b. D — davranış makul mü?

- **Yön:** 10 hücrenin 8'inde Δ>0. Kartın bandı (−0.5 ile +3.0, merkez +1.5) içinde. İNCELE eşiğinin (+7.0) ve hücre tavanının (+0.14;
  en büyük +0.079) çok altında. SOTA tavanı aşılmadı (en yüksek hücreler OffE k32 0.744, TSAT k16 0.626).
- **Set ayrışması (kartta öngörülmemişti):** kazancın tamamı TSAT'tan geliyor. TSAT **+3.99** (21/25, p=1.2e-5), OffE **−0.20** (16/9, p=0.62).
  OffE'de H04 ≈ H01 ≈ H02 (0.623 / 0.624 / 0.625). OffE'nin içinde k≥8 kazancı (+4.7…+5.1) k≤4 kaybıyla (−7.7) sıfırlanıyor (§4).
- **Ara katman (D-ara katman):** gövde değişiminin H01'de ölçülen izleri H04'te de görülüyor: ort. güven 0.697→0.799, Z1 URL-FP düşüşü,
  tahmin-positive oranının gerçek önsele inmesi (§5). Bunlar gövdenin devrede olduğunu doğruluyor.
- **Zaman penceresi karıştırıcısı (açık test):** günlük, 23:59–00:35 arasında H04 GPU'da koşarken CPU'da ek iş çalıştığını kaydetmiş
  ("doğruluk metriklerini etkilemez" notuyla). OffE k≤4'teki **5 kötü üçlünün beşi de** bu pencerede başlamış (k2 s2 23:59, k4 s2 00:00,
  k2 s3 00:16, k2 s4 00:31, k4 s4 00:32). Pencere dışındaki 4 üçlü (s0, s1) sorunsuz. Ancak seed ile saat tamamen örtüşüyor: ızgara önce
  s0–s1'i (ön-uçuş dahil), sonra s2–s4'ü koştu. Pencere içindeki diğer 25 üçlüde H04 − H02 ortalaması +3.4 puan (19/25 pozitif); pencere dışındaki 20 üçlüde +4.8 (18/20). Ayrıca zamandan bağımsız bir vekil
  (§4c: yalnız train metninin ön-eğitimli gömmesi) aynı seed'leri işaret ediyor ve kök ebeveynin çöküşlerini de (başka gün, yüksüz makine)
  öngörüyor. CPU yükünün GPU sayısallığını değiştirmesi beklenmez (BERT yolunda cuDNN algoritma seçimi yok). **Yine de kapatılması ucuz:**
  tur-3 kuyrukları bittikten sonra `H04 offe k2 s3` koşumunu tek başına yeniden koşmak (≈1 dk GPU) valfs 0.38367658276125094'ü bit-bit
  üretmeli. Üretmezse §4'ün yorumu geçersizleşir ve arıza kaydı açılır.

### 1c. I — iddia dürüst mü?

| Konu | Ölçülen | Okuma |
|---|---|---|
| Ortalama ile konum tahmini ayrışıyor | Δ_ana (ortalama) **+1.89** · medyan d **+3.47** · Hodges–Lehmann **+3.22** | d dağılımı sola çarpık: OffE k=2'deki 3 üçlü −0.13…−0.26 |
| %95 GA (ortalama) | basit t: **[−0.29, +4.08]** · iid bootstrap: [−0.33, +3.85] · hücre-tabakalı bootstrap: **[+0.38, +3.36]** | Ön-kayıtlı test (tek yönlü Wilcoxon) anlamlı ve karar geçerli. Ortalamanın basit GA'sı ise 0'ı içeriyor. K5'te (D2) iki ölçü birlikte raporlanmalı ve "+1.9 puan" GA'sız yazılmamalı |
| Ölçülen MDE | hücre-içi H04–H02 seed korelasyonu **Pearson 0.10 / Spearman 0.05**; hücre-içi fark std'si 6.05 puan → tek yönlü **MDE ≈ 2.1 puan** | Kartın "örnekler aynı → korelasyon yüksek, MDE alt uca yakın" varsayımı **tutmadı**: örnekler aynı olsa da gövde değişince seed düzeyi başarı neredeyse bağımsız (H01'de de ρ 0.08 idi). Gözlenen Δ (+1.89) MDE'nin altında. Karar rank testinden geliyor |
| Sağlamlık (bir hücre dışarıda) | Δ +1.22 … +3.34, en büyük p 0.0098 | Tek hücreye dayanmıyor. En küçük Δ OffE k32 çıkarılınca, en büyük Δ OffE k2 çıkarılınca |
| Duyarlılık | H04 çöküşleri hariç (48): Δ +2.88, p=1.1e-4 · OffE k≤4 hariç (40): Δ +4.29, p=1e-7 | Post-hoc dışlamalar, yalnız bilgi amaçlı. Karar 50 üçlüyle verildi |
| I-bedel (ödünleşim) | ECE val **+7.3 puan** (p=3e-6); OffE k=2 hücresi −11.1 ve 2 yeni çöküş (H02 0/50 → H04 2/50); OffE set düzeyinde kazanç yok | Makalede gizlenmez (M7). "H04 iki sette de iyileştirir" yazılamaz, doğru ifade "TSAT'ta +4.0; OffE'de k≥8'de +4.7, k≤4'te −7.7, set ortalamasında ≈0" |
| I-aşırı etki | yok (kök ebeveyne göre +5.97; gövde literatür bandı +1…+5 ile seçim etkisinin toplamı aralığında) | — |

### 1d. Kırmızı bayrak taraması

| Bayrak (rol tanımı) | Sonuç |
|---|---|
| Δ > "görülmemiş" eşiği (+7.0) / hücre tavanı (+0.14) / SOTA tavanı | Hayır (+1.89 / +0.079 / OK) |
| Ebeveynle bit-bit aynı (plasebo) | Hayır (0/50) |
| n < 3 | Hayır (5 seed × 10 hücre, 50/50) |
| İkincil metrikte belirgin bedel | **Evet, iki tane → "ödünleşim" notu (TUT'u engellemez):** (i) kalibrasyon: ECE val 0.136→0.209 (öngörülmüştü); (ii) alt-grup çöküşü: OffE k=2 valfs 0.588→0.476, 2 çöküş (tahminlerin >%90'ı OFF), val ECE 0.068→0.317 |
| Beklentinin tersi ve mekanizma açıklanamıyor | Kısmen ters: kart OffE k≤4'te ≈0 bekliyordu, ölçülen −7.7. Mekanizma **ölçülmüş bir vekille kısmen açıklandı** (§4c, ρ = 0.82). Hat temiz, kontrol satırı bit-bit → İNCELE gerektirmiyor. Açık kalan tek test zaman penceresi (§1b) |
| Seed gürültüsü içinde kalan Δ (doygun benchmark) | Hayır: rank testi p=0.0017, TSAT 21/25. Ama ortalama Δ ölçülen MDE'nin altında (§1c) |

**Kırmızı bayrak (TUT'u engelleyen veya İNCELE gerektiren): 0.** Ödünleşim bayrağı 2 (ECE, OffE k=2 çöküşü). İstatistik notu 2
(ortalamanın basit GA'sı 0'ı içeriyor; OffE set düzeyi Δ ≈ 0). Açık ucuz test 1 (zaman penceresi, tek koşum).

---

## 2. Kartın ön-kayıtlı öngörüleri — tek tek

(Δ = H04 − H02, aynı 50 / 25 üçlü; p iki yönlü, tanımlayıcı.)

| # | Öngörü (kart metni) | Ölçülen | Hüküm |
|---|---|---|---|
| Ana | Δ vs H02 −0.5 ile +3.0, merkez ≈ +1.5 | **+1.89** | **TUTTU** (merkeze yakın) |
| Hücre | Kazanç OffE k=8, OffE k≥16, TSAT k=8'de; OffE k≤4 ve TSAT k≤4'te ≈ 0 | OffE k8 **+5.1**, OffE k≥16 **+4.7**, TSAT k8 **+4.2** ✓ · TSAT k≤4 **+3.7** (≈0 değil, kazanç) · OffE k≤4 **−7.7** (≈0 değil, kayıp) | **KISMEN**: kazanç bantları tuttu. k≤4 öngörüsü iki sette zıt yönlerde tutmadı |
| (1) | ECE(H04) > ECE(H02) **ve** < ECE(H01); toplamsal projeksiyon val ≈ 0.19 | val 0.136 → **0.209** (H01 0.251), +7.3, 38/12, p=3e-6 · valfs 0.145 → 0.209 (H01 0.235), +6.4, p<1e-5 · güven 0.697→0.799 (50/50 arttı; H01 0.799) | **TUTTU** (iki koşul da). Projeksiyonun biraz üstünde (0.209 vs 0.19). Ödünleşim (M7) |
| (2) | TSAT notr F1 \|Δ\| ≤ 3 puan | val 0.366→0.383 (**+1.7**, p=0.11) · valfs 0.441→0.460 (**+1.9**, p=0.16) · notr→positive −1.9 (p=0.17) | **TUTTU** |
| (3) | Z1 URL'li non-positive FP **azalır** (H02 0.450) | **0.450 → 0.299** (−15.1, 3/22, p=4e-4). H01 0.404'ün ve H03 0.351'in de altında. URL'siz 0.145→0.132 · check-in tahmin-positive 0.679→**0.548** (gerçek 0.473), check-in makro-F1 0.355→**0.484** (+13.0, p=4e-6) · URL'li positive recall 0.684→0.688 (H03'teki gerçek-sinyal kaybı yok) · k-shot positive URL payı ↔ FP farkı Spearman ρ **0.47** (p=0.017; H02 0.09, H01 0.13) | **TUTTU** (güçlü). Spearman'a yön öngörülmemişti. Bileşim–FP ilişkisinin H04'te yeniden belirmesi, FP düzeyi düşmüşken, keşif niteliğinde bir gözlemdir (n=25, düzeltmesiz) |
| (4a) | k≤8 seed std oranı std(H04)/std(H02) ortancası ≤ 1.25 | **1.15** (offe k2 **2.01**, k4 0.40, k8 0.92; tsat k2 1.30, k4 1.00, k8 **1.73**) | **TUTTU** (sınıra yakın). İki hücrede > 1.25 |
| (4b) | std(H04)/std(kök) (bilgi) | ortanca **0.56** (k≤8) | seçimin kök ebeveyne göre varyans kazancı büyük ölçüde korunuyor |
| (4c) | valfs çökme sayısı 0 | **2/50** (OffE k2 s2, s3; ikisi de OFF'a). H02 0/50, kök 2/50 (OffE k2 s3, s4) | **TUTMADI** (§4) |
| (5a) | OffE k=8 hücresi ≥ 0.627 (Δ ≥ +1.8) | **0.660** (Δ **+5.1**, 5/5) | **TUTTU** (H02'nin tek olumsuz hücresi onarıldı. s1 0.503→0.572, s3 0.615→0.726) |
| (5b) | OffE k=8'de valfs tahmin-OFF < 0.40 olan seed sayısı ≤ 1 | **2** (s1 0.36, s3 0.38) | **TUTMADI** (sınırda). Ölçüt bir arıza vekiliydi ama bu iki seed arızalı değil: s3 hücrenin **en iyi** seed'i (0.726). Düşük tahmin-OFF artık NOT F1'i bozmuyor (0.759→0.693 / OFF F1 0.573→0.693) |
| 2×2 | Etkileşim ort(I) < 0, merkez ≈ −2.3 | **−1.91** (25/25, p=0.91) | **Yön TUTTU**. Ama üçlü düzeyinde 0'dan ayırt edilemiyor ve tamamı OffE k≤4'te (§3) |
| 2×2 | H04 − H01 ≈ +1.8 | **+2.17** (36/50, p=0.0076) | **TUTTU** |
| Diğer | `egitim_sure_sn` ≈ −%11, `gpu_bellek_tepe_mb` ≈ −635 MB, `param_sayisi` 110,617,344, `n_adim`/`n_cift` = H02 | süre 71.4→60.6 s (**−%15**, 0/50 arttı) · bellek 2395→1757 MB (**−638**) · param ✓ · adım/çift 50/50 ✓ | **TUTTU**. Süre notu: 23:59–00:35 penceresindeki H04 süreleri CPU yüküyle şişmiş olabilir. Bu yalnız H04 aleyhine bir yanlılık olur, yani gerçek hızlanma ≥ %15 |
| Diğer | tam-val makro-F1 (H02 0.5328) | 0.5512 (+1.84, 38/12, p=0.006). TSAT +4.4 (p=1e-6), OffE −0.7 (p=0.83) | valfs ile aynı desen |
| Diğer | OffE tahmin-OFF (H02 0.414; doğal önsel 0.193) · OFF kesinliği | 0.449 (+3.5, p=0.79; artış k=2 çöküşlerinden geliyor) · 0.304→0.332 (+2.8, p=0.16) | OFF aşırı tahmini sürüyor (Z4/iii), H04 çözmedi |
| Diğer | OffE uzunluk kısayolu korunuyor mu (Q4−Q1, Q4 makro-F1) | Q4−Q1 0.250→**0.129** (−12.1, 5/20, p=2.5e-4) · Q4 tahmin-OFF 0.546→0.520 · Q4 makro-F1 0.556→0.567 | H02'nin uzunluk kazancı **korundu ve büyüdü** (kök 0.321'den 0.129'a) |
| Diğer | @USER farkı (Z4) | 0.167→**0.064** (−10.3, 3/22, p=5e-5) | H02'nin @USER artış eğilimi geri alındı (H01 düzeyi 0.067) |
| Diğer | TSAT negative / positive F1 (val) | 0.593→0.656 (+6.2, p=0.003) / 0.515→0.569 (+5.4, p=8e-5) | iki sınıf da arttı. tahmin-positive 0.283→0.267 (gerçek 0.288) |

**Özet:** 12 ön-kayıtlı yön öngörüsünden (4b bilgi satırı hariç) 9'u tuttu, 1'i kısmen tuttu (hücre öngörüsü: k≤4 kısmı tutmadı),
2'si tutmadı (çökme sayısı 0; OffE k=8 tahmin-OFF vekili). Tutmayan/kısmen üç maddenin ikisi aynı olaydır: OffE k=2 OFF-çöküşü (§4).

---

## 3. 2×2 faktöriyel — bileşen katkıları ve etkileşim

Tasarım: gövde {mmpnet, emrecan} × seçim {rastgele (kökün `create_samples` ilk-k'sı), k-means (mmpnet uzayında merkeze en yakın)}. Dört kol
aynı 50 (set, k, seed) üçlüsünde. EB ile H01'in örnekleri aynı, H02 ile H04'ünkiler aynı. Bu yüzden etkileşim üçlü başına tanımlı:
**I_i = (H04 − H02)_i − (H01 − EB)_i = (H04 − H01)_i − (H02 − EB)_i**. Ek koşum yok.

### 3a. Ana tablo (valfs makro-F1 × 100; 50 üçlü ortalaması)

| Gövde \ Seçim | Rastgele | k-means (mmpnet uzayı) | Seçimin basit etkisi |
|---|---|---|---|
| mmpnet (278M) | **52.90** (kök) | **56.97** (H02) | +4.08 |
| emrecan (110M) | **56.70** (H01) | **58.87** (H04) | +2.17 |
| Gövdenin basit etkisi | +3.81 | +1.90 | **I = −1.91** (25+/25−, iki yönlü p = 0.91; bootstrap %95 GA [−5.2, +1.1]) |

Ana etkiler (iki düzeyin ortalaması): gövde **+2.85**, seçim **+3.12**. Toplamsal tahmin H04 = 60.78, gözlenen **58.87**.
Üçlü-başına kâhin max(H01, H02) − kök = +5.92. **H04 − kök = +5.97**: birleşim, ortalamada "her üçlüde iki bileşenden iyisini seçmek" kadar
kazandırıyor ve H04 33/50 üçlüde iki tek bileşenin ikisini de geçiyor (≥ max).

### 3b. Set ve k-bandı kırılımı (puan)

| Kapsam | n | EB | H01 | H02 | H04 | gövde\|rast. | gövde\|k-means | seçim\|mmpnet | seçim\|emrecan | **I** | I +/− | p (iki yönlü) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **TSAT** | 25 | 46.99 | 50.97 | 51.45 | 55.44 | +3.98 | +3.99 | +4.46 | +4.47 | **+0.01** | 11/14 | 0.89 |
| **OffE** | 25 | 58.80 | 62.44 | 62.50 | 62.30 | +3.63 | −0.20 | +3.70 | −0.14 | **−3.84** | 14/11 | 0.83 |
| OffE k≤4 | 10 | 51.93 | 56.67 | 59.28 | 51.59 | +4.74 | −7.70 | +7.36 | −5.08 | **−12.44** | 3/7 | 0.11 |
| OffE k=8 | 5 | 62.70 | 63.93 | 60.89 | 65.95 | +1.23 | +5.06 | −1.80 | +2.02 | +3.83 | 4/1 | 0.31 |
| OffE k≥16 | 10 | 63.73 | 67.46 | 66.52 | 71.19 | +3.73 | +4.66 | +2.79 | +3.73 | +0.93 | 7/3 | 0.23 |
| TSAT k≤4 | 10 | 39.29 | 43.94 | 45.14 | 48.84 | +4.65 | +3.69 | +5.85 | +4.89 | −0.96 | 4/6 | 0.92 |
| TSAT k=8 | 5 | 49.48 | 53.01 | 51.78 | 55.96 | +3.53 | +4.19 | +2.30 | +2.96 | +0.66 | 3/2 | 1.0 |
| TSAT k≥16 | 10 | 53.45 | 56.97 | 57.59 | 61.78 | +3.52 | +4.19 | +4.14 | +4.80 | +0.66 | 4/6 | 0.92 |

Hücre bazında I (puan): OffE k2 **−19.95**, k4 −4.92, k8 +3.83, k16 −0.21, k32 +2.08 · TSAT k2 +1.40, k4 −3.31, k8 +0.66, k16 +2.87, k32 −1.54
(`tur2_faktoriyel.csv`).

### 3c. Alt-toplamsallık nereden geliyor? (duyarlılık; post-hoc, yalnız açıklayıcı)

| Alt küme | n | I (puan) | gövde\|k-means | seçim\|emrecan |
|---|---|---|---|---|
| Tümü | 50 | −1.91 | +1.90 | +2.17 |
| Kökün çöktüğü 2 üçlü hariç (OffE k2 s3, s4) | 48 | −0.33 | +2.77 | +2.90 |
| Herhangi bir kolun çöktüğü 3 üçlü hariç (OffE k2 s2, s3, s4) | 47 | **−0.06** | +3.21 | +3.30 |
| OffE k≤4 hariç | 40 | +0.72 | +4.29 | +3.98 |
| Kökün en kötü çeyreği (13 üçlü) | 13 | **−9.25** (3/10) | −0.10 | +2.24 |
| Kökün kalan 37 üçlüsü | 37 | +0.67 | +2.60 | +2.14 |

**Okuma (I).** Ortalama etkileşim negatif (−1.91) ve kartın öngördüğü yönde. Ancak bu **yaygın bir alt-toplamsallık değil**, iki
kaynaktan gelen yerel bir olay:
1. **Ön-kayıtlı ortak kısım:** kökün en kötü çeyreği. Burada iki bileşen de aynı çöküşleri onarıyor (H01 +9.2, H02 +11.5). Birleşim bu
   kazancı ikinci kez alamıyor (I = −9.25). Kart bunu önceden yazmıştı.
2. **Önceden yazılmamış yeni çöküşler:** H04, OffE k=2'de kendi iki çöküşünü üretiyor (s2, s3).

Çöküş içeren 3 üçlü dışarıda bırakılınca **I = −0.06**: iki bileşen kalan 47 üçlüde **neredeyse tam toplamsal** (gövde +3.2 / +3.3,
seçim +3.3 / +3.4). TSAT'ta tüm üçlülerde toplamsal (I = +0.01). Etkileşim üçlü düzeyinde 0'dan ayırt edilemiyor (p = 0.91). Bu yüzden
makalede "bileşenler alt-toplamsal" diye genel bir iddia **yapılamaz**. Doğru ifade şudur: "ortalamada alt-toplamsal; fark, k=2
OffensEval'deki kararsız (çöküşe yatkın) hücreye ve iki bileşenin aynı kötü seed'leri onarmasına yoğunlaşıyor".

### 3d. Makaleye girecek "bileşen katkısı" tablosu — taslak

> **Tablo X.** Bileşen katkısı (doğrulama, `val_fewshot` makro-F1 × 100; OffensEval-TR + TSATweets, k ∈ {2,4,8,16,32} × 5 seed, aynı
> 50 (set,k,seed) üçlüsü). Δ'lar eşleştirilmiş; p tek yönlü Wilcoxon (kart kuralı) veya iki yönlü (†).
>
> | Sistem | Gövde | Seçim | Ana metrik | OffE | TSAT | Δ (ebeveyn) | p |
> |---|---|---|---|---|---|---|---|
> | Kök SetFit | mmpnet | rastgele | 52.9 | 58.8 | 47.0 | — | — |
> | + Türkçe gövde (H01) | emrecan | rastgele | 56.7 | 62.4 | 51.0 | +3.8 (kök) | 3.2e-4 |
> | + k-means seçim (H02) | mmpnet | k-means | 57.0 | 62.5 | 51.4 | +4.1 (kök) | 1.7e-4 |
> | **Birleşim (H04)** | emrecan | k-means (mmpnet uzayı) | **58.9** | 62.3 | **55.4** | +1.9 (H02) / +2.2 (H01)† | 1.7e-3 / 7.6e-3† |
> | Etkileşim I | | | −1.9 | −3.8 | +0.0 | (25/25, p=0.91†) | |
>
> *Dipnot taslağı:* "Etkileşim, k=2 OffensEval'deki üç (set,k,seed) üçlüsünde yoğunlaşıyor. Bu üçlüler dışarıda bırakıldığında
> bileşenler toplamsaldır (I = −0.1 puan). Birleşimin ortalama kazancı (+1.9) ile medyan kazancı (+3.5) arasındaki fark bu üçlülerden
> gelir. Kalibrasyon bedeli: ECE 0.136 → 0.209."

---

## 4. OffE k≤4 kaybının teşhisi (k=2 −0.111, k=4 −0.043 vs H02)

### 4a. Seed düzeyi (valfs makro-F1 · valfs tahmin-OFF; dengeli valfs'te doğru oran 0.50)

| k | seed | EB | H01 | H02 | **H04** | H04−H02 | H04−H01 | H04 tahmin-OFF (valfs / val) | H04 F1 NOT / OFF (valfs) | H02 F1 NOT / OFF |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 0.574 | 0.493 | 0.520 | 0.519 | −0.001 | +0.026 | 0.54 / 0.52 | 0.500 / 0.538 | 0.529 / 0.510 |
| 2 | 1 | 0.427 | 0.585 | 0.612 | 0.620 | +0.007 | +0.035 | 0.53 / 0.47 | 0.608 / 0.631 | 0.667 / 0.558 |
| 2 | 2 | 0.573 | 0.527 | 0.547 | **0.368** | **−0.178** | −0.158 | **0.965 / 0.949** (çöküş) | **0.075** / 0.662 | 0.470 / 0.624 |
| 2 | 3 | *0.353* | 0.579 | 0.639 | **0.384** | **−0.256** | −0.196 | **0.925 / 0.914** (çöküş) | **0.122** / 0.646 | 0.594 / 0.684 |
| 2 | 4 | *0.420* | 0.605 | 0.619 | **0.491** | **−0.129** | −0.114 | 0.795 / 0.737 | 0.340 / 0.641 | 0.604 / 0.635 |
| 4 | 0 | 0.593 | 0.483 | 0.531 | 0.569 | +0.038 | +0.085 | 0.31 / 0.25 | 0.653 / 0.484 | 0.486 / 0.575 |
| 4 | 1 | 0.496 | 0.529 | 0.518 | 0.607 | +0.089 | +0.077 | 0.65 / 0.53 | 0.550 / 0.664 | 0.484 / 0.551 |
| 4 | 2 | 0.485 | 0.672 | 0.662 | 0.533 | −0.129 | −0.138 | **0.26** / 0.33 (OFF eksik) | 0.645 / **0.421** | 0.713 / 0.612 |
| 4 | 3 | 0.644 | 0.601 | 0.580 | 0.532 | −0.048 | −0.069 | 0.63 / 0.60 | 0.471 / 0.593 | 0.588 / 0.571 |
| 4 | 4 | 0.628 | 0.593 | 0.700 | 0.537 | −0.163 | −0.056 | **0.855** / 0.75 (OFF fazla) | **0.372** / 0.701 | 0.697 / 0.703 |

*İtalik:* kökün çöküşleri (tahmin-OFF 0.985 / 0.925). Hücre özetleri: OffE k=2 H04 0.476 ± 0.104 (H02 0.588 ± 0.051, H01 0.558 ± 0.046,
kök 0.470 ± 0.099). Hücre tahmin-OFF valfs 0.751 (H02 0.535), NOT F1 0.329 (H02 0.573), OFF F1 0.624 (H02 0.602), val ECE 0.317 (H02 0.068).
OffE k=4 H04 0.555 ± **0.032** (H02 0.598 ± 0.080). Tahmin-OFF 0.539 (H02 0.501), NOT F1 0.538 / OFF F1 0.573, çöküş yok.

### 4b. Hata hipotezleri ve testleri

| Hipotez | Test | Sonuç |
|---|---|---|
| Yanlış seçim dosyası / gövde / tokenizer | k-shot = H02 (dosya + sha 50/50), `model_sha` emrecan 50/50, `govde_tokenizer` BertTokenizerFast, kontrol satırı H01'i bit-bit üretiyor | **Reddedildi** |
| Metrik hesabı | preds'ten yeniden hesap 0 fark; karışıklık matrisi tutarlı | **Reddedildi** |
| valfs örnekleme artefaktı (200 örnek) | Tam val (3174) aynı yönde ve daha güçlü: k=2 tam-val Δ −0.160; çöken seed'lerde val tahmin-OFF 0.949 / 0.914 | **Reddedildi** |
| Bağlanmamış seed / determinizm | Kontrol satırı farklı oturumlarda bit-bit (H04 23:28 ↔ H01 18:15). Tur-1'de H02 ve H03 kontrolleri de bit-bit | **Reddedildi** (yük altında determinizm doğrudan sınanmadı → §1b açık test) |
| CPU yükü (23:59–00:35) sayısallığı değiştirdi | Kötü üçlüler pencere içinde, ama seed ≡ saat. Pencere içindeki diğer 25 üçlüde Δ +3.4 puan (19/25). Zamandan bağımsız vekil (§4c) aynı seed'leri gösteriyor | **Olası değil**; tek koşumlu yeniden üretim testi önerilir |
| H02'nin k=4 s4 değeri iyimser (ebeveyn şansı, ortalamaya dönüş) | H02 k4 std 0.080 (en geniş hücrelerden), s4 0.700 hücresinin en iyisi. H04 k4 değerleri dar (0.53–0.61) | **k=4 için büyük ölçüde destekleniyor.** k=4 d'leri +0.038, +0.089, −0.129, −0.048, −0.163 → ort −0.043 ± 0.047 (SE) ≈ 0.9 SE: **gürültü içinde**, çöküş yok |
| **Gerçek etki: gövde × sabit örnek etkileşimi (k=2'de OFF-çöküşü)** | §4c | **k=2 için destekleniyor** |

### 4c. Mekanizma testi — ön-eğitimli uzayda k-shot geometrisi (yalnız train metni)

Mevcut iki train havuzu önbelleği salt-okunur kullanıldı: `varyantlar/H02_kmeans/cache/*mmpnet*.npz` ve
`varyantlar/H06a_emrecan_emsec/cache/*emrecan*.npz` (5 seed × k=32 havuz birleşimi, OffE 2,981 metin, L2-normalize; val/test yok).
Her koşumun k-shot örneklerinden sınıf merkezleri alındı ve havuzdaki tüm train metinleri en yakın merkeze atandı. Bu bir **eğitim-öncesi
vekildir**: sınıflandırıcı ince ayardan önce kendi gövdesinin uzayında bu örneklerle ne kadar OFF'a yatkın başlıyor? Vekil her kol için
kendi gövdesinin uzayında ve kendi k-shot'uyla hesaplandı (EB: rastgele+mmpnet, H01: rastgele+emrecan, H02: k-means+mmpnet,
H04: k-means+emrecan).

| Ölçü | Değer |
|---|---|
| Vekil (havuz tahmin-OFF) ↔ gözlenen valfs tahmin-OFF, **OffE k=2, dört kol birlikte** | Spearman **ρ = 0.82** (n=20, p=9e-6) |
| aynı, OffE k≤4 / tüm OffE | ρ = 0.64 (n=40, p=7e-6) / 0.57 (n=100, p=9e-10) |
| Dört çöküşün (kök s3, s4; H04 s2, s3) vekil değeri | 0.968, 0.889 / 0.846, 0.713. **Dördü de > 0.68.** k=2'de vekili > 0.68 olan 8 koşumun 4'ü çöktü (eşik post-hoc: gerekli görünüyor ama yeterli değil) |
| H04'ün k=2 seed'lerinde vekil (k-means örnekleri, emrecan uzayı) | s0 0.628 · s1 0.581 · **s2 0.846 · s3 0.713 · s4 0.688** → kötü üç seed vekili en yüksek üç seed |
| Aynı örnekler mmpnet uzayında (H02) | s2 0.634 · s3 0.471 · s4 0.770 → H02 bu seed'lerde çökmedi (tahmin-OFF 0.67 / 0.63 / 0.54) |
| OffE k≤4 ortalaması: k-means örneklerinin vekili emrecan / mmpnet; rastgele örneklerin emrecan | **0.668** / 0.589; 0.603. Mmpnet'te "tipik" seçilen örnekler emrecan uzayında OFF merkezini daha "merkezî" yapıyor. k=8'de tersine dönüyor (0.527 / 0.535) |
| H04 valfs ↔ emrecan-uzayı vekil makro-F1, OffE k≤4 | ρ = 0.81 (n=10, p=0.005). Not: k=2/k=4 farkını da içeriyor, hücre içi n=5 ile ayrıştırılamaz |

**Hüküm (OffE k≤4): k=2 gerçek bir etki, k=4 gürültü. İkisi de artefakt değil, ama k=2'nin büyüklüğü güvenilir biçimde ölçülemiyor.**
- **k=2 (−0.111):** 5 seed'in 3'ünde tek yönlü **OFF-çöküşü** var (NOT F1 0.08–0.34). Hat temiz. Tam val aynı yönde. Çöküşler, yalnız
  train metninden hesaplanan ön-eğitimli geometri vekiliyle öngörülebiliyor; aynı vekil kökün başka gün koşan çöküşlerini de öngörüyor.
  Bu, Pecher ve ark.'nın (arXiv:2402.12817) "örnek seçimi etkisi model seçimiyle etkileşir" bulgusunun bu verideki somut biçimidir:
  mmpnet uzayında tipik seçilen 2+2 örnek, emrecan uzayında OFF'a yatkın bir başlangıç kuruyor. 4 metinle eğitilen 10 adımlık kontrastif
  aşama bunu düzeltemiyor. OffE k=2 bu hattın bilinen kararsız hücresi (kök de 2/5 çöktü). Hangi seed'lerin çökeceği gövde × örnek
  bileşimine bağlı: kök s3/s4, H01 hiçbiri, H02 hiçbiri, H04 s2/s3. Bu yüzden k=2 farkının büyüklüğü (n=5, tek hücre, Wilcoxon'un
  ulaşabileceği en küçük p 0.0625) "sistematik bir kayma" diye değil, "**çöküş riskinin hangi seed'lere düştüğü değişti**" diye okunmalı.
- **k=4 (−0.043):** çöküş yok. H04 hücresi dar (std 0.032), fark yaklaşık 0.9 SE. H02'nin bu hücredeki geniş seed dağılımı (0.518–0.700)
  ebeveyni iyimser gösteriyor. Hata yönü de karışık: s2'de OFF eksik, s4'te OFF fazla tahmin ediliyor. **Ayrım yok.**
- **H01'in aynı hücreleri:** H01 (emrecan + rastgele örnek) OffE k=2'de çökmedi (0.558 ± 0.046) ve kökün çöküşlerini onardı (+8.8).
  H04 − H01 de aynı üç seed'de negatif (−0.16 / −0.20 / −0.11). Yani zarar "emrecan gövdesi" kaynaklı değil, emrecan ile mmpnet-seçili
  örneklerin **eşleşmesi** kaynaklı.

---

## 5. İkincil metrikler — H01 / H02 ile kıyas (tam val; aksi yazılmadıkça)

| Ölçü | Kök | H01 | H02 | **H04** | H04−H02 (p) | H04−H01 (p) | Okuma |
|---|---|---|---|---|---|---|---|
| ECE val / valfs | 0.200 / 0.191 | 0.251 / 0.235 | 0.136 / 0.145 | **0.209 / 0.209** | +7.3 (3e-6) / +6.4 (<1e-5) | −4.2 (0.007) / −2.6 (0.002) | gövdenin aşırı güveni (0.80) aynen taşındı. Seçim ECE'yi kısmen düşürüyor ama kökün de üstünde. Etkileşim val ECE'de +2.3 |
| ort. güven (val) | 0.717 | 0.799 | 0.697 | 0.799 | +10.3 (50/50) | +0.1 | güven tamamen gövdeye ait |
| ECE OffE k=2 hücresi (val) | 0.187 | 0.231 | 0.068 | **0.317** | — | — | çöküşler aşırı güvenli (en kötü kalibrasyon hücresi) |
| Z1 URL'li non-positive FP | 0.612 | 0.404 | 0.450 | **0.299** | −15.1 (4e-4) | −10.5 (0.03) | en düşük (H03 0.351'in de altında), gerçek-sinyal kaybı olmadan |
| Z1 URL'li − URL'siz FP farkı | 0.394 | 0.244 | 0.305 | **0.167** | −13.8 (2e-5) | −7.7 (0.03) | kısayolun %58'i kökten söküldü |
| check-in tahmin-positive (gerçek 0.473) / check-in makro-F1 | 0.818 / 0.279 | 0.640 / 0.359 | 0.679 / 0.355 | **0.548 / 0.484** | −13.1 / +13.0 | −9.2 / +12.6 | H03'ün aşırı düzeltmesi (0.392) yok |
| URL'li positive recall | 0.765 | 0.686 | 0.684 | 0.688 | +0.4 (0.98) | +0.3 | bileşenlerin bedeli korunuyor, yeni kayıp yok |
| TSAT notr F1 val / valfs | 0.311 / 0.376 | 0.335 / 0.397 | 0.366 / 0.441 | **0.383 / 0.460** | +1.7 / +1.9 (n.s.) | +4.8 (0.002) / +6.3 (7e-4) | notr kazancı seçimden geliyor (H02), gövde üstüne az ekliyor. Notr hâlâ en zayıf TSAT sınıfı |
| TSAT negative / positive F1 (val) | 0.552 / 0.501 | 0.623 / 0.525 | 0.593 / 0.515 | **0.656 / 0.569** | +6.2 / +5.4 | +3.3 / +4.4 | TSAT'taki toplamsallık sınıf düzeyinde de görülüyor |
| OffE tahmin-OFF (gerçek 0.193) / OFF kesinliği | 0.485 / 0.277 | 0.507 / 0.289 | 0.414 / 0.304 | 0.449 / 0.332 | +3.5 / +2.8 | −5.8 / +4.3 (0.03) | OFF aşırı tahmini (kalan kütle iii) çözülmedi |
| OffE Q4−Q1 tahmin-OFF / Q4 makro-F1 | 0.321 / 0.486 | 0.260 / 0.512 | 0.250 / 0.556 | **0.129 / 0.567** | −12.1 (2.5e-4) / +1.1 | −13.1 / +5.5 | uzunluk kısayolu en zayıf düzeyde |
| OffE @USER farkı | 0.100 | 0.067 | 0.167 | 0.064 | −10.3 (5e-5) | −0.3 | gövde bu kısayolu bastırıyor |
| valfs çökme | 2/50 | 0/50 | 0/50 | **2/50** | +2 | +2 | §4 |
| k≤8 ort. hücre std'si | 0.071 | 0.054 | 0.046 | 0.050 | — | — | std oranı vs H02 ortanca 1.15, vs kök 0.56 |
| `egitim_sure_sn` / GPU tepe | 71.7 / 2394 | 63.6 / 1759 | 71.4 / 2395 | 60.6 / 1757 | −%15 / −638 MB | −%5 (0.055) / ≈0 | H04'ün H01'den hızlı olması büyük olasılıkla k-means'in kısa örneklerinden (OffE k-shot ort. uzunluk 118→106). Pencere notu §2 |

**Okuma (I).** H04, H01'in temsil kazanımlarını (Z1/check-in kısayolunun sökülmesi, @USER bastırma, negative F1) ve H02'nin seçim
kazanımlarını (notr F1, uzunluk kısayolu, OffE k=8 dışında varyans) **aynı anda taşıyor**. Z1 ve Z4'te iki bileşenin ayrı ayrı
ulaştığından daha düşük kısayol düzeyine iniyor. Bedel iki kalemde: kalibrasyon (gövdenin aşırı güveni) ve OffE k=2'de çöküş riski.

---

## 6. Tur-3 bağlantısı (kartlar DEĞİŞTİRİLMEDİ; yalnız yorum notları)

H05a (gövde emrecan → e5, ebeveyn H04) ve H06a (seçim gömmesi mmpnet → emrecan, ebeveyn H04) damgalı ve kuyrukta. Aşağıdakiler
**kart kuralı değildir**. Tur-3 tahlilinde kullanılacak okuma notlarıdır.

1. **Ebeveynin kötü üçlüleri tavan payı yaratıyor (ortalamaya dönüş).** H04'ün OffE k≤4'teki 5 kötü üçlüsü (k2 s2/s3/s4, k4 s2/s4)
   H02 düzeyine dönse, tur-3 kartının Δ_ana'sı yalnız bundan **≈ +1.7 puan** alır: (0.178+0.256+0.129+0.129+0.163)/50. Bu, H05a/H06a'nın
   MDE'si (≈1.8–2.5) ve kart bandlarıyla aynı ölçekte. Tur-1'deki "taban onarımı" durumunun aynısı. **Öneri:** tur-3 tahlilinde Δ_ana'nın
   yanında (i) bu 5 üçlü hariç Δ ve (ii) set bazında Δ birlikte raporlansın. Karar kuralı değişmez, kartın 50 üçlü kuralı geçerlidir.
2. **H06a doğrudan bu bulgunun testi.** H06a seçimi emrecan uzayında yapıyor. §4c'deki vekile göre H04'ün k=2 çöküşleri mmpnet-seçili
   örneklerin emrecan uzayındaki OFF yatkınlığıyla ilişkili. H06a'nın kartı ana mekanizmayı OffE k=8 ve k≤8 varyansı üzerinden yazmış. Bu
   tahlil, en bilgilendirici hücrenin **OffE k=2** olduğunu ekliyor (kart dışı ve post-hoc beklenti; kartın öngörü listesine girmez).
   H06a'nın OffE k=2 seçimleri için aynı vekil, koşumdan bağımsız olarak, `tur2_offe_kucukk.csv` yöntemiyle **önceden** hesaplanabilir
   (H06a'nın kshot dosyaları + mevcut emrecan önbelleği, CPU, saniyeler). Sonuca bakmadan önce hesaplanıp günlüğe damgalanırsa vekil
   ön-kayıtlı bir sınamaya dönüşür. Şefin kararıdır. Bu tahlil hesaplamadı ve H06a kshot dosyalarını okumadı.
3. **H05a:** örnekler H04 ile aynı, gövde değişiyor. Bu, H04−H02 ile aynı eşleştirme yapısı. Ölçülen hücre-içi seed korelasyonu ≈ 0.05–0.10,
   yani MDE ≈ 2.1 puan. H05a kartının "korelasyon düşük → MDE üst uca yakın" varsayımı bu ölçümle **tutarlı**. e5'in çöküş davranışı
   (XLM-R ailesi, mmpnet ile aynı tokenizer) önceden kestirilemez. e5 önbelleği olmadığından vekil hesaplanmadı. OffE k=2'deki farklar
   madde 1 gereği temkinle okunmalı.
4. **Durma kuralı:** tur-2 artışı +1.89 ≥ 1.0 → sayaç 0 (günlükle aynı). Not: +1.89 bir ortalama. Ölçülen MDE (2.1) ve basit GA ([−0.3, +4.1])
   göz önüne alınınca tur-2 artışının "≥ 1.0" olduğu nokta tahmini düzeyinde doğru, aralık düzeyinde belirsiz. Tarihli ek 3a nokta tahmini
   kullandığı için sayaç değişmez. Sınırlılık olarak yazılmalı.
5. **Tur-3 kartlarının ön-kayıtlı OffE k=8 öngörüleri** (H06a (4): "OffE k=8 ≥ H04'ün aynı hücresi; tahmin-OFF < 0.40 seed ≤ 1"):
   H04 k=8 hücresi 0.660 ± 0.060 ile artık zayıf değil, s1/s3'ün tahmin-OFF'u zaten 0.36/0.38. Bu öngörülerin "tahmin-OFF < 0.40"
   ayağı H04'te de tutmuyor (§2, 5b). Tur-3 okumasında bunun bir arıza vekili olmadığı not edilmeli.

---

## 7. "Başarısız denemeler / bileşen katkısı" için cümle taslakları

**Bileşen katkısı (makale, sonuçlar):**
> "Türkçe NLI-STS gövdesi (emrecan) ile sınıf-içi k-means örnek seçimi, kök SetFit sistemine tek tek eklendiğinde ana metriği sırasıyla
> +3.8 ve +4.1 puan artırdı. İkisi birlikte +6.0 puan artırdı (toplamsal beklenti +7.9; etkileşim −1.9 puan, üçlü düzeyinde 0'dan ayırt
> edilemez, p = 0.91). Alt-toplamsallığın tamamı iki yerden geliyor: (i) iki bileşenin de kök sistemin aynı çöken seed'lerini onarması
> (kökün en kötü çeyreğinde etkileşim −9.3 puan), (ii) birleşimin k=2 OffensEval'de iki yeni çöküş üretmesi. Çöküş içeren üç
> (set, k, seed) üçlüsü dışarıda bırakıldığında bileşenler toplamsaldır (etkileşim −0.1 puan). TSATweets'te etkileşim sıfırdır (+0.0)."

**Başarısız denemeler tablosu için satır önerisi** (günlüğe şef ekler; bu belge günlüğe yazmadı):

| Tur | Kart | Ne denendi | Ön-kayıtlı beklenti | Ölçülen | Karar | Neden kısmen başarısız (mekanizma) | Kanıt |
|---|---|---|---|---|---|---|---|
| 2 | H04 (alt bulgu) | H02'nin mmpnet uzayında seçilmiş örnekleriyle gövdeyi emrecan'a değiştirmek | Δ +1.5 (−0.5…+3.0); OffE k≤4 ≈ 0; çökme 0; etkileşim < 0 (≈ −2.3) | Δ +1.89 (TUT) ama OffE set düzeyinde −0.20; OffE k=2 −11.1 puan, 2 yeni OFF-çöküşü (0/50 → 2/50); etkileşim −1.91 (p=0.91), çöküşsüz 47 üçlüde −0.06 | TUT (ödünleşimli) | Bir gövdenin uzayında "tipik" seçilen örnekler başka bir gövdenin uzayında tipik değil. k=2'de (2+2 örnek) mmpnet-seçili örnekler emrecan uzayında OFF merkezini merkezîleştiriyor (eğitim-öncesi vekil ↔ gözlenen tahmin-OFF ρ = 0.82, dört kol). Ortak "taban onarımı" ikinci kez kazanılamıyor | `sonuclar/tahlil-tur2.md` §3–§4; `tur2_faktoriyel.csv`, `tur2_offe_kucukk.csv` |

**Kısa "öğrenilen" cümlesi (kart Sonuç bölümü / günlük tur tablosu için):**
> "Birleşim TSAT'ta tam toplamsal (+4.0), OffE'de k≥8'de +4.7…+5.1 ama k=2'de çöküşe yatkın. Seçim gömmesi ile gövde uzayının
> uyuşmaması k=2'de OFF-çöküşü üretiyor (ön-eğitimli geometri vekiliyle öngörülebilir). Alt-toplamsallık yaygın değil, çöküş hücresine
> yerel."

---

## 8. Sonraki tura öneri ve bütçe görüşü

- **Tur-3 zaten tanımlı** (H05a → H06a, ≈2.6 sa). Yeni kart önerilmiyor. Hata kütlesi şu anda (i) OffE OFF aşırı tahmini (tahmin-OFF 0.45
  vs gerçek 0.19, OFF kesinliği 0.33) — önsel/eşik çözümleri ek 3b gereği K4'te kapalı; (ii) TSAT notr (val F1 0.38); (iii) OffE k=2
  kararsızlığı. (iii)'ü H06a doğrudan, (ii)'yi H05a dolaylı hedefliyor.
- **Ucuz doğrulama (öncelik yüksek, ≈1 dk GPU, tur-3 kuyrukları bittikten sonra):** `H04 offe k2 s3` yeniden koşumu bit-bit
  (§1b). Yeni bir `runs/` dizini olur, kart dışıdır, karar etkilenmez. Yalnız determinizm ve CPU yükü sorusunu kapatır.
- **K5 ablasyonları (H04 nihai kalırsa; kartın öncelik sırası):** (a) seçim gömmesi → emrecan zaten H06a olarak tur-3'te. Kalanlar: H02-(c)
  (havuz 10·k → tüm sınıf; merkez-en-yakın → küme-içi rastgele) ve H01-(a) ham BERTurk. Bu tahlil, H02-(c) "küme-içi rastgele"
  ablasyonunun OffE k=2 çöküş sorusunu da ayırabileceğini ekler (tipiklik mi, kapsama mı).
- **K5 raporlama maddeleri:** ECE (0.209) ve güven (0.80) ödünleşimi. OffE set düzeyinde kazanç yok. k=2 OffE'de en kötü seed ve çöküş
  sayısı. Ortalama ile Hodges–Lehmann birlikte. Nihai sistem "seçimde 278M mmpnet, sınıflandırmada 110M emrecan" (H06a ÖLDÜR alırsa).
- **Bütçe:** günlüğe göre harcanan ≈14.2 / 32 sa, tur-3 ≈2.6 sa ile ≈16.8, TTC 8.7 + K5 ≈6 ile ≈31.5. Pay ≈0.5 sa, dar. Tur-3'ten sonra
  K4'e yeni tur açılması bütçeyi aşar. Tur-3'te TUT çıkmazsa sayaç 1 olur ve K5'e geçmek bütçe açısından da doğru olur.

---

## 9. Açık riskler (tur-1 §6 listesine ek)

9. **Ana metrik kazancı ortalamada MDE altı.** Rank testi anlamlı, ama ortalamanın basit GA'sı 0'ı içeriyor. Makalede tek yönlü Wilcoxon
   (ön-kayıtlı) + Hodges–Lehmann + tabakalı GA birlikte verilmeli.
10. **OffE'de birleşim kazancı yok** (set düzeyinde −0.2). "İki veri setinde iyileşme" iddiası yazılamaz.
11. **OffE k=2 kararsız hücre:** dört kolun ikisinde 2/5 çöküş. Hücre kararı yok, ama k-eğrisi figüründe en kötü seed ve çöküş sayısı
    gösterilmeli.
12. **Zaman penceresi karıştırıcısı** (§1b): olası değil, ama tek koşumla kapatılmadan §4'ün "gerçek etki" hükmü koşulludur.
13. **Kalibrasyon ödünleşimi kalıcı:** gövde emrecan kaldıkça ECE ≈ 0.21. Argmax'ı değiştirmeyen bir kalibrasyon adımı K4'te ayırt
    edilemez → K5 raporlama maddesi (tur-1 §4c-2 ile aynı).
