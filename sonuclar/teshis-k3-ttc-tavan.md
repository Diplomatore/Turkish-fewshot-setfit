# Teşhis — `k3-baseline-ttc` aşama 3 İHLAL: TTC val makro-F1 > 0.92 ("literatürde görülmemiş kadar iyi")
*2026-10-02 · tahlilci (Mod 1b) · girdi: 50 tam-protokol koşum (10 hücre × 5 seed; 2 duman hariç), `data/ttc3600/{train,val,val_fewshot}.jsonl`,
`data/data_manifest.md`, `scripts/veri_hazirla.py`, `scripts/rakip_kos.py`, `notlar/literatur-cipa.md` §5, `kuyruk/k3-baseline-ttc.beklenti.json`.*
**TTC test bölmesi hiç okunmadı. runs/ altına yazılmadı, yeniden koşum yapılmadı. Hesap CPU'da (≤2 iş parçacığı) yapıldı.**
Betik: `scripts/teshis_k3_ttc_tavan.py` → `sonuclar/teshis_k3_ttc_tavan.json` (tüm sayılar buradan, tekrar üretilebilir).

## 0. Sonuç (önce)
- **Sızıntı: YOK (etkisi ölçülemeyecek kadar küçük).** Val'in %10,9'unun (37/340) train'de yakın kopyası var (hepsi aynı etiketli,
  ajans haberlerinin portallar arası tekrarı). Ancak bu yakın kopyaların kaynak belgeleri bir koşumun k-shot havuzuna ortalama yalnız
  0,2–1,4 kez giriyor. Bunlar çıkarılınca hücre ortalaması **≤0,0003** değişiyor. Yakın kopyalı val belgelerinin **hepsi** çıkarılsa bile düşüş
  0,004–0,009. FT k=32 0,947'de, SetFit k=32 0,922'de kalıyor, yani eşik yine aşılıyor.
- **Çıpa yanlış/uygunsuz.** 0,92 bir tavan değil; protokolü belirsiz tek bir sayı (Yıldırım 2024 Tab.5). Elimizde iki karşı kanıt var:
  (i) Literatürde TTC-3600'da 0,92'yi aşan sonuçlar zaten var: 94,17 acc (Doğru ve ark. 2021), 93,30 acc ve 93,1 F1 (ikincil aktarım).
  (ii) **Bizim protokolümüzde** (bizim train → bizim val) basit bir TF-IDF + LinearSVC tam veride **0,962 makro-F1** veriyor
  (%95 GA [0,940, 0,980]). Yakın kopyalar iki taraftan da çıkarıldığında değer **0,961**. Tam-veri tavanı bu split'te en az 0,96.
- **Kurulum/metrik: temiz.** 50 koşumun hepsinde metrics↔preds farkı 0; val_* = valfs_*; etiket eşlemesi hatasız; k-shot havuzu ∩ val = ∅.
  Baseline k-shot modunda val ile model seçimi yok.
- **K5 etkisi:** k≥16'da tavana yaklaşma riski orta. SetFit baseline'ı için tavana kalan pay k=16'da ≈5,5, k=32'de ≈3,4 puan.
  FT k=32 (0,952) pratikte doygun. Ayrıca K5 H04 beklenti dosyasında da aynı 0,92 üst sınırı var. Baseline SetFit k=32 bu sınırı zaten aştığı için
  H04'ün k=32 hücresi büyük olasılıkla aynı İHLAL'i verecek (§5).

---

## 1. Sızıntı denetimi (train ↔ val; val = val_fewshot)

