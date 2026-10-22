# H06a-K5S — H06a'nın (seçim ve eğitim aynı emrecan uzayında) keşifsel test değerlendirmesi

> **K5 SONRASI KEŞİFSEL — ANA SİSTEMİ DEĞİŞTİRMEZ.** Ana sistem `H04_setfit_emrecan_h02sec`'tir ve bu kartın sonucu ne çıkarsa
> çıksın öyle kalır (konu.md TARİHLİ EK 2026-10-22, E2). Test kümesine bakılarak seçim yapılamaz (ön-kayıt madde 4; sözleşme M4/D1).

*Ön-kayıt tarihi: 2026-10-22 (saat: bu dosyanın mtime'ı esastır; M1 denetimi: mtime < ilk `k5s-*H06a*` koşumu). Kart koşumdan ÖNCE
yazıldı, üst tablo sonradan değiştirilmez; düzeltme = H06a-K5Sb. Kullanıcı onayı: tarihli ek 2026-10-22 ("a"), E2 maddesi.
Split, metrik ve veri seti değişmez, yeni model indirilmez. Bu nedenle "KULLANICI ONAYI GEREKİR (protokol/veri)" işareti YOK.*

**Görülme durumu (dürüst beyan).**
- H04'ün ve rakiplerin (SetFit-mmpnet, FT-BERTurk) test sonuçları ekip tarafından görülmüştür. **H06a için hiçbir test sonucu yoktur.**
  H06a TTC'de hiç koşulmadı: `k5-ttc-H06a` KAPANDI, TTC val değeri de yok.
- Bu kartın yazarı (hipotez-tasarımcısı) okunması istenen `hipotezler/H04.md`'nin "Sonuç" bölümünü okudu. Orada şu H04 test özetleri var:
  set başına 5k ortalaması, kök'e karşı fark, sarı bayraklar S1–S4 (S3: "OffE test k=2 −5.5, 2 çöküş").
- `sonuclar/karar.md`'nin yalnız §0'ı (ön-denetimler: sayım, `val_bitbit`) okundu. Test tabloları (§1–§4) okunmadı.
- **Beklentiler yalnız val sayılarından türetildi:** valfs ve tam-val; kaynakları `karar-H06a.md` ve `tahlil-tur3-H06a.md`.
- **Kirlenme notu:** OffE k=2 beklentisi, H04 çöküşlerinin deterministik olduğu bilgisine dayanıyor. Bu bilgi val'deki determinizm
  testinden geliyor (günlük 02:04). Görülmüş S3 bilgisi bu beklentiyle aynı yönde. Bu nedenle **OffE k=2 özel analizi doğrulayıcı
  kanıt sayılmaz**, yalnız tanımlayıcı raporlanır.

| Alan | İçerik |
|---|---|
| Ebeveyn varyant | **Karşılaştırma kolu:** `H04_setfit_emrecan_h02sec`. Test koşumları: OffE+TSAT kuyruğu `k5-test-offe-tsat-H04` (50), TTC kuyruğu `k5-test-ttc-H04` (25). İkisi de `sonuclar/karar.md` (sha `935bcd4c…`) künyesinde, 75/75 `val_bitbit=1`. **Bu kartın kendi val referansı:** H06a'nın K4 val koşumları (50; tam liste `sonuclar/karar-H06a.md`; ilki `20261002-021727_H06a_setfit_emrecan_emsec_offe_k2_s0`, sonuncusu `20261002-033247_H06a_setfit_emrecan_emsec_tsat_k32_s4`). Tanımlayıcı ikinci kol: kök rakip `baseline_setfit_mmpnet` (OffE/TSAT/TTC test koşumları aynı künyede) |
| Değişen tek şey | **Eğitimde hiçbir şey değişmez.** H06a konfigürasyonu K4'te dondurulduğu biçimiyle kullanılır: gövde ve seçim uzayı emrecan@7e10e2fb, seçim dosyaları `varyantlar/H06a_emrecan_emsec/kshot/`, num_iterations 20, max_len 256. Bu konfigürasyon **test kipinde** yeniden eğitilir ve değerlendirmeye `test` bölmesi eklenir. TTC'de konfigürasyon aynıdır. Fark yalnız setin TTC-3600 olması. Seçim dosyaları önceden üretilmiş `varyantlar/K5_H06a_ttc/kshot/` dosyalarıdır (25 dosya + `_ozet.json`; yalnız train; hiçbir koşumda kullanılmadı). H04 ile H06a arasındaki tek fark K4'teki gibidir: k-means'in koştuğu gömme uzayı (mmpnet → emrecan) |
| Mekanizma (neden işlesin?) | Val'de ölçülen tablo (`tahlil-tur3-H06a.md` §1b, §2b): seçimi gövdenin uzayına taşımak, H04'ün OffE k=2'deki deterministik OFF-çöküşlerini kaldırdı (2 → 0). Bunu sha'lı vekil ön-kaydı (cbbf3708…, ρ = 0.85) öngörmüştü. Çöküşler bir **model özelliğidir** (aynı eğitim, aynı seed, bit-bit tekrar) ve bu yüzden test kümesine taşınması beklenir. Kötü-5 dışında düzey kazancı yok: +0.76, p = 0.154; tam-val'de −0.25. TSAT orta k'da (8/16) URL kısayolu kısmen geri geldi (URL'li yanlış-positive k=16'da 0.21 → 0.39). Test, val'den bağımsız ikinci bir örneklemdir. Doğal önselli tam test makro-F1'i yapı olarak **tam-val'e** benzer. Bu yüzden beklentinin birincil çıpası valfs değil **tam-val**'dir |
| Kaynak | İç kanıt: `sonuclar/karar-H06a.md` (valfs hücre tablosu, tam-val Δ sütunu), `sonuclar/tahlil-tur3-H06a.md` §1b (OffE k=2 seed tablosu, tam-val +0.146), §2b (dilimler: kötü-5 hariç +0.76 / p 0.154; tam-val +0.84 / kötü-5 hariç −0.25), §3a (Z1, OffE k=8 OFF fazla tahmini 0.443 → 0.575). Determinizm testi: günlük 2026-10-02 02:04. Dış çıpa: Pecher ve ark., arXiv:2402.03038 (seçim stratejileri arasındaki farklar ortalamada küçük, ≈ +0.5). Bu çıpa, val'deki +1.74'ün teste küçülerek taşınacağı varsayımının dayanağıdır. Eleştiri: `makale_workspace/setfit-turkce-govde-secim/paper/eleştiri.txt` §B |
| Ana metrik + yön | **Test makro-F1** (tam test bölmesi, doğal önsel), yön `max`. Ana sistemin test tablosuyla aynı metrik (`metrics_test.json`). Split: **test**. Bu, K5 sonrası keşifsel bir istisnadır: ana sistem için test kilidi açıldı ve kullanıldı (2026-10-03). Bu kart yalnız tanımlayıcı/keşifsel sayı üretir ve hiçbir seçim yapmaz. TTC'de aynı koşum TTC `val` değerini de üretir; o değer de raporlanır |
| Beklenen etki (yön + büyüklük) | **P1 (birincil, OffE+TSAT, 50 üçlü; Δ = H06a − H04, test makro-F1):** **−1.5 ile +2.5 puan, merkez +0.6.** Türetme: (a) tam-val Δ +0.84; (b) val tahmininin SE'si ≈ 0.9 (GA [+0.01, +3.56]); (c) seçim stratejisi önseli ≈ 0 ± 1 (Pecher) ile küçültme: 0.84 × 1/(1 + 0.81) ≈ +0.5. Çöküş onarımı (deterministik) korunur → merkez +0.6. Tek yönlü Wilcoxon p < 0.05 olasılığı ≈ 0.25. **Set düzeyi:** OffE (25) −0.5…+4.5, merkez +2.0 (tam-val hücreleri ort. +2.3). TSAT (25) −2.5…+1.5, merkez −0.6 (tam-val hücreleri ort. −0.6). **Hücreler (yön öngörüleri):** OffE k=2 Δ ∈ [+6, +18] puan, merkez +12 (tam-val +14.6; çöküş onarımı). **OffE k=8 Δ < 0**, aralık [−7, +1]: valfs'te +1.9 ama tam-val'de −4.3, çünkü OFF fazla tahmini doğal önselde cezalanır. **TSAT k=16 Δ < 0**, aralık [−6, 0], en az 3/5 seed negatif (valfs −4.6 0/5, tam-val −3.6). **Kötü-5 hariç (45 üçlü; dilim val'de tanımlı: OffE k2 s2/s3/s4, k4 s2/s4):** −1.8…+1.2, merkez −0.3, p ≥ 0.05 beklenir. **TTC (25 test):** H06a için TTC val bilgisi yok. TTC dengeli (6 sınıf) ve tavana yakın (H04 TTC val 0.900). Çöküş mekanizması OffE'ye özgü bir azınlık-sınıf baskınlığıydı → **−2.0…+2.0, merkez 0**. Yön öngörüsü: k=2 hücresinde H06a ≥ H04. **TTC val (aynı koşumlar):** kök SetFit-mmpnet'e karşı ön-kayıt madde 3 kuralı tanımlayıcı uygulanır. Beklenti "genelleşti": Δ_5k +1.5…+4.0 (H04 +2.82; H06a ≈ H04 beklenir) |
| Literatürde görülmemiş kadar iyi eşiği | **P1 Δ > +5.0 puan → İNCELE** (K4 kartındaki eşik; val'deki en büyük seçim etkisinin ≈ 1.2 katı). **Hücre tavanı (test, 5 seed ortalaması):** OffE k=2 için **+0.20**, diğer 14 hücre için **+0.10** → İNCELE. OffE k=2'nin ayrı eşiği H06a K4 dersinden gelir: ebeveyn hücresinde belgelenmiş deterministik çöküş var ve tam-val farkı zaten +0.146. Eşik bu bilinen yapıyla önceden ayarlandı, sonradan gevşetilmedi. **SOTA tavanı:** OffE ≥ 0.80 / TSAT ≥ 0.70 hücre ortalaması → KIRMIZI. TTC'de mutlak tavan yok (K3 TTC 0.92 çıpası uygunsuz bulunmuştu). Onun yerine TTC hücresinde H06a − H04 > +0.10 → İNCELE. İNCELE/KIRMIZI durumunda teşhis yapılır (sızıntı, split, metrik, seçim dosyası) ve sonuç yine raporlanır |
| Bütçe | OffE+TSAT test kipi: 50 koşum × ≈ 40 sn (kullanıcı ölçümü; yerel ızgara ortalamasıyla üst sınır ≈ 90 sn) ≈ **0.55 sa (üst 1.25)**. TTC test kipi: 25 koşum × ≈ 9 dk ≈ **3.75 sa (üst ≈ 6)**. Duman ve kontrol: OffE için ayrı kontrol satırı gerekmez, çünkü 50 koşumun her biri kendi bit-bit kontrolüdür. TTC kontrol satırı ≈ 3 dk. **Toplam ≈ 4.4 sa (üst ≈ 7.3); tavan 7.5 sa.** Aşamalar: (1) OffE+TSAT (bit-bit kapısı) → (2) TTC kontrol → (3) TTC 25. **Donanım:** OffE/TSAT koşumları, K4 val koşumlarının koşulduğu yerel GTX 1650 + `env/.venv` (torch cu121) üzerinde koşulmalı. Başka bir GPU'da (Colab L4) bit-bit üretim beklenemez. TTC de yerelde koşulur (H04 TTC test koşumlarıyla aynı donanım) |
| Öldürme kuralı (kill) | Bu kart TUT/ÖLDÜR kararı **vermez** (seçim yok). Yalnız mekanik durdurma vardır ve hepsi betikle denetlenir. **(D1) Bit-bit:** OffE/TSAT'ta her test koşumunun `valfs_macro_f1` ve `val_macro_f1` değeri, aynı (set, k, seed) H06a K4 val koşumuyla Python `==` eşit olmalı (`metrics_test.json` `val_bitbit=1`). Eşit değilse kuyruk durur, kullanıcıya bildirilir, o koşumun test değeri geçersiz sayılır ve teşhis edilir (tarihli ek 2026-10-02 kuralı). **(D2) Seçim dosyası:** OffE/TSAT'ta `secim_sha256` K4 koşumunun `secim_sha256`'sına eşit olmalı (50/50). TTC'de sha `K5_H06a_ttc/kshot/_ozet.json`'a eşit olmalı ve `scripts/teshis_h06a_secim.py` yöntemiyle bağımsız yeniden seçim 25/25 birebir tutmalı. Uyuşmazlık → koşumdan önce DUR. **(D3) TTC kontrol satırı:** sarmalayıcının `--secim ilk_k` + mmpnet kipi, `baseline_setfit_mmpnet_ttc_k2_s0`'ın val'ini **ve** test tahmin vektörünü bit-bit üretmeli. Karşılaştırmayı betik `==` ile yapar, test değeri insan tarafından okunmaz. Farklıysa DUR. **(D4)** `gpu_tasma` > 0 → DUR. **(D5) Bütçe:** E2 kümülatif > 7.5 sa → DUR. Eksik hücreler "koşulmadı" diye raporlanır, yerlerine ikame yapılmaz. Öngörülerin tutmaması hiçbir şeyi durdurmaz |
| Yan etkiler / izlenecek ikincil metrikler | (Tanımlayıcı, düzeltmesiz, iki yönlü.) Test ECE (15 kutu): yön öngörüsü \|Δ\| ≤ 2 puan (val −1.05). OffE testte tahmin-OFF oranı (doğal önsel 0.203): H06a < H04 (çöküş onarımı), ama k=8'de H06a > H04 (OFF fazla tahmini). TSAT testte URL'li non-positive yanlış-positive: H06a > H04 (val Z1 +6.55; öngörü (5) val'de tutmamıştı). TSAT notr F1: \|Δ\| ≤ 3. Seçilen OFF örneklerinin ortalama uzunluğu (bileşim val'le aynı dosya, bilgi amaçlı). Eğitim süresi ve bellek H04 ile aynı ölçekte olmalı. **Çöküş sayısı:** test tahminlerinin > %90'ı tek sınıfsa çöküş sayılır. H06a OffE k=2'de ≤ 1 (yalnız s3 riskli; val'de tahmin-OFF payı 0.865) |
| Ablasyon planı | Ek koşum yok. Tanımlayıcı **2×(2−1) okuma testte de verilir:** H04 (mmpnet seçim, emrecan gövde) ↔ H06a (emrecan, emrecan). H02 testte koşulmadığı için (mmpnet, mmpnet) hücresi yalnız val'den gelir. Bu bir sınırlılıktır |

## Raporlama planı (önceden sabit; sonuç ne çıkarsa çıksın hepsi raporlanır, ek dilim eklenmez)

1. **Ana analiz (P1):** OffE+TSAT 50 eşleştirilmiş (set, k, seed) üçlüsü; d_i = test_macro_f1(H06a) − test_macro_f1(H04).
   - Δ_5k: 2 set × 5 k eşit ağırlıklı ortalama, ort(d_i) ile aynı.
   - Wilcoxon: `scipy.stats.wilcoxon(d, alternative="greater", zero_method="wilcox")`. Yön val'de önceden belli olduğu için tek yönlü; iki yönlü p de verilir.
   - Hücre-tabakalı bootstrap %95 GA: 10.000 tekrar, `numpy.random.default_rng(0)`.
   - Hodges–Lehmann medyanı ve +/− sayımı.
2. **Set düzeyi:** OffE (25), TSAT (25), TTC (25) için ayrı ayrı Δ, iki yönlü Wilcoxon ve üç test üzerinden Holm düzeltmesi (tanımlayıcı).
3. **Hücre tablosu:** 15 hücre (3 set × 5 k), n = 5. Sütunlar: H04, H06a, Δ, seed d'leri, d>0 sayısı ve aynı hücrenin val Δ'sı (valfs ve tam-val). Hücre kararı yoktur.
4. **OffE k=2 özel analizi** (tanımlayıcı; kirlenme notu yukarıda):
   - Seed tablosu: kök, H04 ve H06a için test makro-F1, test tahmin-OFF payı ve çöküş bayrağı. Val'deki karşılıkları da yan yana verilir.
   - "Kötü-5 hariç" dilimi (45 üçlü) için Δ ve tek yönlü Wilcoxon. Dilim val'de tanımlıdır ve testte yeniden tanımlanmaz.
5. **Yakın-kopya duyarlılığı** (tarihli ek 2026-10-02 21:06, madde (i)–(ii); yeniden koşum yok, preds dosyalarından):
   - TTC'de H06a − H04, yakın kopyalar çıkarılmış test alt kümesinde (302 belge) ve val alt kümesinde (303 belge) aynı istatistiklerle hesaplanır.
   - Aynı hesap OffE (3.504) ve TSAT (577) test alt kümelerinde de yapılır.
   - Yön öngörüsü: TTC'de \|Δ_YK-hariç − Δ_tam\| ≤ 1.0 puan. Gerekçe: iki sistemin gövdesi aynı, yakın kopyalar ikisine eşit yarar.
   - Alt küme tanımı `scripts/teshis_k3_ttc_tavan.py` (sha cea36158…) ve `k5_test_yk_kshot.py` ile aynıdır.
6. **Val → test tutarlılığı:**
   - 10 OffE/TSAT hücresinde tam-val Δ ile test Δ arasındaki Spearman ρ hesaplanır. Öngörü: ρ ≥ 0.5.
   - TTC'de val Δ ile test Δ yan yana verilir.
7. **TTC val (aynı koşumların val çıktısı):**
   - Ön-kayıt madde 3 kuralı, H06a ile `baseline_setfit_mmpnet_ttc` arasında **tanımlayıcı** olarak uygulanır: Δ_5k > 0 ve tek yönlü Wilcoxon p < 0.05 ise "genelleşti". Bu bir K5 kararı değildir.
   - H06a − H04 TTC val farkı da verilir.
8. **Kök rakibe karşı konum:** H06a ile `baseline_setfit_mmpnet` arasında, ana tablodaki karşılaştırmayla aynı biçimde (3 set, Holm) tanımlayıcı karşılaştırma yapılır. Ana tablodaki H04 satırı **değiştirilmez**.
9. **Sonuç cümlesi eşlemesi** (önceden sabit). P1 için iki yönlü p ve işarete göre:
   - p < 0.05 ve Δ > 0: "Keşifsel testte H06a, H04'ten yüksek çıktı (Δ, GA). Ön-kayıt gereği ana sistem değişmedi."
   - p < 0.05 ve Δ < 0: "Keşifsel testte H06a, H04'ün altında kaldı (Δ, GA)."
   - Diğer durumlar: "Testte H04 ile H06a ayırt edilemedi (Δ, GA, p)."
   - Her durumda ayrı bir cümle eklenir: OffE k=2 kararlılık bulgusu (çöküş sayıları) ve TSAT k=16 ödünleşimi.

## Makaledeki yeri

- **Tartışma**'da bir alt bölüm açılır: "H06a'yı neden ana yöntem yapmadık". İçeriği:
  - Ön-kayıtlı hücre tavanı, İNCELE kararı ve teşhis bulgusu (hata yok). Kullanıcı kararı 2026-10-02 07:40.
  - Bu kartın keşifsel test tablosu (P1, set düzeyi, hücre tablosu, OffE k=2).
  - Çerçeve cümlesi: "Seçimi test sonucuna göre değiştirmek, test kümesini seçim kümesine çevirirdi."
- Tablo, "K5 sonrası, koşumdan önce yazılmış keşifsel ek deney" etiketiyle Tartışma'ya ya da eke konur. **Ana tablo ve tez değişmez.**
- Sonuç H06a lehine çıksa bile H06a ana yöntem yapılmaz. Bu durum "tek-model mimari, gelecekte ön-kayıtla sınanacak aday" diye yazılır.

## Beklenti dosyası taslağı (`kuyruk/k5s-test-H06a-offe-tsat.beklenti.json`, `kuyruk/k5s-test-H06a-ttc.beklenti.json`)

- `sonlu`, `farkli_seedler_farkli`, `min_kosum` n=5 (yalnız aşama 3).
- **OffE/TSAT:** `val_bitbit` [1, 1] (50/50), `secim_sha_K4_ayni` [1, 1], `test_n` OffE 3.528 / TSAT 593.
- **TTC:** `test_n` 340, `val_n` 340, `secim_sha_ozet_ayni` [1, 1].
- `ikincil_aralik`: `param_sayisi` [1.10e8, 1.12e8], `max_len` [256, 256], `gpu_tasma` [0, 0].
- **Tavan kuralları** (H06a − H04, hücre: OffE k=2 +0.20, diğerleri +0.10) **yalnız 5 seed'lik hücrede** değerlendirilir. Kısmi-seed parça kapısında tavan hesaplanmaz. Hesaplanırsa İHLAL **uyarı** sayılır ve kuyruğu durdurmaz. Gerekçe: H01, H02 ve H06a'daki kısmi-seed tavan artefaktları; H06a kuyruğu aşama 2'de bu yüzden bölünmüştü.

## Uygulama notu (kısa; kod deney-yürütücüye aittir)

- Yeni klasör `varyantlar/K5S_H06a_test/`. İçindeki sarmalayıcılar şunların türevidir:
  - OffE/TSAT: `varyantlar/H06a_emrecan_emsec/varyant_kos.py`
  - TTC: `varyantlar/K5_H06a_ttc/varyant_kos.py`
  - Test kipi deseni: `varyantlar/K5_H04_ttc_test/varyant_kos.py`
  - Ortak fonksiyonlar: `_ortak/t3_ortak.py`
  - `rakip_kos.py` test kipi: 0f7b5bee
- H06a, K5_H06a_ttc ve H04 dosyaları ile `rakip/` ve `scripts/rakip_kos.py` **değiştirilmez**.
- OffE/TSAT'ta `config.varyant` K4 adıyla aynıdır (`H06a_setfit_emrecan_emsec_<set>_k<k>`). Böylece bit-bit eşleştirmesi tam ad eşleşmesiyle yapılır. TTC'de ad `H06a_setfit_emrecan_emsec_ttc_k<k>`'dir.
- Analiz betiği `scripts/k5_test_tablo.py` deseniyle yazılır (yeni dosya, örneğin `scripts/k5s_h06a_test.py`). Çıktısı `sonuclar/k5s-H06a-test.md`'dir. Betik önce §0'daki gibi ön-denetimleri (D1–D5) yapar, biri başarısızsa rc=2 ile DUR.

## Sonuç (koşumdan SONRA doldurulur — kart üstü değiştirilmez)
- Koşumlar:
- Ölçülen:
- Etiket (bölüm 9'daki eşlemeyle):
- Öğrenilen:
