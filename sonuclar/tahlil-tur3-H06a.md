# K4 Tur-3 Tahlili — H06a (k-means seçim gömmesi mmpnet → emrecan; tek-model sistem) + İNCELE teşhisi + K4 kapanışı

*deney-tahlilci (mod 2 tur tahlili + mod 1b teşhis) · 2026-10-02 · yalnız CPU (≤2 thread, `CUDA_VISIBLE_DEVICES=""`, torch.cuda kapatılmış).
GPU'ya dokunulmadı (TTC baseline GPU'da koşuyor). Karar burada yeniden verilmez: `scripts/k4_karar.py` (sha c9088d96…) → **H06a İNCELE**
(`sonuclar/karar-H06a.md`: Δ_ana +1.74 puan vs H04, 31/50, p = 0.039; TUT koşulları sağlanıyor, ama 5-seed hücre tavanı İHLAL: OffE k=2
+0.114 > +0.10). Sözleşme M6 ve dongu-pipeline 4c gereği İNCELE'de TUT verilmez, teşhis turu açılır. Bu belge teşhisi yapar, kararın
çözümünü **kullanıcıya** seçenekler hâlinde sunar ve K4'ü kapatır.*

**Kapsam kilitleri.** Setler OffE + TSAT, bölmeler `val` / `val_fewshot`. **Test dosyası açılmadı. TTC okunmadı** (TTC baseline koşumlarının
hiçbir çıktısına bakılmadı). `runs/` altına yazılmadı. Kart, karar ve beklenti dosyaları değiştirilmedi. Günlüğe yazılmadı (§6 satırlar taslak).

**Tekrar üretim.**
- `OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/analiz_tur3_h06a.py` (≈16 sn; sha 81ec6768…).
  `analiz_tur2.kosum_satiri` ile aynı tanımlar (çöküş = valfs tahminlerinin > %90'ı tek sınıfta). Çıktılar `sonuclar/tur3_h06a_{kosum,eslesik,hucre}.csv`,
  `tur3_h06a_ozet.json`.
- `CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 env/.venv/Scripts/python.exe scripts/teshis_h06a_secim.py` (≈27 sn; sha 68a42ee2…).
  Bağımsız kod yolu: varyantın `sec_emrecan.py`'sini ve H02 `sec.kmeans_sec`'i çağırmaz. Çıktı `sonuclar/tur3_h06a_secim_teshis.json`.

---

## 1. İNCELE TEŞHİSİ

### 1a. Hata hipotezleri (M6'nın saydığı dört neden + kartın YÖN/TEŞHİS maddesinin saydığı seçim hataları)

| Hipotez | Ölçülebilir test | Sonuç | Hüküm |
|---|---|---|---|
| **Sızıntı: k-shot id'leri val/valfs ile kesişiyor** | 50 koşumun `kshot_ids.json`'ı ↔ `data/<set>/val.jsonl`, `val_fewshot.jsonl` id kümeleri | Kesişim val 0/50, valfs 0/50. 1,550 k-shot id'sinin tamamı train'de | Reddedildi |
| **Sızıntı: metin düzeyinde yakın-kopya** | Normalize metin (NFKC, küçük harf, @USER/URL ve noktalama silinmiş) k-shot ↔ val + valfs | 1,550 satırda 1 eşleşme (TSAT k=32 s0, `tsat-negative-1391` ↔ **tam val** `tsat-negative-0388`, valfs değil). H04'te de 1 eşleşme (farklı metin, farklı etiket). Karar metriği (valfs) etkilenmez | Reddedildi |
| **Seçim yalnız train havuzundan mı** | (T1) Havuzlar `setfit.data.create_samples(df_train, 10·k, seed)` ile bağımsız yeniden üretildi. (T4) Önbellek kapsamı | 50/50 seçim ⊂ havuz ⊂ train. Önbellek id'leri = 5 seed × k=32 havuz birleşimi (OffE 2,981 / TSAT 3,113), ⊂ train, ∩ val = ∩ valfs = 0. Test: train∩test = 0 (data_manifest V5); test dosyası açılmadı | Reddedildi |
| **Yanlış split / değerlendirme kümesi** | `preds_val.jsonl` bölme sayımı; valfs/val id kümesi ve sırası H04 ile | Bölme dışı satır 0; örnek sayıları doğru (OffE 3,174/200, TSAT 593/300); valfs ve val id+sıra 50/50 H04 ile aynı; valfs id kümesi = veri dosyası 50/50 | Reddedildi |
| **Metrik hesabı** | `metrics.json` ↔ `preds_val.jsonl` yeniden hesap (5 kol × 50 = 250 koşum); karışıklık matrisi; etiket alanı veri dosyasıyla; argmax ↔ tahmin; `.done` ↔ metrics | En büyük fark **0.0**; uyumsuz 0 / 0 / 0 / 0 | Reddedildi |
| **Sınıf etiketi karışması** | Seçim dosyasının `ids_sinif` etiketleri ↔ train etiketi; sınıf başına k | 50/50 doğru; 50/50 sınıf başına tam k | Reddedildi |
| **Yinelenen id** | k-shot içinde tekrar | 0/50 | Reddedildi |
| **Yanlış / bozuk önbellek** | (T2) Önbellek + sklearn KMeans(k, n_init=10, random_state=seed) + merkeze en yakın üye ile **bağımsız yeniden seçim**. (T3) 48 havuz metni (32'si seçilmiş) emrecan@7e10e2fb ile CPU'da **yeniden gömüldü** | T2: 50/50 dosya sınıf bazında id+sıra birebir. T3: yeniden gömme ↔ önbellek kosinüsü en az **0.9999998** (OffE, TSAT). İkili kosinüs yapısı r = 1.000. Aynı metinlerin mmpnet önbelleğiyle ikili-kosinüs korelasyonu 0.46 / 0.37 (farklı uzay; karışma yok). Normlar 1 ± 2e-7 | Reddedildi |
| **Yanlış dosya okundu** | Dosya sha256 = `_ozet.json` = `metrics.secim_sha256`; `secim_dosyasi` yolu; koşumun `kshot_ids.json` = dosya | 50/50 / 50/50 / 50/50 (sıra dahil) | Reddedildi |
| **Tek değişken bozulmuş** | `model_sha`, `param_sayisi`, `n_adim`, `n_cift`, `num_iterations`, `lr`, `batch_size`, `optim`, `amp`, `grad_ckpt`, `max_len`, `dondur_gomme`, `gpu_tasma` ↔ H04 | 50/50 aynı (emrecan 7e10e2fb, 110,617,344 param, 256, donuk, taşma 0). `config.ebeveyn` = eşleşik H04 koşumu 50/50 | Reddedildi |
| **Plasebo** (değişiklik devreye girmemiş) | valfs, tahmin vektörü ve k-shot H04 ile aynı mı | 0/50, 0/50, 0/50. H02 ile ortak id 199/1,550 = %12.84 (kart ≈ %12.8 ± 1) | Yok |
| **Sarmalayıcı H04 yolunu bozmuş** | Kontrol satırı `20261002-021611_kontrol_H06a_h02kshot_offe_k8_s0` (H02 seçim dosyalarıyla) ↔ `20261001-233048_H04_…_offe_k8_s0` | valfs 0.637060187518903 = aynı, val 0.6477489567532229 = aynı, **3,374 tahmin ve olasılık vektörü bit-bit aynı**, k-shot aynı | Reddedildi |
| **Seed bağlanmamış (R5)** | Hücre içi 5 seed farklı mı | 10/10 hücre | Reddedildi |
| **Ebeveyn (H04) hücresi bozuk / artefakt** | Determinizm testi (günlük 02:04, `tekrar_H04 offe k2 s3`) | valfs, val ve preds bit-bit yeniden üretildi → H04'ün çöküşü **gerçek ve deterministik**, CPU-yükü artefaktı değil | Ebeveyn hücresi gerçek ama **çöküş içeriyor** (aşağıda §1b) |

**Kurulum, sızıntı, split, metrik ve seçim hatası bulunmadı.** Şefin aşama-2 mekanik sayımı (8/8) dosya düzeyinde ve bağımsız kod yoluyla 50/50'ye genişletildi.

### 1b. Mekanizma — +0.114'ün kaynağı

**OffE k=2, seed düzeyi (valfs makro-F1; parantez içinde valfs tahmin-OFF; ★ = çöküş, tahminlerin > %90'ı OFF):**

| seed | kök EB | H01 | H02 | **H04 (ebeveyn)** | **H06a** | d = H06a − H04 | H06a − H02 | ortak id H06a∩H04 |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.574 | 0.493 | 0.520 | 0.519 (0.54) | **0.612** (0.415) | +0.093 | +0.092 | 1/4 |
| 1 | 0.427 | 0.585 | 0.612 | 0.620 (0.53) | 0.609 (0.625) | −0.011 | −0.004 | 1/4 |
| 2 | 0.573 | 0.527 | 0.547 | **0.368 ★ (0.965)** | **0.623** (0.36) | **+0.254** | +0.076 | 0/4 |
| 3 | *0.353 ★* | 0.579 | 0.639 | **0.384 ★ (0.925)** | 0.475 (0.865) | +0.091 | −0.164 | 1/4 |
| 4 | *0.420 ★* | 0.605 | 0.619 | 0.491 (0.795) | **0.633** (0.425) | +0.142 | +0.014 | 1/4 |
| **hücre** | 0.470 ± 0.099 | 0.558 ± 0.046 | **0.588 ± 0.051** | **0.476 ± 0.103** | **0.590 ± 0.065** | **+0.114** | **+0.003** | |

**Ayrıştırma (tanımlayıcı, nedensel değil):**

| Ölçü | Değer |
|---|---|
| Hücre farkı +0.114'e H04'ün iki çöküş seed'inin (s2, s3) katkısı | **+0.069 (%61)**. Diğer üç seed'in katkısı +0.045 |
| Çöküşsüz üç seed'de (s0, s1, s4) hücre farkı | +0.075. Bunun da büyük kısmı s4'ten (+0.142). s4 tur-2'nin "kötü üçlüsü": H04 tahmin-OFF 0.795, NOT F1 0.34 |
| Karşı-olgusal 1: H04'ün çöken seed'leri H04'ün çöküşsüz seed ortalamasıyla (0.543) değiştirilirse | Hücre farkı **+0.047** (tavan +0.10'un yarısı) |
| Karşı-olgusal 2: H04'ün çöken seed'leri aynı seed'deki H02 değeriyle değiştirilirse | Hücre farkı **+0.027** |
| H06a hücresi, aynı hücrede çöküşsüz kollara göre | **H02 +0.003 · H01 +0.033** · kök EB +0.121 · H04 +0.114 |
| Aynı hücrede tarihsel emsal (karar dosyaları) | H02 vs kök EB **+0.118** (kartın tavanı 0.14, OK). H01 vs kök EB +0.088. Kök EB de bu hücrede 2/5 çöktü. **Çöken bir ebeveyne karşı bu hücrede +0.11–0.12 iki kez görüldü** |
| Tam val (ikincil), aynı hücre | +0.146 (valfs ile aynı yön; valfs örnekleme artefaktı değil) |
| H06a'nın kendi çöküşleri (50 koşum) | **0** (H04: 2, OffE k=2 s2/s3) |
| OffE k=2 hücre tahmin-OFF | H04 0.751 → H06a **0.538** (dengeli valfs'te doğru oran 0.50). val ECE 0.317 → 0.108 |

**Okuma.** Tavanı aşan hücrede H06a "görülmemiş kadar iyi" bir düzeye çıkmıyor. Sağlıklı iki kolun (H02 0.588, H01 0.558) düzeyine
**dönüyor**. Fark büyük görünüyor, çünkü ebeveyn hücresi iki gerçek OFF-çöküşüyle 0.476'ya inmişti (tahlil-tur2 §4). Bu çöküşlerin
mekanizması tur-2'de ölçülmüştü: mmpnet uzayında tipik seçilen 2+2 örnek, emrecan uzayında OFF'a yatkın bir başlangıç kuruyor (eğitim
öncesi geometri vekili ↔ tahmin-OFF ρ = 0.82). H06a seçimi gövdenin kendi uzayına taşıyor ve bu eşleşmezliği kaldırıyor. **Bu onarım,
H06a koşumlarından önce sha'lı vekil ön-kaydında öngörülmüştü** (`onkayit-vekil-tur3.md` sha cbbf3708…, §3: "H04'ün s2 çöküşü
yinelenmez, vekil 0.846 → 0.567"; §3 sonuçları). Tavanın kendisi de kart yazılırken H04 sonuçları görülmeden (kart §başlık: "H04'ün
hiçbir sonucuna bakılmadı") ve dolayısıyla **sağlıklı bir ebeveyn hücresi varsayılarak** konmuştu.

**Teşhis cümlesi:** **İNCELE sebebi bulunan bir hata DEĞİLDİR.** Hücre tavanı aşımı, ebeveyn H04'ün aynı hücredeki iki gerçek ve
deterministik OFF-çöküşünün (ve s4'teki yarı-çöküşün) H06a'da yinelenmemesinden kaynaklanıyor. H06a'nın bu hücredeki değeri sağlıklı
kolların düzeyinde (H02'ye göre +0.003). Sızıntı, split, metrik, seçim ve önbellek hipotezlerinin hepsi ölçümle reddedildi. **Eşik
değişmez; İHLAL kayıtta kalır.** İNCELE'nin TUT'a çevrilip çevrilmeyeceği teşhisin değil, protokol yorumunun konusudur (§4).

---

## 2. Tavan dışında kartın TUT koşulları ve Δ kırılımları

### 2a. TUT koşulları (kart: 50/50 ve Δ_ana > 0 ve p < 0.05 ve İNCELE/KIRMIZI değil)

| Koşul | Durum |
|---|---|
| 50/50 eşleştirilmiş üçlü | ✓ |
| Δ_ana > 0 | ✓ +1.74 puan (bağımsız yeniden hesap karar dosyasıyla aynı: 0.6061 − 0.5887) |
| p < 0.05 (tek yönlü Wilcoxon, kart) | ✓ p = 0.0394 (W = 820, 31/50) |
| Δ_ana İNCELE eşiği (+5.0) | ✓ yok |
| SOTA tavanı (OffE < 0.80, TSAT < 0.70) | ✓ (en yüksek hücre OffE k=32 0.758) |
| Hücre tavanı (+0.10) | ✗ OffE k=2 +0.114 → **İNCELE** (§1: hata değil) |

### 2b. Δ dilimleri (H06a − H04, valfs makro-F1, puan)

Kötü-5 = tahlil-tur2 §6'daki H04 üçlüleri: OffE k2 s2/s3/s4, k4 s2/s4.

| Dilim | n | Δ | medyan | HL | +/− | p tek yönlü (greater) | p iki yönlü | GA95 (bootstrap) |
|---|---|---|---|---|---|---|---|---|
| **Tümü (kart)** | 50 | **+1.74** | +1.35 | +1.46 | 31/19 | **0.039** | 0.079 | [+0.01, +3.56] |
| **Kötü-5 hariç** | 45 | **+0.76** | +1.03 | +0.90 | 27/18 | **0.154** | 0.31 | [−0.82, +2.26] |
| Yalnız iki çöküş üçlüsü hariç | 48 | +1.09 | +1.19 | +1.15 | 29/19 | 0.085 | 0.17 | [−0.41, +2.58] |
| İNCELE hücresi (OffE k=2) hariç | 45 | +0.66 | +1.03 | +0.83 | 27/18 | 0.156 | 0.31 | [−0.85, +2.12] |
| Yalnız kötü-5 | 5 | +10.57 | — | — | 4/1 | — | — | d: +25.4, +9.1, +14.2, +4.2, −0.2 |
| Kötü-5'in Δ_ana'ya katkısı | — | **+1.06 / 1.74** | | | | | | |
| OffE | 25 | +3.66 | +3.55 | +3.54 | 17/8 | 0.007 | 0.015 | [+0.91, +6.66] |
| OffE, kötü-5 hariç | 20 | +1.94 | +2.66 | +2.20 | 13/7 | 0.057 | 0.11 | [−0.50, +4.37] |
| **TSAT** (kötü üçlü yok) | 25 | **−0.19** | +0.60 | −0.06 | 14/11 | 0.53 | 0.96 | [−2.05, +1.67] |
| k ≤ 4 | 20 | +4.42 | +3.77 | +4.25 | 14/6 | 0.012 | 0.024 | [+1.22, +7.81] |
| k = 8 | 10 | −0.55 | −1.08 | −0.70 | 5/5 | 0.62 | 0.85 | [−4.0, +2.95] |
| k ≥ 16 | 20 | +0.21 | +0.92 | +0.49 | 12/8 | 0.35 | 0.70 | [−1.57, +2.00] |
| Tam val (ikincil, karara girmez) | 50 | +0.84 | +0.38 | +0.31 | 25/25 | 0.35 | 0.71 | [−1.17, +3.09] |
| Tam val, kötü-5 hariç | 45 | −0.25 | −0.77 | −0.23 | 21/24 | 0.57 | 0.88 | [−1.98, +1.45] |
| Diğer kollara göre (aynı 50 üçlü) | | vs H02 **+3.63** (37/13, p=2e-4) · vs H01 **+3.91** (38/12) · vs kök EB **+7.71** (43/7) | | | | | | |

**Hücre bazında (n = 5, tanımlayıcı; iki yönlü Wilcoxon'un ulaşabileceği en küçük p 0.0625):**

| set | k | H04 | H06a | Δ | d (s0…s4) | d>0 | SE |
|---|---|---|---|---|---|---|---|
| offe | 2 | 0.476 | 0.590 | **+11.4** | +9.3, −1.1, +25.4, +9.1, +14.2 | 4/5 | 4.3 |
| offe | 4 | 0.555 | 0.566 | +1.0 | −11.7, +3.3, +4.2, +9.4, −0.2 | 3/5 | 3.5 |
| offe | 8 | 0.660 | 0.679 | +1.9 | +6.1, +9.3, −6.9, −2.8, +4.0 | 3/5 | 3.0 |
| offe | 16 | 0.680 | 0.705 | +2.6 | −1.7, +0.9, +2.0, +1.0, +10.5 | 4/5 | 2.1 |
| offe | 32 | 0.744 | 0.758 | +1.4 | +4.0, +4.0, −1.5, −3.0, +3.6 | 3/5 | 1.5 |
| tsat | 2 | 0.467 | 0.496 | +2.9 | +2.7, −4.4, −0.1, +8.9, +7.2 | 3/5 | 2.4 |
| tsat | 4 | 0.510 | 0.533 | +2.4 | +4.3, −4.6, +2.7, +7.7, +1.8 | 4/5 | 2.0 |
| **tsat** | **8** | 0.560 | 0.529 | **−3.0** | −9.9, +0.6, +1.4, −3.5, −3.8 | 2/5 | 2.0 |
| **tsat** | **16** | 0.626 | 0.580 | **−4.6** | −5.8, −1.9, −7.3, −0.4, −7.6 | **0/5** | 1.5 |
| tsat | 32 | 0.609 | 0.624 | +1.5 | +1.4, +1.6, +0.2, +3.1, +1.0 | 5/5 | 0.5 |

**TSAT k=8/16 negatif hücreleri.** k=16'da 5/5 seed negatif (−4.6 ± 1.5 SE; işaret testi tek başına p = 0.0625, iki yönlü). Çıktı
düzeyinde iz kartın ters risk (Z1) maddesiyle uyumlu: URL'li non-positive yanlış-positive oranı k=8'de 0.36 → **0.54**, k=16'da
0.21 → **0.39**. Positive tahmin payı k=8 0.36 → 0.43, k=16 0.31 → 0.35. Notr F1 k=16'da 0.46 → 0.38 (seed'lerin 3'ünde −13…−15
puan). Seçim bileşiminde emrecan uzayı positive temsilcileri daha çok URL'li tweetlerden seçiyor (TSAT positive URL payı 0.381 → 0.508,
17/5, p = 0.025). **Ancak seed düzeyinde bileşim farkı d'yi açıklamıyor:** k-shot positive URL payı farkı ↔ d Spearman ρ = **+0.31**
(p = 0.14, n = 25, beklenenin tersi işaret). Uzunluk farkı ↔ d ρ = +0.04. Hüküm: TSAT k=8/16 kaybı **gerçek bir ödünleşim adayı**
(5/5 tutarlı yön, k=16). Mekanizma yalnız çıktı düzeyinde gösterilebiliyor (URL'li FP artışı, notr kaybı). Bileşim düzeyinde
kanıtlanamadı. Arıza imzası değil: kontrol satırı bit-bit, TSAT k=32 5/5 pozitif, k≤4 pozitif.

**Okuma.** Kartın TUT koşulları (tavan hariç) sağlanıyor. Ama kazanç **dağılmış değil, yoğunlaşmış**: Δ_ana'nın +1.06 / 1.74'ü H04'ün beş
kötü üçlüsünden geliyor. Bu üçlüler hariç fark +0.76 puan (p = 0.15, GA 0'ı içeriyor). TSAT'ta fark yok (−0.19). Tam val'de fark yok
(+0.84, p = 0.35; kötü-5 hariç −0.25). Yani H06a'nın H04'e üstünlüğü ölçülen biçimiyle **"H04'ün küçük-k OffE kararsızlığının
giderilmesi"dir**. Genel bir düzey kazancı değildir. Hücre-içi seed korelasyonu H06a–H04 0.34. Kartın MDE'si (≈2.3–2.5) Δ'nın üstünde.
Anlamlılık, yoğunlaşmış büyük onarım farklarından geliyor.

---

## 3. Ön-kayıtlı öngörüler, ikincil metrikler, vekil K1/K2

### 3a. Kartın öngörüleri (Δ = H06a − H04; ikincil p'ler iki yönlü, düzeltmesiz, tanımlayıcı)

| # | Öngörü | Ölçülen | Hüküm |
|---|---|---|---|
| Ana | Δ ∈ [−2.0, +1.5], merkez −0.25 | +1.74 (GA95 +0.01…+3.56). Kötü-5 hariç +0.76 | **TUTMADI (bandın 0.24 puan üstünde).** Bandı aşan pay H04 çöküşlerinin onarımı. Kart bu onarımı türetmede saymamıştı ("taban onarımı H04'te zaten alınmış" varsayımı H04'ün k=2 kaybı görülmeden yazıldı) |
| (1) bileşim | OffE OFF ort. uzunluk ≥ 125 kar.; TSAT positive URL payı > 0.381; check-in < 0.209 | 139.3 (H04 117.5; 19/6, p=0.007) · 0.508 (p=0.025) · 0.151 | **TUTTU** (3/3) |
| (2) Z4 | OffE Q4 tahmin-OFF artar (Δ > 0) | Tam val Q4 0.520 → 0.541 (+2.1, 14/11, p=0.65); Q4−Q1 +8.4 (p=0.085) | **Yön tuttu, ayırt edilemiyor.** Uzun-OFF kısayolu güçlenme eğiliminde. Kanıt zayıf |
| (3) Z3 kapsama | k≤8 std oranı std(H06a)/std(H04) ortancası ≤ 1.0; > 1.25 → tez çöker; çöküş 0 | Ortanca **1.02** (OffE k2/k4/k8 0.63/2.34/0.54; TSAT k2/k4/k8 2.49/0.70/1.34). Çöküş **0** (H04 2) | **Std ölçütü TUTMADI, sınırda** (1.0 < 1.02 < 1.25: ne tez ne çöküş, "belirsiz" bölge). **Çöküş ölçütü TUTTU.** OffE k=2'deki oran H04'ün çöküş-şişmiş std'sinden geliyor. OffE k=4 ve TSAT k=2'de std 2.3–2.5 kat büyüdü. Kapsama/varyans tezi bu kartta desteklenmedi. Kazanç çöküş kaldırmadan geliyor |
| (4) OffE k=8 | Hücre ≥ H04 ve valfs tahmin-OFF < 0.40 olan seed ≤ 1 | 0.679 ≥ 0.660; < 0.40 seed **0** (H04 2) | **TUTTU.** Not: hücre tahmin-OFF 0.443 → 0.575. OFF eksik tahmini giderilirken OFF fazla tahmini geldi |
| (5) Z1 | TSAT URL'li non-positive FP \|Δ\| ≤ 5 puan | **+6.55** (14/10, p=0.14). URL'siz FP +2.39 (p=0.036). URL'li positive recall +5.8 (p=0.036) | **TUTMADI** (sınırı 1.55 puan aşıyor; k=8/16'da +18 puan). Kartın ters riski (Z1) çıktıya yansıdı |
| Diğer | Tam val | +0.84 (p=0.71) | Ayrım yok |
| Diğer | ECE (val / valfs) | 0.209 → 0.198 (−1.05, p=0.72) / −0.62 | Değişmedi. emrecan gövdesinin kalibrasyon bedeli sürüyor: H02 0.136'ya göre **+6.3** (38/12, p=1e-5), H01 0.251'e göre −5.2. OffE k=2'de 0.317 → 0.108, çöküş kalkınca |
| Diğer | TSAT notr F1 (val / valfs) | 0.383 → 0.364 (−1.9, p=0.17) / −2.0 (p=0.22) | Ayrım yok. k=16'da −8.4 |
| Diğer | OffE @USER farkı | 0.064 → 0.033 (−3.1, p=0.29) | Ayrım yok |
| Diğer | Süre / bellek | eğitim 60.6 → 62.7 s (+%3.5, p=0.077) · GPU tepe +2.8 MB | Pratikte aynı. Süre notu: 02:05–02:45 arası H05a teşhis sondası CPU'da koştu, H06a'nın ilk koşumları etkilenmiş olabilir |
| Diğer | `n_adim`/`n_cift`/param | 50/50 H04 ile aynı; 110,617,344 | **TUTTU** |
| 2×(2−1) okuma | seçim uzayı × gövde | H02 (mmpnet, mmpnet) 0.5697 · H04 (mmpnet, emrecan) 0.5887 · **H06a (emrecan, emrecan) 0.6061** · (emrecan seçim, mmpnet gövde) koşulmadı | Tanımlayıcı: seçim ile gövde aynı uzayda olunca en yüksek. Δ'nın çoğu OffE k≤4'ten |

### 3b. Vekil ön-kaydı (`onkayit-vekil-tur3.md`, sha cbbf3708…) — H06a

| Kural | Öngörü | Ölçülen (OffE valfs) | Hüküm |
|---|---|---|---|
| **K1** (k=2, birincil) | 0–1 çöküş, yalnız s3'te olabilir (vekil 0.713). s0/s1/s2/s4'te çöküş K1'i yanlışlar | **0 çöküş.** Baskın pay: s0 0.585, s1 0.625, s2 0.64, **s3 0.865**, s4 0.575 | **TUTTU.** Tek "riskli" koşum (s3) çöküş eşiğine en çok yaklaşan koşum oldu (0.865), diğerleri ≤ 0.64. H04'ün s2 çöküşü öngörüldüğü gibi yinelenmedi (vekil 0.846 → 0.567; tahmin-OFF 0.965 → 0.36) |
| **K2** (k=2, birincil) | s0↓ s2↓ s4↓ (s1, s3 belirsiz); hücre ↓ (H04 0.751) | s0 0.54→0.415 ↓ · s2 0.965→0.36 ↓ · s4 0.795→0.425 ↓; hücre 0.751 → **0.538 ↓** | **TUTTU** (3/3 seed, hücre yönü doğru) |
| **K2** (k=4, ikincil) | s0↓, s2↑ (vekil 0.873, kalibrasyon dışı); s1/s3/s4 ve hücre belirsiz | s0 0.305→0.255 ↓ · **s2 0.26→0.74 ↑**; hücre 0.539→0.575 (puanlanmaz, \|hücre Δvekil\| = 0.005 < 0.05) | **Seed yönleri 2/2 TUTTU**, hücre belirsiz. s2'de kalibrasyon dışı vekil (0.873) OFF fazla tahminini doğru öngördü, çöküş olmadı |
| Kalibrasyon | — | H06a vekil ↔ gözlenen tahmin-OFF, OffE k≤4: Spearman **ρ = 0.85** (p = 0.0016, n = 10). k=2 yalnız: ρ = 0.50 (n = 5) | Tur-2 (ρ 0.82) ve H05a (ρ 0.79) ile aynı düzey. Üçüncü bağımsız doğrulama |
| Ana metriğe çeviri (bilgi) | H04 çöküşlerinden en az biri yinelenmez → Δ_ana kötü üçlülerin onarımından pay alır (üst sınır ≈ +1.7 puan) | İki çöküş de yinelenmedi. Kötü-5 katkısı **+1.06 puan** | Yön tuttu. Büyüklük öngörülen üst sınırın içinde |

**Vekilin tur-3 bilançosu (H05a + H06a):** K1 iki kartta da yanlışlanmadı. "Riskli" sınıftaki iki koşum (H05a s2 0.82, H06a s3 0.865)
kendi kollarında en yüksek baskın paya ulaştı, ikisi de çökmedi. Tur-2'deki %50 taban oranı tur-3'te 0/2. Okuma "eşik gerekli ama
yeterli değil" olarak kalıyor. K2 k=2 iki kartta tuttu, K2 k=4 hücre düzeyinde bir kez tutmadı (H05a), bir kez puanlanamadı (H06a).

---

## 4. İNCELE çözümü için seçenekler — KARAR KULLANICIDA (sabah)

Protokol boşluğu: kart "TUT: … İNCELE/KIRMIZI değil" diyor. İNCELE ayrı bir sonuç olarak tanımlı, ama **teşhis temiz çıkarsa ne olacağı
kartta, konu.md'de ve sözleşmede (M6, dongu 4c) yazılı değil.** M6 İNCELE'nin amacını "sızıntı, yanlış split, metrik hesabı, rakibin
bozulmuş olması" denetimi olarak tanımlıyor. Teşhis bu dördünü reddetti ve aşımı dördüncü kategorinin bir benzerine bağladı:
karşılaştırılan ebeveyn hücresi gerçek çöküşler içeriyor. Hangi seçenek seçilirse seçilsin **eşik (+0.10) değişmez, İHLAL kayıtta kalır.**

### (a) İNCELE kalır → H04 nihai ebeveyn (protokolün harfi)

- **K4 sonucu:** tur-3'te TUT yok. Durma sayacı 1 (ek 3a). K4 bütçe kuralıyla kapanır. Nihai sistem **H04** (seçim mmpnet@4328cf26 uzayında,
  sınıflandırma emrecan@7e10e2fb; iki model).
- **K5 sonuçları:** TTC doğrulaması H04 ile. TTC train havuzları için **mmpnet** gömmeleri ve H02 seçim kodunun TTC'ye genişletilmesi
  gerekir (H02 `sec.py` yalnız offe/tsat tanıyor; yeni bir kopya, H02 dosyaları değişmez). Bilinen risk: H04'ün k=2 çöküş eğilimi TTC'de
  (6 sınıf, k=2 → 12 örnek) görünebilir. Bu raporlanır, düzeltilmez. H06a, H04 kartında önceden planlanmış **ablasyon (a)** (seçim uzayı)
  olarak zaten koşulmuş sayılır. K5 ablasyon bütçesi H02-(c) ve H01-(a)'ya kalır (bütçe yoksa yalnız raporlama).
- **Makalede dürüst raporlama:** ana tablo H04. Ablasyon/bileşen tablosunda H06a satırı: "seçimi gövdenin uzayına taşımak Δ +1.74 puan
  (p = 0.039; H04'ün çöküş üçlüleri hariç +0.76, p = 0.15), çöküş 2 → 0; ön-kayıtlı hücre tavanı (+0.10) OffE k=2'de aşıldı (+0.114). Teşhis
  hata bulmadı (aşım ebeveynin iki deterministik çöküşünden). Protokol, teşhis sonrası yükseltme kuralı içermediğinden kart TUT almadı ve
  nihai sistem değişmedi." Sınırlılık: "Nihai sistemin bilinen bir küçük-k kararsızlığı var. Bunu gideren varyant ölçüldü ama protokol
  gereği seçilmedi."
- **Artı:** önceden yazılı kurala sıfır yorumla uyum; hakem için en temiz. **Eksi:** bilinen bir kusuru ve bilinen düzeltmesini taşıyan sistem
  TTC ve teste gider. Nihai sistem iki model ister.

### (b) Teşhis temiz → H06a "TUT-eşdeğeri" (tarihli ek ile) → nihai sistem H06a

- **Gerekli ek (kullanıcı imzalı, tarihli; günlüğe ve konu.md'ye "TARİHLİ EK" olarak, ön-kayıt bloğu değişmeden):** "H06a için İNCELE
  (hücre tavanı) teşhisi, M6'nın saydığı nedenlerin hiçbirinde hata bulmadı. Aşım, ebeveynin aynı hücredeki belgelenmiş ve deterministik
  çöküşüyle açıklandı (tahlil-tur3-H06a §1). Bu kartın öteki TUT koşulları sağlandığından kart TUT-eşdeğeri sayılır. Eşik değişmedi. Bu ek
  yalnız H06a'ya uygulanır ve sonuç görüldükten sonra yazılmıştır." **TTC baseline çıktıları okunmadan ve K5 TTC seçim dosyaları
  üretilmeden önce** yazılmalı (TTC sonucunun seçimi etkilemediğinin kanıtı).
- **K4 sonucu:** tur-3 artışı = +1.74 ≥ 1.0 → durma sayacı 0 (K5'e geçiş yine bütçe kuralıyla, sonuç değişmez). Nihai sistem **H06a**:
  tek model (seçim ve sınıflandırma emrecan@7e10e2fb).
- **K5 sonuçları:** TTC seçimi için yalnız **emrecan** gömmeleri gerekir (`sec_emrecan.py`'nin TTC'ye genişletilmiş kopyası). H04'ün mmpnet
  borcu kalkar. H04, H06a'nın seçim-uzayı ablasyonu olarak durur (koşulmuş).
- **Makalede dürüst raporlama:** Yöntem/Sınırlılık'ta açık beyan: "Ön-kayıtlı hücre tavanı aşıldı. Teşhis sonrası kartın TUT sayılması,
  sonuç görüldükten sonra verilmiş bir protokol yorumudur (tarih)." Δ iki biçimde yazılır: tümü +1.74 (p = 0.039) ve H04 kötü üçlüleri
  hariç +0.76 (p = 0.15). Cümle: "H06a'nın H04'e üstünlüğü H04'ün küçük-k OffE çöküşlerinin giderilmesinden gelir. Kalan 45 üçlüde ayrım
  yoktur. TSAT'ta fark yoktur (−0.19). TSAT k=16'da 5/5 seed negatiftir (−4.6) ve URL'li yanlış-positive artar (Z1 öngörüsü tutmadı)."
  Hafifletici kanıt da yazılır: onarım, H06a koşumlarından önce sha'lı vekil ön-kaydında öngörülmüştü (K1/K2 tuttu). Tetikleyen hücre
  sağlıklı kolların düzeyinde (H02 +0.003).
- **Artı:** kararlı (0/50 çöküş), daha sade (tek model) ve kök baseline'a karşı daha büyük farklı (+7.71 vs +5.97 puan) sistem K5'e girer.
  **Eksi:** sonuç görüldükten sonra verilmiş bir yorum ("çatallanan yollar" eleştirisine açık). H06a'nın H04'e üstünlüğü kırılgan
  (yoğunlaşmış, MDE altı).

### (c) Diğer biçimler (değerlendirildi)

| Seçenek | Değerlendirme |
|---|---|
| (c1) İNCELE'yi tetikleyen hücre dışarıda bırakılarak kartın TUT kuralı yeniden uygulanır | Δ +0.66, p = 0.156 → TUT değil → pratikte (a) ile aynı sonuç. Ama bu kural da sonradan yazılmış olur. **Karar kuralı olarak değil, her iki seçenekte duyarlılık analizi olarak** raporlanmalı (§2b'de hazır) |
| (c2) Ek seed / ek koşumla H04–H06a ayrımını keskinleştirmek | M9 ("biraz daha deneyelim yok") ve K4 bütçesi tükendi → **önerilmez** |
| (c3) İki adayı da TTC'ye taşımak | Ön-kayıt madde 3: "bir tane … ikinci aday … yoktur" → **protokol ihlali, yapılamaz** |
| (c4) Nihai seçimi TTC baseline veya test sonucuna göre yapmak | M4 / D1 / ön-kayıt madde 2 → **yasak** |

### Tahlilci önerisi (karar değil)

**Zayıf tercih (b), şu koşullarla:** (i) ek yukarıdaki biçimde ve TTC çıktılarına bakılmadan yazılır, (ii) makalede "post-hoc protokol
yorumu" beyanı ve kötü-5 hariç duyarlılık birlikte verilir, (iii) TSAT k=16 / Z1 ödünleşimi ana metinde yer alır. Gerekçe: İNCELE bir arıza
alarmıdır, ceza değil. Alarm amacına uygun çalıştı ve hata bulmadı. Tetikleyen hücre "görülmemiş kadar iyi" değil, sağlıklı kolların
düzeyinde. Onarım koşumdan önce sha'lı bir ön-kayıtla öngörülmüştü. Bu da yorumu sonradan uydurulmuş bir rasyonalizasyondan ayırıyor.
TTC ve test için kök baseline'a karşılaştırmada iki aday da güçlü. Aralarındaki fark esas olarak kararlılık ve sadelikte, ikisi de H06a lehine.
**(a) da tamamen meşrudur.** Bilgi kaybı yoktur, çünkü H06a her iki durumda ablasyon/bileşen satırı olarak makaleye girer. Kullanıcı ön-kaydın
harfine sıfır yorumla bağlı kalmayı öncelikli sayarsa (a) seçilmeli. Kararı belirleyen soru şudur: "Protokolün boşluğunu teşhis ışığında
doldurmak mı, boşluğu en tutucu biçimde kapatmak mı?"

---

## 5. Tur-3 kapanışı ve K4 kapanış özeti

### 5a. Tur tablosu (ana metrik `valfs_macro_f1`, 2 set × 5 k × 5 seed; karar dosyalarından)

| Tur | Kart | Ebeveyn → varyant | Ana metrik | Δ vs ebeveyn (puan) | p (tek yönlü) | +/− | Karar | Tek cümle |
|---|---|---|---|---|---|---|---|---|
| 0 | kök | — | 0.5290 (EB SetFit-mmpnet) | — | — | — | baseline | |
| 1 | H01 | EB → emrecan gövdesi | 0.5670 | +3.80 | 3.2e-4 | 38/12 | **TUT** | Türkçe NLI-STS gövdesi Z1'i söktü; ECE +5.1 |
| 1 | H02 | EB → k-means seçim (mmpnet) | 0.5697 | +4.08 | 1.7e-4 | 35/15 | **TUT** | Kötü seed'leri onarıyor |
| 1 | H03 | EB → belirteç silme | 0.5255 | −0.35 | 0.73 | 24/26 | ÖLDÜR | Kısayol söküldü, gerçek önsel de gitti |
| 2 | H04 | H02 → emrecan gövdesi | 0.5887 | +1.89 | 1.7e-3 | 37/13 | **TUT** (ödünleşimli) | Alt-toplamsal; OffE k=2'de 2 çöküş |
| 3 | H05a | H04 → e5 gövdesi | 0.5282 | −6.05 | 1.0 | 4/46 | ÖLDÜR | e5 anizotropisi; kurulum hatası yok |
| 3 | H06a | H04 → seçim emrecan uzayında | 0.6061 | +1.74 | 0.039 | 31/19 | **İNCELE** (hücre tavanı) → teşhis: hata yok; çözüm kullanıcıda | Onarım = H04 çöküşleri; kötü-5 hariç +0.76 (p=0.15) |
| — | H05b, H06b | Dal-Ö | — | — | — | — | KAPANDI — dal seçilmedi | |

### 5b. Durma sayacı (ek 3a) ve bütçe

- Tur-1 artışı +4.08 → sayaç 0. Tur-2 +1.89 → sayaç 0. **Tur-3: TUT yok → artış 0 → sayaç 1** (seçenek (a)). Seçenek (b) seçilirse tur-3
  artışı +1.74 → sayaç 0. İki durumda da durma kuralı tetiklenmez. **K5'e geçiş bütçe kuralıyla (M10)**: K4 payı tükendi.
- Bütçe (günlük 03:40): harcanan ≈ **17.0 / 32 sa**. TTC baseline (koşuyor) ≈ 8.7 → ≈ 25.7. K5 TTC doğrulaması (kazanan, TTC val, 25 koşum)
  ≈ 6 → ≈ **31.7**. Pay ≈ 0.3 sa. Bu teşhis GPU kullanmadı (CPU ≈ 1 dk).
- **Bütçe açığı uyarısı (kullanıcı kararı gerekir):** sayaçta **test değerlendirmesi kalemi yok.** Koşumlar model kaydetmiyor, `rakip_kos.py`
  Türkçe testi kilitli tutuyor. Ön-kayıt madde 4'ün istediği "rakipler ve kazanan, üç sette, aynı k × seed ızgarasında test" yeniden eğitim
  demek. Kaba ölçek mevcut ızgara sürelerinden: OffE/TSAT rakipler ≈ 2.4 + kazanan ≈ 1.3 + TTC rakipler ≈ 8.7 + TTC kazanan ≈ 6 ≈ **18 sa**.
  Bu 32 sa'yi aşar. Seçenekler (bütçe artırımı, test ızgarasının daraltılması, ya da K5 TTC-val koşumunda test tahminlerinin mühürlü
  üretilmesi) **protokol/bütçe kararıdır**. Yeniden eğitim deterministik olduğu için (02:04 testi) test koşumları val metriklerini bit-bit
  yeniden üretmeli. Bu, test koşumlarının kendi kontrol satırı olur.

### 5c. K5'e girecek aday(lar)

**Tek aday** (ön-kayıt madde 3): seçenek (a) → **H04**, seçenek (b) → **H06a**. Karşılaştırma kolu her iki durumda kök ebeveyn
`baseline_setfit_mmpnet_ttc` (aynı k ve seed'ler). Bu karşılaştırma K4'ün birikimli değişikliklerini (gövde + seçim) birlikte sınar.

### 5d. K5 iş listesi (sıralı)

1. **İNCELE çözüm kararı (kullanıcı)** ve gerekiyorsa tarihli ek. **TTC baseline çıktıları okunmadan önce** verilir. Nihai konfigürasyon
   dondurulur: sarmalayıcı ve seçim kodu sha'ları, gövde pini, seçim gömmesi pini, max_len 256, num_iterations 20.
2. **TTC seçim dosyaları** (CPU, koşumdan önce): TTC train'den `create_samples(df, 10·k, seed)` havuzları (sınıf başına train 404–472 ≥ 320,
   k=32 havuzu sığar), nihai uzayda gömme ((b): emrecan, (a): mmpnet), 50 → 25 seçim dosyası (1 set × 5 k × 5 seed). **İki bağımsız kod
   yoluyla 25/25 birebir** (bu tahlilin `teshis_h06a_secim.py` yöntemi). Kapsam denetimi: seçim ⊂ havuz ⊂ train, ∩ val = 0. CPU yükü notu:
   TTC baseline GPU'da koşarken CPU gömmesi → baseline `egitim_sure_sn` şişebilir, günlüğe düşülür.
3. **TTC doğrulama ön-kaydı** zaten konu.md "ÖN-KAYIT — Eleme Protokolü" madde 3'te: TTC `val` (= val_fewshot, 340), k ∈ {2,4,8,16,32} × 5 seed,
   **bir kez**. Kural: TTC val makro-F1 (beş k ortalaması) farkı > 0 **ve** 25 (k, seed) çifti üzerinden tek yönlü Wilcoxon p < 0.05 → "3. sette
   genelleşti", aksi hâlde "genelleşmedi". Sonuç ne olursa olsun makaleye girer, kazanan değişmez. Eklenecek (koşumdan önce): kuyruk
   beklenti dosyası (aralık alt sınırı: 6 sınıfta sabit tahmincinin makro-F1'i; üst sınır: TTC tam-veri literatür değeri, `literatur-cipa.md`'den
   künyeli; plasebo yakalayıcı: metrik ≠ baseline; `kshot_gecerli` = 1; gpu_tasma = 0) ve bir duman/kontrol satırı.
4. **Ablasyonlar (D5-3):** bileşen tablosu ek koşumsuz hazır: 2×2 (EB, H01, H02, H04) + H06a (seçim uzayı) + H05a (gövde e5) + H03.
   Kartın K5 ablasyonları H02-(c) (küme-içi rastgele; OffE k=2 "tipiklik mi kapsama mı" sorusunu ayırır) ve H01-(a) (ham BERTurk) için **bütçe
   yok** (pay ≈ 0.3 sa). Bütçe artırımı olmadan yalnız "planlandı, koşulmadı" diye sınırlılığa yazılır.
5. **Test kilidi (tek sefer, TTC doğrulamasından SONRA):** üç Türkçe setin `test`'i, rakipler + kazanan, aynı ızgara. §5b bütçe açığı önce
   çözülmeli. Test sonucuna göre hiçbir seçim, ayar veya kapsam değişikliği yapılmaz (madde 4). Validation → test düşüşü raporlanır (D2).
6. **K5 karar taslağı** (deney-tahlilci mod 3): eşleştirilmiş test + bootstrap GA, Hodges–Lehmann, A/B/C çıkış kanıt tablosu, D5 kanıt
   paketi kontrolü.

---

## 6. Arıza tablosu ve başarısız denemeler — satır taslakları (günlüğe şef ekler; bu belge günlüğe yazmadı)

**Arıza / beklenti ihlali kayıtları:**

| Tarih | Belirti | Hipotez | Teşhis yöntemi | Kök neden | Düzeltme | Etkilenen koşumlar (geçersiz sayılan) |
|---|---|---|---|---|---|---|
| 2026-10-02 | k4-t3-H06a aşama-2 (02:25) ve a3 aşama-3 (03:35) kapıları İHLAL + `k4_karar.py` İNCELE: OffE k=2 5-seed hücre farkı H06a − H04 **+0.114 > +0.10** | sızıntı (k-shot ∩ val/valfs; metin yakın-kopya) · yanlış split · metrik hesabı · sınıf etiketi karışması · yinelenen id · yanlış önbellek · yanlış dosya · plasebo · sarmalayıcı · seed · ebeveyn hücresi artefaktı | id kesişimi (0/50) · normalize metin eşleşmesi (1/1,550, tam val, valfs değil) · bölme sayımı ve id/sıra = H04 (50/50) · 250 koşum metrik yeniden hesap (fark 0.0) · bağımsız havuz+KMeans yeniden seçimi (50/50 birebir) · 48 metnin CPU'da yeniden gömülmesi (kos ≥ 0.9999998) · sha üçlüsü 50/50 · kontrol satırı 3,374 tahmin bit-bit · determinizm testi (02:04) | **Arıza yok.** Aşım, ebeveyn H04'ün aynı hücredeki iki gerçek, deterministik OFF-çöküşünün (s2, s3; + s4 yarı-çöküş) H06a'da yinelenmemesinden. H06a hücresi 0.590 = H02 düzeyi (+0.003). Çöken seed'ler nötrlenince fark +0.03…+0.05. Onarım vekil ön-kaydında (cbbf3708…) öngörülmüştü | Yok. Eşik değişmez. Kart İNCELE'de kalır, TUT-eşdeğeri sayılıp sayılmayacağı **kullanıcı kararı** (tahlil-tur3-H06a §4) | yok |

**Başarısız denemeler / bileşen tablosu — seçenek (a) seçilirse:**

| Tur | Kart | Ne denendi (tek değişken) | Ön-kayıtlı beklenti | Ölçülen | Karar | Neden (mekanizma) | Kanıt |
|---|---|---|---|---|---|---|---|
| 3 | H06a (TUT verilmedi; İNCELE) | k-means k-shot seçimini mmpnet yerine sınıflandıran gövdenin (emrecan) ön-eğitimli uzayında yapmak; tek-model sistem (ebeveyn H04) | Δ −2.0…+1.5 (merkez −0.25); std oranı ≤ 1.0; çöküş 0; Z1 \|Δ\| ≤ 5 | Δ **+1.74** (p=0.039, 31/50), kötü-5 hariç +0.76 (p=0.15); OffE +3.66, TSAT −0.19; çöküş 2→0; std oranı 1.02; Z1 +6.55; TSAT k=16 −4.6 (0/5); hücre tavanı OffE k=2 +0.114 > +0.10 → İNCELE → teşhis: hata yok | İNCELE (protokol gereği TUT değil) | Seçim ve gövde aynı uzayda olunca k=2'de OFF'a yatkın başlangıç kalkıyor (vekil ön-kaydı K1/K2 tuttu, ρ = 0.85). Genel düzey kazancı yok. Emrecan-uzayı positive temsilcileri URL'li tweetlere kayıyor → TSAT orta k'da URL'li FP artışı | `karar-H06a.md`; `tahlil-tur3-H06a.md`; `tur3_h06a_*.csv/json` |

**Seçenek (b) seçilirse** aynı satır "Başarısız denemeler" yerine bileşen tablosuna "TUT-eşdeğeri (tarihli ek)" kararıyla girer. Ayrıca
H04 satırına alt bulgu notu düşülür: "H04'ün OffE k=2 çöküşleri seçim/gövde uzay eşleşmezliğinden. Seçim gövde uzayına taşınınca giderildi (H06a)".
Her iki seçenekte de **TSAT k=16 / Z1 ödünleşimi** "alt bulgu" satırı olarak yazılır: "Emrecan uzayında seçim TSAT orta k'da (8–16) URL'li
yanlış-positive'i artırdı (k=16 0.21 → 0.39) ve notr F1'i düşürdü. Bileşim ↔ seed etkisi ilişkisi kanıtlanamadı (ρ = +0.31)."

**Kısa "öğrenilen" cümlesi (kart Sonuç / günlük):**
> "Seçimi sınıflandıran gövdenin uzayına taşımak H04'ün küçük-k OffE çöküşlerini kaldırdı (2 → 0; ön-kayıtlı vekil bunu öngörmüştü). Ama
> bunun dışında düzey kazancı getirmedi (kötü-5 hariç +0.76, p = 0.15). Hücre tavanı aşımı bir hata değil, çöken ebeveyne karşı ölçümün
> sonucudur. TSAT orta k'da URL kısayolu kısmen geri geldi."

---

## 7. S/D/I özeti ve kırmızı bayraklar

- **S (uygulama doğru mu):** temiz (§1a, 14 hipotez).
- **D (davranış makul mü):** evet. Kazanç mekanizmayla öngörülen hücrede ve seed'lerde. TSAT k=32 5/5 pozitif, OffE k≥16 tutarlı. Kayıp yalnız
  TSAT k=8/16'da ve çıktı düzeyinde Z1 izi var. Çöküş 0.
- **I (iddia dürüst mü):** "H06a > H04" yalnız "küçük-k OffE kararlılığı" kapsamında yazılabilir. "Genel iyileşme" ve "iki sette iyileşme"
  yazılamaz (TSAT −0.19). ECE iyileşmesi iddiası yok (H02'ye göre +6.3 bedel sürüyor). Δ_ana GA'sı alt uçta 0'a dayanıyor (+0.01).

| Bayrak | Durum |
|---|---|
| Hücre tavanı / görülmemiş-iyi | **1 açıldı** (OffE k=2 +0.114). Teşhis: hata yok. Kart İNCELE'de, çözüm kullanıcıda → **açık (karar bekliyor, arıza değil)** |
| Bit-bit aynı (plasebo) | Yok (0/50) |
| n yetersiz | Yok (50/50) |
| İkincil bedel | **Ödünleşim notu 1:** TSAT k=16 −4.6 (0/5), Z1 URL'li FP +6.55 (öngörü (5) tutmadı). Süre/bellek bedeli yok. ECE değişmedi |
| Beklentinin tersi + açıklanamayan | Yok (Δ bandın 0.24 puan üstünde, mekanizma ölçüldü) |
| Doygun benchmark gürültüsü | Değil, ama kötü-5 hariç fark gürültü içinde (+0.76, p = 0.15) |

**Kırmızı bayrak: 1 açıldı (İNCELE/hücre tavanı) — teşhisle hata bulunmadı; protokol çözümü kullanıcıda. Ödünleşim notu: 1.**
