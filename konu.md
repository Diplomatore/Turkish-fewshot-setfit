# Konu Kartı — 1.8 · Türkçe Az-Örnekli Metin Sınıflandırma: Çok Dilli Encoder’larla SetFit Baseline’ı

*Kaynak: konu-katalogu.json (yz5), oluşturulma: 2026-09-30*

| Alan | Değer |
|---|---|
| Kategori | 01 — Doğal Dil İşleme & LLM |
| Konu kodu / id | 1.8 / nlp-8 |
| İngilizce başlık | Few-Shot Text Classification for Turkish: A SetFit Baseline with Multilingual Encoders |
| Zorluk | 1 · orkestra uyumu: Çok yüksek |
| Süre tahmini | 1 hafta |
| Yayın hedefi | Ulusal bildiri (Türkçe) veya uluslararası workshop — dersin en pratik seçeneği |

## Veri seti
- **Ad:** Türkçe duygu/hakaret/haber sınıflandırma setleri
- **Detay:** turkish_product_reviews ve benzerleri HF’te · öğrenciyle birlikte seçilir
- **URL:** https://huggingface.co/datasets/fthbrmnby/turkish_product_reviews

## Rakip (otoriter yöntem / baseline)
- **Ad:** Çok dilli SetFit checkpoint vs Türkçe BERT ince ayarı
- **Kod / protokol:** setfit çok dilli destek (resmi) + BERTurk karşılaştırması
- **Literatürdeki sonuç (replikasyon çıpası):** Türkçe için sistematik az-örnekli baseline literatürde zayıf — yerel avantaj

## Hedef ve metrik
- **Hedef:** Sınıf başına 2/4/8/16/32 örnek eğrisinde net sıralama
- **Ana metrik:** Accuracy + F1 (çok seed)

## Katalogdaki iyileştirme stratejisi (manipülasyon adayları — ön-kayıt için ham liste)
1. Ajan Türkçe veri setini indirir, çok dilli SetFit baseline’ını koşar
2. Encoder kıyası: çok dilli vs Türkçe-özel (BERTurk embeddings)
3. Türkçe’ye uygun augmentation + morfolojik önişleme
4. Örnek sayısı eğrisi: 2/4/8/16/32
5. Katkı: Türkçe az-örnekli için referans tablo

## Donanım / sistem
- **GPU:** 8GB / CPU · dakikalar/deney
- **Sistem:** Ubuntu 22.04 · setfit + sentence-transformers (sürüm pinle)

## Kullanıcı notları / kısıtlar (elle doldur)
- **Hesaplama hedefi:** (A) bu makine, GPU — GTX 1650 4 GB, sürücü 555.97, Windows 11, RAM 15.9 GB
  (`env/ortam-yerel.md`). Ortam: `env/.venv` (uv, Python 3.11) + torch cu121. Kaynak: kullanıcı kararı 2026-09-30.
- **Veri setleri (kullanıcı seçimi):** (1) Türkçe haber kategorisi (TTC-3600 veya eşdeğeri), (2) Türkçe tweet
  duygu (3 sınıf: pozitif/negatif/nötr), (3) OffensEval-TR 2020 saldırgan dil. Katalogdaki
  `turkish_product_reviews` SEÇİLMEDİ. Kesin HF kimliği, lisans ve split K2'de doğrulanır.
