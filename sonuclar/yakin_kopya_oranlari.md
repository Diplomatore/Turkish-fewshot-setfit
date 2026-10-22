# Yakın kopya oranları: train'e göre val, val_fewshot ve test (yalnız metin)
*2026-10-02 · tahlilci (veri özelliği ölçümü) · betik `scripts/yakin_kopya_olc.py` (sha256 `8f10c7194baa575607d675c0ff7acb06c57431c8fdd98360cb6ac0ba9a030971`)
→ `sonuclar/yakin_kopya_oranlari.json`, `sonuclar/yakin_kopya_idleri.json`. CPU'da, 2 iş parçacığıyla çalıştı (224,6 s). GPU kullanılmadı.*

**Test kilidi.** Test dosyalarından yalnız `id` ve `text` alanları okundu. Satır okunurken öteki alanlar atıldı (`oku_metin`); bu süzgeç train/val dosyalarına da uygulandı. Etiket, tahmin ya da skor okunmadı, `runs/` altına bakılmadı. Test dosyaları ancak TTC val doğrulaması geçtikten sonra açıldı (koddaki kapı: `DOGRULAMA GECMEDI -- test okunmadi`). Test için çıktıda yalnız sayılar ve id listeleri var.

## Tanım (konu.md 2026-10-02 21:06 eki ile birebir)
Bir değerlendirme belgesi şu durumda **yakın kopya** sayılır: aşağıdaki üç temsilden **herhangi birinde** train'deki en yakın belgeye TF-IDF kosinüs benzerliği ≥ 0,8 olmalı ya da (a)'daki en yakın train belgesiyle kelime 5-shingle içerme oranı ≥ 0,5 olmalı. İçerme oranı |eval ∩ train| / |eval| olarak hesaplanır; metin agresif normalize edilir (NFC, Türkçe küçük harf, harf/rakam dışı karakterler silinir, boşluk daraltılır).
- (a) `char_wb` 3–5 gram, sublinear tf, min_df=2
- (b) kelime 1–2 gram, sublinear tf, min_df=1
- (c) (a) temsili, yalnız ilk 1.500 karakter üzerinde

Vektörleştiriciler yalnız train üzerinde fit edildi. Uygulama, referans betikten (`scripts/teshis_k3_ttc_tavan.py`, sha `cea36158…`, satır 42–49 ve 68–118) aynen alındı. Benzerlik 256 satırlık parçalar hâlinde hesaplandı. Eşik 0,9 yalnız ek bilgi olarak verildi.

**Doğrulama: GEÇTİ.** TTC val'de YK0.8 = **37/340** çıktı ve id kümesi `sonuclar/teshis_k3_ttc_tavan.json` ile birebir aynı (eksik 0, fazla 0). YK0.9 = 31/31, o da birebir.

## Tablo (makale veri bölümü için)

| set | bölme | n | yakın kopya (≥0,8) | oran [%95 Wilson GA] | ≥0,9 (ek) | tam eşit | normalize eşit¹ |
|---|---|---:|---:|---|---:|---:|---:|
| TTC-3600 | val (= val_fewshot) | 340 | 37 | %10,9 [8,0 – 14,6] | 31 (%9,1) | 0 | 2 |
| | **test** | 340 | **38** | **%11,2 [8,3 – 15,0]** | 35 (%10,3) | 0 | 1 |
| | train içi² | 2.727 | 304 | %11,1 [10,0 – 12,4] | 267 (%9,8) | 0 | 18 |
| OffensEval-TR | val | 3.174 | 25 | %0,79 [0,53 – 1,16] | 20 (%0,63) | 0 | 4 |
| | val_fewshot | 200 | 0 | %0,0 [0,0 – 1,9] | 0 | 0 | 0 |
| | **test** (resmî) | 3.528 | **24** | **%0,68 [0,46 – 1,01]** | 18 (%0,51) | 0 | 6 |
| | train içi² | 28.568 | 228 | %0,80 [0,70 – 0,91] | 192 (%0,67) | 0 | 44 |
| TSATweets | val | 593 | 26 | %4,4 [3,0 – 6,4] | 15 (%2,5) | 0 | 5 |
| | val_fewshot | 300 | 12 | %4,0 [2,3 – 6,9] | 6 (%2,0) | 0 | 1 |
| | **test** | 593 | **16** | **%2,7 [1,7 – 4,3]** | 11 (%1,9) | 0 | 4 |
| | train içi² | 4.744 | 162 | %3,4 [2,9 – 4,0] | 134 (%2,8) | 0 | 57 |

¹ Agresif normalize sonrası tam eşitlik: noktalama, harf büyüklüğü ve boşluk farkı yok sayılır. K2 tekilleştirmesi yalnız tam metin ve hafif normalize anahtar üzerinden yapıldığı için "tam eşit" her yerde 0. Agresif normalizede kalan eşitler bu yüzden yakalanmamıştı.
² Her train belgesi, kendisi hariç train'e göre aynı tanımla değerlendirildi (leave-one-out). Vektörleştirici belgenin kendisini de içeren train'de fit edildi; bu küçük bir iyimserlik payı getirir. "Normalize eşit" sütunu burada, train içinde en az bir eşi olan belge sayısıdır.