**K2 tekilleştirmesi ne yaptı?** `scripts/veri_hazirla.py:122-131, 277-300`: yalnız **tam metin** eşitliği, ardından **normalize anahtar** eşitliği
(NFC, URL/@ maskesi, Türkçe küçük harf, boşluk daraltma). Yakın kopya (n-gram, kosinüs, MinHash) denetimi **yok**. 193 kopya düşüldü
(181'i bayt-özdeş). Manifestin sızıntı tablosundaki "train∩val 0/0" değeri yalnız bu iki eşitlik içindir.

**Ölçülen yakın kopya oranı** (val belgesinin train'deki en yakın komşusu; `teshis_k3_ttc_tavan.json → kosinus_*`):

| tanım | ≥0,95 | ≥0,9 | ≥0,8 | ≥0,7 | en yakın komşu aynı etiket |
|---|---:|---:|---:|---:|---|
| agresif normalize eşitlik (noktalama silinmiş) | — | — | — | — | **2** val belgesi (K2'nin kaçırdığı tam kopya) |
| ilk 300 karakter (agresif norm.) eşit | — | — | — | — | 10 |
| karakter 3–5 gram TF-IDF kosinüs, tam metin | 9 | 17 | 29 | 42 | hepsi |
| kelime 1–2 gram TF-IDF kosinüs | 15 | 20 | 28 | 32 | hepsi |
| karakter TF-IDF, ilk 1.500 karakter (≈256 token, modelin gördüğü kısım) | 10 | 15 | 29 | 40 | hepsi |
| kelime 5-shingle içerme (val'in train'de kapsanma oranı) ≥0,5 / ≥0,8 | — | — | 31 / 18 | — | — |
| **birleşik küme** (herhangi bir kosinüs ≥ eşik VEYA içerme ≥0,5) | — | **31** | **37** (%10,9) | — | hepsi |

- **Sınıflar arası yakın kopya: 0.** Etiket gürültüsü ya da çatışma yok.
- **Rastgele split ile tutarlı:** train içinde rastgele 400 belgenin %8,25'inin başka bir train belgesine karakter kosinüsü ≥0,8. Val'de bu oran %8,5
  (29/340). Yani yakın kopyalar split hatasından değil, derlemin kendisinden geliyor. UCI kaydına göre belgeler 6 portal/ajanstan
  (Hürriyet, Posta, İHA, HaberTürk, Radikal, Zaman) toplanmış, aynı ajans haberi birden çok portalda yer alıyor.
- Val içinde ≥0,8 yakın kopya çifti sayısı 3.

**Model doğruluğuna etkisi** (preds_val.jsonl'den; hücre = 5 seed ortalaması):

| hücre | val makro-F1 | YK≥0,8 (37) içinde acc | dışında acc | YK≥0,8 çıkarılınca F1 | YK≥0,9 çıkarılınca F1 | havuzdaki YK kaynağı (ort. adet/koşum) | havuz-YK çıkarılınca F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FT k=8 | 0,9002 | 0,968 | 0,894 | 0,8929 | 0,8958 | 0,4 | 0,9000 |
| FT k=16 | **0,9242** | 0,978 | 0,918 | 0,9185 | 0,9207 | 1,0 | 0,9239 |
| FT k=32 | **0,9522** | 0,995 | 0,947 | 0,9474 | 0,9488 | 1,4 | 0,9519 |
| SetFit k=8 | 0,9003 | 0,973 | 0,892 | 0,8926 | 0,8952 | 0,4 | 0,9000 |
| SetFit k=16 | 0,9049 | 0,968 | 0,898 | 0,8983 | 0,9012 | 1,0 | 0,9046 |
| SetFit k=32 | **0,9268** | 0,973 | 0,922 | 0,9220 | 0,9240 | 1,4 | 0,9265 |

**Okuma.** Yakın kopyalı val belgeleri belirgin biçimde daha kolay (acc 0,97–0,99, geri kalanında 0,89–0,95). Ancak bu fark,
**kaynak belge k-shot havuzunda olmasa da** görülüyor. Havuzda kaynağı bulunan vaka koşum başına 0–2 tane; bu vakaların hepsi doğru ama
etkisi ≤0,0003 F1. Bu belgeler sızıntı kanalı değil, kolay örnek: genellikle kısa, kalıplı ajans haberleri. "Hepsini çıkar" düzeltmesi bile
eşiği aşan üç hücrenin ikisini eşiğin üstünde bırakıyor. FT k=16 0,9185'e düşerek eşiğin 0,0015 altına iniyor, bu da seed SE'sinin (0,005) içinde.
**İhlali sızıntı açıklamıyor.**

Ölçülemeyen kanal (kayıt için): Ön-eğitim derlemi kirliliği. BERTurk ve mmpnet'in ön-eğitim verisinde 2015 dönemi haber metinleri bulunabilir.
Bu, etiket taşımaz ve iki yöntemi de etkiler. Ön-eğitimsiz TF-IDF'in 0,96'ya ulaşması, yüksek değerleri açıklamak için bu kanala ihtiyaç
olmadığını gösteriyor.

## 2. Literatür çıpasının geçerliliği

| kaynak | TTC-3600 sürümü / önişleme | protokol | metrik | değer | bizimle fark |
|---|---|---|---|---|---|
| Yıldırım 2024, arXiv:2401.17396, Tab.5 (çıpanın dayanağı) | "Kılınç ve ark. 2017'nin paylaştığı" set; orijinal mi köklenmiş mi yazmıyor; tekilleştirme yok (3.600 belge) | **split, CV, val/test, max_len, epoch yazılmamış**; yalnız "same settings with the original BERT model" (aynı makalede duygu görevi için max_seq 128, 3 epoch belirtilmiş) | "F1" (macro/weighted belirtilmemiş) | **92,2** | Protokol belirsiz; büyük olasılıkla 128 token / 3 epoch. Bizde 256 token, FT 50 epoch. Aynı tabloda Kılınç 2017 **91,3** olarak geçiyor, özgün makalenin özeti 91,03 diyor: çıpa satırında aktarım tutarsızlığı var |
| Kılınç ve ark. 2017, JIS 43(2):174–185 | Zemberek kökleme + öznitelik sıralamalı seçim (ARFS), Weka/ARFF; 4.814 öznitelik | özet CV/kat sayısını vermiyor; birincil tam metne bu oturumda erişilemedi (**doğrulanmadı**) | accuracy | 91,03 | Klasik model, köklenmiş BoW; ön-eğitimli kodlayıcıyla aynı rejim değil |
| Doğru ve ark. 2021, ICMI-2021 (s. 316–321) | Clean + Zemberek köklenmiş sürüm | %90 eğitim / %10 test, tek bölme | acc / F1 | **94,17 / 94,00** (Doc2Vec + CNN, Tab.VIII) | 0,92'yi aşan, yayımlanmış tam-veri sonucu |
| Açı & Çırak 2019 (Doğru 2021 Tab.IX üzerinden **ikincil**) | orijinal ve köklenmiş | — | acc | 93,30 | 0,92 üstü |
| Yıldırım & Yıldız 2018 (Doğru 2021 §II üzerinden **ikincil**) | — | — | F1 | 92,3 (PV-DM + LR), 93,1 (m-NB + IG) | 0,92 üstü |
| **Bizim protokol, tam train → val** (bu teşhis, `yardimci_referans`) | ham metin, NFC, tekilleştirilmiş 3.407 belge | sabit stratified split, val 340 | makro-F1 | **TF-IDF(1–2 gram)+LinearSVC 0,962** [0,940, 0,980]; LR 0,959; ilk 256 kelimeyle 0,952; yakın kopyasız train → yakın kopyasız val **0,961** | Çıpanın anlatmak istediği "bu split'te tam-veri tavanı", ön-eğitimsiz bir modelle bile ≥0,96 |

Ek bağlam (aynı tür haber setinde): Yıldırım 2024 Tab.5'te TTC-4900 için BERTurk 93,4 F1; literatur-cipa §5'te TURNA Tab.5 91,88 wF1.

**Yargı.** 0,92 eşiği (a) protokolü belirsiz ve muhtemelen daha kısa girdi/eğitimle elde edilmiş tek bir sayıya dayanıyor;
(b) yayımlanmış daha yüksek TTC-3600 sonuçları var (94,17); (c) bizim split'imizde ön-eğitimsiz doğrusal bir modelle bile 0,04 puan aşılıyor.
"Tam-veri literatürü = k-shot üst sınırı" önermesi ancak aynı protokolde ölçülmüş bir tam-veri değeri için geçerli. Bu değer burada yok.
Elimizdeki tek aynı-protokol ölçümü 0,96. **Çıpa uygunsuz; ihlal bir sistem arızasından değil, ölçütten (eşikten) kaynaklanıyor**
(beklenti-ihlali §7: önce ölçüt de soruşturulur). Bu sonuca daha iyi kaynaklarla (Doğru 2021) ve aynı-protokol ölçümüyle varıldı.
Eşik, sonucu geçirmek için gevşetilmiyor.

Uygunluk denetimi (k-shot değerleri inandırıcı mı?):
- Aynı k-shot havuzlarıyla eğitilen TF-IDF+LinearSVC: k=8 0,787 · k=16 0,850 · k=32 0,885. Ön-eğitimli modeller bunun **+4 ile +11 puan** üstünde.
- FT k=32 (0,952), aynı-protokol tam-veri doğrusal referansın (0,962) yaklaşık 1 puan altında. İkisi de makul ilişkiler.
- Konu sınıflandırması (6 dengeli, sözcüksel olarak ayrışan haber kategorisi), az örnekle yüksek doğruluğa en yatkın görev türlerinden biri.

## 3. Val küçüklüğü / gürültü (340 belge, sınıf başına 50–59)

| hücre | n | ort ± std (seed) | seed SE | %95 GA (val örnekleri üzerinde bootstrap, 5 seed ortalaması, B=2000) | 5 seed'in hepsinde doğru val belgesi |
|---|---:|---|---:|---|---:|
| FT k=2 | 5 | 0,499 ± 0,167 | 0,075 | [0,473, 0,521] | 23 |
| FT k=4 | 5 | 0,769 ± 0,159 | 0,071 | [0,741, 0,792] | 117 |
| FT k=8 | 5 | 0,900 ± 0,023 | 0,010 | [0,876, 0,921] | 258 |
| FT k=16 | 5 | 0,924 ± 0,012 | 0,005 | [0,902, 0,944] | 284 |
| FT k=32 | 5 | 0,952 ± 0,008 | 0,004 | [0,932, 0,969] | 309 |
| SetFit k=2 | 5 | 0,758 ± 0,100 | 0,045 | [0,728, 0,783] | 123 |
| SetFit k=4 | 5 | 0,869 ± 0,030 | 0,013 | [0,839, 0,894] | 243 |
| SetFit k=8 | 5 | 0,900 ± 0,016 | 0,007 | [0,872, 0,925] | 276 |
| SetFit k=16 | 5 | 0,905 ± 0,024 | 0,011 | [0,878, 0,928] | 275 |
| SetFit k=32 | 5 | 0,927 ± 0,012 | 0,005 | [0,902, 0,948] | 296 |

Not: Aşama-3 raporunda k=2 ve k=8 için n=3 (s2–s4) vardı. Burada aşama-2'nin tam-protokol s0–s1 koşumları da dahil (5 seed):
SetFit k=2 0,798 → **0,758**, FT k=2 0,528 → **0,499**, FT k=8 0,893 → **0,900**, SetFit k=8 0,897 → **0,900**.

- **Örneklem belirsizliği seed belirsizliğinden büyük:** k≥16'da val örneklemine bağlı GA ±0,02–0,025, seed SE'si 0,004–0,011.
  Tek koşum GA'ları örneğin FT k=32 s0 için 0,950 [0,926, 0,972]. Eşiği aşan üç hücrenin örneklem GA'larının alt ucu
  0,902 / 0,902 / 0,932. Yani "0,92'nin üstü" ifadesi FT k=32 dışında örneklem gürültüsünden ayrışmıyor.
- **Sınıf bazlı F1 (hücre ortalaması):**

| hücre | ekonomi | kültürsanat | sağlık | siyaset | spor | teknoloji |
|---|---:|---:|---:|---:|---:|---:|
| FT k=16 | 0,858 | 0,934 | 0,944 | 0,941 | **0,993** | 0,875 |
| FT k=32 | 0,918 | 0,960 | 0,944 | 0,961 | **0,998** | 0,931 |
| SetFit k=16 | 0,821 | 0,918 | 0,928 | 0,930 | **0,980** | 0,854 |
| SetFit k=32 | 0,882 | 0,933 | 0,932 | 0,920 | **0,985** | 0,910 |

- **Mükemmel/doygun sınıf: spor.** FT k=32'de 5 seed boyunca 295/295 doğru. Kalan hata kütlesi **ekonomi ↔ teknoloji** ve **teknoloji → sağlık**
  karışıklıklarında toplanıyor (5 seed toplamı: SetFit k=16'da ekonomi→teknoloji 32, teknoloji→sağlık 16, siyaset→ekonomi 11;
  FT k=16'da sırasıyla 25, 14, 14). Anlamsal örtüşme ("teknoloji şirketi haberi" ↔ ekonomi; sağlık teknolojisi) gerçek ve beklenen bir
  hata kaynağı. Sınıf eşlemesinin bozuk olduğuna işaret etmiyor.

## 4. Metrik / kurulum denetimi

| kontrol | sonuç |
|---|---|
| metrics.json `val_macro_f1` ↔ preds_val.jsonl'den sklearn ile yeniden hesap (50 koşum) | en büyük mutlak fark **0** |
| `val_macro_f1 == valfs_macro_f1` (TTC'de val_fewshot = val, K2 kararı) | 50/50 eşit. Dosyalar bayt düzeyinde aynı (`cmp`); `rakip_kos.py:431` tahmini bir kez yapıp iki anahtara yazıyor |
| preds id kümesi = val id kümesi; `y` = val etiketi | 50/50 tamam |
| etiket eşlemesi (id'deki klasör adı = `label_text` = `AD[label]`, train+val) | **0** hata |
| k-shot havuzu: sınıf başına k, yalnız train'den, ∩ val = ∅ | tamam (ör. k=32: 6×32) |
| val ile model seçimi / erken durdurma | **yok**: FT k-shot modunda `eval_strategy="no", save_strategy="no"` (`rakip_kos.py:391-392`), SetFit `eval_strategy="no"` (`:311`). Val yalnız son değerlendirmede okunuyor. Val'e göre iyimser seçim yanlılığı yok |
| max_len | tüm koşumlarda 256 (metrics.json) |

## 5. K5 TTC doğrulamasına etkisi

- **Tavana yaklaşma riski (k≥16).** Aynı-protokol tam-veri referansı ≈0,96 (doğrusal model; BERTurk tam-veri bu split'te ölçülmedi, muhtemelen
  daha yüksek). H04'ün kıyaslanacağı `baseline_setfit_mmpnet_ttc` için kalan pay **k=16'da ≈+5,5, k=32'de ≈+3,4 puan**. Bu pay, 5 seed'in
  hepsinde yanlış ya da kararsız olan 65 (k=16) ve 44 (k=32) val belgesine sıkışmış durumda. Bir belge ≈0,29 acc puanına karşılık geliyor.
  Spor sınıfı ayrım taşımıyor; fark yalnız ekonomi/teknoloji/siyaset/sağlık karışıklıklarında doğabilir.
  Eşleştirilmiş (aynı val, aynı (k, seed)) karşılaştırma örneklem varyansının büyük kısmını sıfırlar. Yine de k=32'de "anlamlı ama küçük" ya da
  "ayrım yok" sonucu doygunluk ile kolayca karışır. Makalede k=32 TTC sonucu "doygunluğa yakın" diye etiketlenmeli; asıl ayrım alanı
  k=2–16 (özellikle k≤8).
- **Ön-kayıtlı K5 H04 beklentisinde de aynı çıpa var.** `kuyruk/k5-ttc-H04.beklenti.json` "literatür üst sınırı 0.92" kuralını içeriyor.
  Baseline SetFit k=32 zaten 0,927 olduğundan H04 k=32 (ve muhtemelen k=16) bu kuralda İHLAL verecek. Dosya ön-kayıttır, değiştirilmemeli.
  Bu İHLAL'in bu teşhise atıfla mı kapatılacağı kullanıcının kararı.
- Yakın kopyalar K5 kıyasını yanlılaştırmaz: iki kol aynı val ve aynı havuz bilgisiyle ölçülüyor, havuz-yakın-kopya etkisi ≤0,0003.

## 6. Eylem seçenekleri (karar kullanıcıda)

- **(a) [Önerilen] İhlal teşhisle kapanır; K3 TTC sonuçları geçerli; K5 aynen sürer.** Gerekçe: sızıntı ölçülmüş ve ihmal edilebilir; kurulum
  temiz; eşik aynı-protokol olmayan bir sayıya dayanıyor ve daha iyi kaynaklarla çürütülüyor. K5 H04 kapısında aynı 0,92 kuralının
  vereceği İHLAL, aynı gerekçeyle "çıpa uygunsuz — teşhis-k3-ttc-tavan" notuyla kapatılır (dosya değiştirilmez). Makalede:
  "tekilleştirme tam + normalize eşitlikle yapıldı; val'in %10,9'u aynı etiketli yakın kopya içeriyor; çıkarılınca Δ ≤0,009" diye beyan edilir;
  k=32 TTC "doygunluğa yakın" diye etiketlenir.
- **(b) Yakın kopyaları çıkarılmış val ile ikincil raporlama (protokol değişikliği → kullanıcı).** Yeniden koşum gerekmez: preds_val'den
  303 belgelik "YK-arındırılmış val" makro-F1'i hem baseline hem H04 için ek tablo olarak verilir (bu teşhisteki betik yeterli).
  Birincil metrik değişmez. Maliyeti sıfır, hakem sorusunu önceden yanıtlar. (a) ile birlikte uygulanabilir.
- **(c) Çıpanın yeni kuyruklar için yeniden yazılması (yalnız ileriye dönük).** TTC üst sınırı olarak aynı-protokol tam-veri referansı
  (TF-IDF+LinearSVC 0,962, GA üst ucu 0,980) ve/veya Doğru 2021 (94,17) kullanılır; örneğin "k-shot > 0,98 → KIRMIZI şüphe". Bu, başlamış
  ya da ön-kayıtlı kuyruklara geriye dönük uygulanmaz.
- (d) [Önerilmez] Train/val'i yakın-kopya tekilleştirmesiyle yeniden üretmek. Test kilidini ve tüm K3/K4 sonuçlarını geçersiz kılar; ölçülen
  etki (≤0,009) bu maliyeti haklı çıkarmaz.

## 7. Günlük arıza tablosu için satır önerisi
| 2026-10-02 | k3-baseline-ttc aşama 3 İHLAL: FT k=16 0,9242, SetFit k=32 0,9268, FT k=32 0,9522 > üst sınır 0,92 | sızıntı (yakın kopya) / metrik hatası / val seçimi / çıpa yanlış | yakın kopya denetimi (karakter+kelime TF-IDF kosinüs, ilk-1500, 5-shingle), havuz-göreli doğruluk, YK çıkarılmış yeniden hesap; metrics↔preds; aynı-protokol TF-IDF tam-veri referansı; literatür doğrulaması | **Çıpa uygunsuz**: Yıldırım 2024 92,2'nin protokolü belirsiz; Doğru 2021 94,17; aynı-protokol tam-veri doğrusal model 0,962. Sızıntı yok (havuz-YK etkisi ≤0,0003; tüm YK çıkarılınca ≤0,009) | yok (kod/veri doğru); seçenekler sonuclar/teshis-k3-ttc-tavan.md §6 | yok |

## Kaynaklar (erişim 2026-10-02)
- Yıldırım, S. (2024). Fine-tuning Transformer-based Encoder for Turkish Language Understanding Tasks. arXiv:2401.17396, Tab.5 ve §Text Classification. https://arxiv.org/html/2401.17396
- Kılınç, D. ve ark. (2017). TTC-3600: A new benchmark dataset for Turkish text categorization. JIS 43(2):174–185, DOI 10.1177/0165551515620551 (özet). https://avesis.mcbu.edu.tr/yayin/2a045fa6-3c58-416f-a5a8-0ae83076d263/ttc-3600-a-new-benchmark-dataset-for-turkish-text-categorization
- UCI kaydı (6 portal/ajans; 4 ARFF biçimi; köklenmiş sürümler). https://archive.ics.uci.edu/dataset/407/ttc+3600+benchmark+dataset+for+turkish+text+categorization
- Doğru, H.B., Tilki, S., Jamil, A., Hameed, A.A. (2021). Comparative Analysis of Deep Learning and Traditional Machine Learning Models for Turkish Text Classification. ICMI-2021, İstanbul (Tab.V–IX; Açı & Çırak 2019 ve Yıldırım & Yıldız 2018 değerleri buradan ikincil aktarımdır). https://openaccess.izu.edu.tr/entities/publication/4dc52af0-15ab-4a03-a539-b8054c55afb1