- **Bütçe:** tur üst sınırı **8** · toplam hesaplama **20 saat** · seed **5** (az-örnekli rejim; her k için
  örnek alt kümesi seed'e bağlı yeniden çekilir) · k ∈ {2, 4, 8, 16, 32} sınıf başına.
- **Durma kuralı:** ardışık 2 turda ana metrik (makro-F1, doğrulama, 3 set ortalaması) artışı < 1,0 puan → K5.
  Bütçe (8 tur veya 20 saat) dolarsa döngü kapanır; kullanıcı uzatmazsa K5.
- **Kapsam dışı:** tam veri (full-data) SOTA iddiası; LLM sıfır-atış karşılaştırması (bu konu 1.9'dur);
  ürün yorumu seti. Yazım araçları (tectonic, PyMuPDF) K6'da kurulacak (kullanıcı kararı).

## K1.5 sonrası kullanıcı kararları (2026-09-30) — kaynak: `notlar/literatur-cipa.md`
- **Haber:** TTC-3600 (UCI, CC BY 4.0, DOI 10.24432/C5P32W; ham metin github.com/denopas/TTC-3600). 6 sınıf × 600.
  Resmî split yok → sabit seed'li stratified %80/10/10, split dosyası kaydedilir.
- **Tweet duygu:** TSATweets (github sercankulcu; ~6.000; P/Nötr/Neg). Lisans belirtilmemiş → makalede
  "lisans belirtilmemiş, araştırma amaçlı" diye beyan. Sabit seed'li stratified bölme.
- **Saldırgan dil:** OffensEval-TR 2020 (`coltekin/offenseval2020_tr`, CC-BY-2.0; zip doğrudan). Resmî train/test.
- **Replikasyon kapısı A + B:** (A) SetFit, SST-5 k=8, paraphrase-mpnet-base-v2, accuracy, lit [0.436, 0.444], tol 0.03;
  (B) BERTurk tam-veri OffensEval-TR, makro-F1, lit [0.814, 0.823], tol 0.01, 3 seed.
- **Validation:** her set için sabit val alt kümesi (sınıf başına ~100; küçük setlerde mevcut val bölmesinden);
  hiperparametre araması YOK, yalnız hipotez TUT/ÖLDÜR kararı. Makalede "true few-shot değildir" beyanı (Perez ve ark. 2021).
- **Pin:** setfit==1.2.0 (v1.2.0, 6cb5556), transformers<5, sentence-transformers[train]<6, huggingface_hub<1, datasets<5.
  Makale protokolü için `num_iterations=20` açık verilir; tüm gövdelerde max_seq_length eşitlenip raporlanır.

## Bütçe revizyonu (kullanıcı kararı, 2026-10-01) — ELEME PROTOKOLÜ
- Toplam hesaplama bütçesi **20 → 32 saat**. Tur üst sınırı 8, seed 5 (değişmedi).
- Gerekçe (şef hesabı, `rakip/KURULUM.md` ölçümleri): K3 ≈16 sa (duman 1,0 + kapı A 0,4 + baseline 2,4 + kapı B 3,5 tipik + TTC 8,7);
  SetFit varyantının tam ızgara turu ≈7 sa (TTC payı ≈5,9) → 8 tur 20 saate sığmıyordu.
- **K4 seçim setleri:** yalnız OffensEval-TR + TSATweets (tüm k, 5 seed; tur ≈1,2 sa). TTC-3600 K4'te KULLANILMAZ.
- **K5:** kazanan varyant TTC-3600'da bir kez doğrulanır (≈6 sa). Makalede "seçim 2 sette, doğrulama 3. sette (seçimden bağımsız)" beyanı.
- **Durma kuralı (güncel):** ardışık 2 turda ana metrik artışı < 1,0 puan → K5 (ana metrik tanımı: aşağıdaki ÖN-KAYIT madde 1).
## ÖN-KAYIT — Eleme Protokolü (yazıldı 2026-10-01T02:55, kullanıcı talebiyle; bu blok sonradan DEĞİŞTİRİLMEZ)

**Görülme durumu (yazım anında, dürüst beyan):** TTC-3600'da 0 koşum var (hiçbir TTC sonucu görülmedi).
Hiçbir hipotez kartı yok, hiçbir K4 sonucu yok. OffensEval-TR ve TSATweets baseline'larından 26 val koşumunun
sonucu (duman, ön-uçuş, ilk tam koşumlar) izleme olaylarında şef tarafından GÖRÜLDÜ; bu setler seçim setidir,
dolayısıyla bu görülme protokolü etkilemez. Hiçbir sette test metriği hesaplanmadı (kapı A/A2 İngilizce resmî test hariç).

1. **Seçim setleri (K4):** OffensEval-TR 2020 ve TSATweets. Her varyant: k ∈ {2,4,8,16,32} × 5 seed (0–4).
   TUT/ÖLDÜR kararı, ana metrik ve durma kuralı YALNIZ bu iki setin `val_fewshot` bölmesinden hesaplanır.
   Ana metrik: `valfs_macro_f1`, iki set ve beş k üzerinden eşit ağırlıklı ortalama. Eşleştirilmiş test,
   (set, k, seed) üçlüleri üzerinden ebeveyne karşı yapılır.
2. **Doğrulama seti:** TTC-3600. K4 boyunca TTC'de hiçbir varyant koşulmaz ve TTC sonucu hiçbir seçimi etkilemez.
   TTC'de yalnız rakipler (`baseline_setfit_mmpnet_ttc_k*`, `baseline_ft_berturk_ttc_k*`) K3'te koşulur.
3. **TTC doğrulaması VAL üzerindedir, test üzerinde DEĞİL.** K5'te K4'ün kazanan varyantı (bir tane; K4 sonunda
   dondurulan tam konfigürasyon) TTC `val` bölmesinde (= `val_fewshot`, 340 örnek, K2 kararı) k ∈ {2,4,8,16,32} ×
   5 seed ile **bir kez** koşulur. Tekrar, ayar, ikinci aday veya "bir daha deneme" yoktur.
   - Karşılaştırma: kazananın kök ebeveyni olan aynı yöntemli baseline (SetFit varyantıysa `baseline_setfit_mmpnet_ttc`,
     FT varyantıysa `baseline_ft_berturk_ttc`), aynı k ve seed'lerde.
   - Önceden belirlenmiş karar kuralı: TTC val makro-F1 (beş k ortalaması) farkı > 0 **ve** (k, seed) çiftleri
     üzerinden tek yönlü Wilcoxon işaretli sıra testi p < 0,05 → "3. sette genelleşti". Aksi hâlde "genelleşmedi"
     olarak raporlanır. Sonuç ne olursa olsun makaleye girer; kazanan değiştirilmez.
4. **Test kilidi:** Üç Türkçe setin `test` bölmesi K5'te, TTC val doğrulamasından SONRA, tek seferde açılır. Rakipler
   ve kazanan varyant (aynı k × seed ızgarası) testte **bir kez** değerlendirilir; bu sayılar makalenin ana tablosudur.
   Test sonucuna göre hiçbir seçim, ayar veya kapsam değişikliği yapılmaz.
5. **Makale beyanı:** "Varyant seçimi iki sette (OffensEval-TR, TSATweets) doğrulama kümesi üzerinde yapıldı; üçüncü
   set (TTC-3600) seçimden bağımsız doğrulama için ayrıldı; test kümeleri en sonda bir kez değerlendirildi.
   Doğrulama kümesi k-shot eğitim kümesinden büyüktür; bu 'true few-shot' değildir (Perez ve ark. 2021)."

**Bütçe değişikliği (kullanıcı kararı, 2026-10-01):** toplam 20 → **32 saat**; tur üst sınırı 8, seed 5 değişmedi.
Gerekçe: K3 ≈16 sa (duman/ölçüm 1,0 + kapı A 0,4 + OffE/TSAT baseline 2,4 + kapı B 3,5 tipik + TTC baseline 8,7;
`rakip/KURULUM.md` ölçümleri). 20 saatlik bütçede K4'e ≈4 sa kalıyordu; bir SetFit varyantının üç sette tam ızgara
turu ≈7 sa (TTC payı ≈5,9) → tek tur bile sığmıyordu. Eleme protokolüyle tur ≈1,2 sa → 8 tur ≈9,6 sa + K5 TTC
doğrulaması ≈6 sa → toplam ≈32 sa. Reddedilen seçenekler: TTC'yi küçültmek (k=32 çıkar / kapı B tek seed; TTC
doğrulaması için yer kalmıyordu), ~60 sa bütçe, TTC max_len 128 (belgelerin %87'si 128 token'ı aşıyor; max_len
eşitliğini bozar).

## TARİHLİ EK — 2026-10-01 (kullanıcı kararı; K4 tur-1 öncesi, hiçbir K4 koşumu yokken)
Ön-kayıt bloğu değiştirilmedi; aşağıdaki iki madde onu **netleştirir/sınırlar**.
- **(3a) Durma kuralı netleştirmesi:** "ana metrik artışı", turda **TUT kararı almış** varyantın ebeveynine göre Δ_ana'sıdır.
  Turda TUT alan kart yoksa o turun artışı **0** sayılır. TUT almamış (gürültü düzeyindeki) farklar durma sayacını etkilemez.
  Eşik 1,0 puan olarak kalır. Makalede sınırlılık: "eşik, ana metriğin MDE'sinin (≈2,0–2,4 puan) altındadır".
- **(3b) Dengeli valfs ve önsel/eşik kart sınıfı:** karar metriği `valfs_macro_f1` olarak kalır. Tam-val makro-F1 her kartta
  **yalnız ikincil** raporlanır, hiçbir karara girmez. Sınıf önselini veya karar eşiğini doğrudan değiştiren kartlar
  (önsel düzeltme, eşik ayarı, sınıf-ağırlıklı kayıp, önsel-oranlı örnekleme; kütüphane A5/A8) K4'te **açılmaz**.

## TARİHLİ EK — 2026-10-02 (kullanıcı kararı "Karar 2: A"; K5'te, hiçbir Türkçe test koşumu/değerlendirmesi yokken)
Ön-kayıt bloğu değiştirilmedi; bu ek yalnız **bütçeyi** günceller ve madde 4'ün (test kilidi) nasıl uygulanacağını netleştirir.
- **Bütçe 32 → 51 saat.** Gerekçe: ön-kayıt madde 4 (üç Türkçe sette test; rakipler + kazanan, aynı k × seed ızgarası,
  tek sefer) bütçe sayacında yoktu. Koşumlar model kaydetmediğinden test değerlendirmesi yeniden eğitim gerektirir:
  OffE+TSAT rakipler ≈2,9 + kazanan (H04) ≈1,3 + TTC rakipler ≈8,7 + TTC kazanan ≈6 ≈ **19 sa**. Harcanan ≈17,0 + TTC
  baseline 8,7 + K5 TTC val doğrulaması ≈6 + test ≈19 ≈ 51 sa.
- **Test ızgarası daraltılmaz** (reddedilen seçenekler: mühürlü test tahmini, k ızgarasını daraltma, TTC testini çıkarma).
- **Uygulama:** test koşumları, TTC val doğrulama kararı (madde 3) verildikten SONRA, tek seferde koşulur. Test kipi yalnız
  değerlendirme ekler, eğitim yoluna dokunmaz. Her test koşumu, karşılığı olan val koşumunun `valfs_macro_f1` (ve
  `val_macro_f1`) değerini **bit-bit** yeniden üretmek zorundadır; üretemeyen bir koşum olursa kuyruk durur ve kullanıcıya
  bildirilir (test sonucu o koşum için geçersiz sayılır, teşhis edilir).
- Nihai aday (Karar 1, 2026-10-02 07:40): `H04_setfit_emrecan_h02sec`; H06a İNCELE notuyla Sınırlılıklar'a.

## TARİHLİ EK — 2026-10-02 21:06 (kullanıcı talebi; ikincil analiz ön-kaydı — H04 TTC kuyruğu 21:05 başladı, yalnız duman koşumu var, hiçbir H04 TTC sonucu ve hiçbir test sonucu görülmedi)
Ön-kayıt bloğu ve birincil karar kuralları (madde 3 TTC val Wilcoxon, madde 4 test) DEĞİŞMEZ. Aşağıdakiler **ikincil** sonuçtur, hiçbir karara girmez.
- **Yakın kopya tanımı (sabit):** bir değerlendirme belgesi, train'deki en yakın belgesine göre şu temsillerden HERHANGİ BİRİNDE TF-IDF kosinüs ≥ 0.8 ise
  (a) karakter 3–5 n-gram `char_wb`, sublinear tf, min_df=2; (b) kelime 1–2 gram, sublinear tf, min_df=1; (c) (a)'nın ilk 1500 karakterde uygulanışı —
  VEYA (a)'daki en yakın train belgesiyle kelime 5-shingle içerme oranı (|val∩train| / |val|, agresif normalize) ≥ 0.5 ise "yakın kopya"dır.
  Vektörleştiriciler yalnız train üzerinde fit edilir. Referans uygulama: `scripts/teshis_k3_ttc_tavan.py` (sha cea36158…), TTC val'de 37/340 (%10.9).
- **Veri seti özelliği (makale veri bölümü):** TTC val'in %10.9'u train'de yakın kopyalıdır (ajans haberlerinin portallar arası tekrarı); test için aynı oran yalnız METİN karşılaştırmasıyla ölçülür (etiket ve skor okunmaz) ve raporlanır.
- **Duyarlılık analizi (ikincil):** (i) TTC val doğrulaması (madde 3) yakın kopyaları çıkarılmış val alt kümesinde (303 belge) aynı karar kuralıyla (beş k ortalaması farkı + 25 çift Wilcoxon) **ayrıca** hesaplanır; (ii) test değerlendirmesinde (madde 4) her sette ana sayılar yanında yakın kopyaları çıkarılmış test alt kümesindeki sayılar da verilir. Alt kümeler preds dosyalarından hesaplanır, yeniden koşum yapılmaz. Birincil sonuçla çelişirse ikisi birlikte raporlanır; kazanan ve kararlar değişmez.

## TARİHLİ EK — 2026-10-22 (kullanıcı kararı "a"; K5 SONRASI KEŞİFSEL EK DENEYLER — dış eleştiri `makale_workspace/setfit-turkce-govde-secim/paper/eleştiri.txt` üzerine)
Ön-kayıt bloğu, K5 kararı (`sonuclar/karar.md`, `karar-secim.md`) ve ana sistem **DEĞİŞMEZ: H04 ana sistemdir**, aşağıdaki deneylerin sonucu ne olursa olsun.
Bu deneyler test kilidi açıldıktan SONRA yapılır; makalede "K5 sonrası, koşumdan önce yazılmış keşifsel ek deneyler" olarak etiketlenir ve hiçbiri
ana yöntemi, ana tabloyu ya da tezi değiştirmek için kullanılmaz.
- **Bütçe 51 → 71 saat** (+20 sa keşifsel). Tur sayacı yok; her ek deney kendi kartı ve öldürme/raporlama kuralıyla.
- **E1 — Çevrimdışı duman testi:** H04, ağ kapalı (HF_HUB_OFFLINE=1 + soket engeli) tek koşum; geçerse "dış servise metin gönderilmez, yerelde çalışır" iddiası kanıtlı olur.
- **E2 — H06a keşifsel test (kart `hipotezler/H06a-K5S.md`):** OffE+TSAT test (50) + TTC test kipi (25; val değerleri aynı koşumdan). Sonuç ne çıkarsa çıksın raporlanır; H06a ana yöntem yapılmaz (test kümesine bakarak seçim yasağı).
- **E3 — Etiketsiz soğuk başlangıç (kart `hipotezler/H07.md`):** seçim etiket kullanmadan yapılır, yalnız seçilen k·C örnek etiketlenir; etiket bütçesi gerçekten k·C. Önce val (OffE+TSAT), sonra test; TTC test kipi.
- **İsteğe bağlı E4 — 10 seed duyarlılık:** yalnız bütçe kalırsa; ön-kayıtlı n=5 ana analiz kalır, 10 seed duyarlılık olarak eklenir (isteğe bağlı durdurma değildir).
- Kod depo hazırlığı (GitHub, MIT, önce gizli) bu deneylerle paralel yürür; veri yeniden dağıtılmaz.

## TARİHLİ EK — 2026-10-22 ~17:30 (kullanıcı kararı; ölçülmüş süreler kart tahminlerinin ≈1,7 katı)
- Keşifsel bütçe **20 → 24 sa** (toplam 71 → **75 sa**). E3 (H07) M7 bütçe tavanı **10/11 → 16 sa**; kartın kırpma sırası UYGULANMAZ (tüm satırlar koşulur).
  E2 (H06a-K5S) tavanı ölçülmüş ≈7,4 sa'e göre **9 sa**. Tüm koşumlar yerel GTX 1650 (bit-bit şartları korunur). Kart üst kısımları değiştirilmez; bu ek bütçe maddelerinin yerine geçer.
- Görülme durumu: bu karar anında hiçbir E2/E3 test ya da H07 val metriği okunmadı (E2 OffE/TSAT kuyruğu koşuyor, sonuçları okunmadı).