**Temsillere göre ayrıştırma (≥0,8; char / kelime / char-ilk1500 / shingle içerme ≥0,5).** Test satırlarında: TTC 33/29/30/35; OffE 19/20/19/17; TSAT 14/10/14/11. Tüm bölmelerin dökümü JSON'da `temsil_ge_0.8` ve `shingle_icerme_ge_0.5` alanlarında. Birleşik en-yüksek-kosinüs eşik dağılımı da aynı dosyada (`birlesik_max_kos_esik_dagilimi`).

## Okuma
- **Oranlar sete özgü ve bölmeler arasında tutarlı.** Rastgele bölmede bir değerlendirme belgesinin train'de yakın kopyası bulunma olasılığı, train içi LOO oranıyla aynı büyüklükte olmalı. Üç sette de val ve test oranları train içi oranın Wilson GA'sı içinde ya da GA'larla örtüşüyor: TTC %10,9 / %11,2 / %11,1; OffE %0,79 / %0,68 / %0,80; TSAT %4,4 / %2,7 / %3,4.
- Bu tablo yakın kopyaların bir bölme ya da sızıntı hatası olmadığını, **korpusun bir özelliği** olduğunu gösteriyor. TTC'de kaynak ajans haberlerinin portallar arasında tekrarlanmasından, TSAT'ta olasılıkla tekrarlanan ya da kalıplaşmış kısa tweet'lerden geliyor; belge düzeyinde elle inceleme yapılmadı. OffE'de test resmî bölme olduğu hâlde oran train içiyle aynı düzeyde.
- TSAT'ta val (%4,4) ile test (%2,7) arasındaki fark GA'lar örtüştüğü için örnekleme gürültüsü düzeyinde. Duyarlılık analizinde bu farkın test alt kümesi büyüklüğüne etkisi küçük: 593 belgeden 577'si kalır.
- **Duyarlılık analizi alt kümeleri** (konu.md 21:06 eki (ii)): test'ten yakın kopyalar çıkarılınca TTC'de 302, OffE'de 3.504, TSAT'ta 577 belge kalır. İd listeleri `sonuclar/yakin_kopya_idleri.json` → `<set>.test.yk0.8`. Val tarafında (i) için TTC alt kümesi 303 belge; bu sayı ön kayıttaki 303 ile aynı.
- Sınırlılık: 0,8 eşiği ve temsil seçimi sezgisel. Tanım, TTC teşhisinde sabitlenip ön kayda alındığı için değiştirilmedi. Çok kısa tweet'lerde kosinüs ≥0,8 gerçek tekrar yerine kalıp ifade benzerliği de olabilir; elle inceleme yapılmadı. Kesin içerik eşitliği alt sınırı "normalize eşit" sütunudur.

## Paragraf taslağı (veri bölümü; "veri setinin bir özelliği")
> **Yakın kopyalar.** Tam metin ve normalize anahtar üzerinden yapılan tekilleştirmeden sonra train ile değerlendirme bölmeleri arasında birebir kopya kalmamıştır. Buna karşın içerikçe neredeyse aynı belgeler bulunmaktadır. Bunları ölçmek için bir belgeyi şu koşulda "yakın kopya" saydık: train'deki en yakın belgeyle üç TF-IDF temsilinden (karakter 3–5 gram, kelime 1–2 gram, ilk 1.500 karakterde karakter 3–5 gram) herhangi birinde kosinüs benzerliği ≥ 0,8 olmalı ya da kelime 5-shingle'larının en az yarısı o belgede bulunmalıdır. Vektörleştiriciler yalnız train'de fit edilmiş, karşılaştırmada yalnız metin kullanılmıştır. Bu tanıma göre TTC-3600'ün val ve test bölmelerinin sırasıyla %10,9 (37/340) ve %11,2'si (38/340) train'de yakın kopyaya sahiptir. Oran TSATweets'te %4,4 ve %2,7, OffensEval-TR'de (resmî test) %0,8 ve %0,7'dir. Her train belgesi kendisi hariç train'e göre aynı tanımla ölçüldüğünde oranlar aynı düzeydedir (%11,1, %3,4, %0,8). Dolayısıyla yakın kopyalar bölme hatasından değil, korpusun kendisinden kaynaklanmaktadır: TTC-3600'te aynı ajans haberinin farklı portallarda yeniden yayımlanması, TSATweets'te olasılıkla tekrarlanan kısa tweet'ler. Kaynak ya da kullanıcı bilgisi bulunmadığından grup temelli bir bölme yapılamamıştır. Bu nedenle ana sonuçların yanında, yakın kopyaları çıkarılmış değerlendirme alt kümelerindeki sonuçları da duyarlılık analizi olarak raporluyoruz (Bölüm X).

*(Not: paragrafın son cümlesi duyarlılık sonuçlarına bağlıdır. Sonuçlar K5'te preds dosyalarından hesaplanacak ve paragrafa ona göre bir cümle eklenecek. Bu ölçüm hiçbir skor içermez.)*
