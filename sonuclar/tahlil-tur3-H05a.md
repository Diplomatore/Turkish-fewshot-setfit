# K4 Tur-3 Tahlili — H05a (gövde emrecan → multilingual-e5-base; H02 seçimi aynen) + beklenti-İHLAL teşhisi

*deney-tahlilci (mod 2 tur tahlili + mod 1b aşama teşhisi) · 2026-10-02 · yalnız CPU (2 thread, `CUDA_VISIBLE_DEVICES=""`), GPU'ya
dokunulmadı. Karar şefindir ve burada yeniden verilmez: `scripts/k4_karar.py` (sha c9088d96…) → **H05a ÖLDÜR** (`sonuclar/karar-H05a.md`:
Δ_ana −6.05 puan vs H04, 4/50, p = 1). Aşama-3 beklenti kapısı (`beklenti-k4-t3-H05a-asama3.md`) **İHLAL**: OffE k=32 hücresi
0.6419 − 0.7438 = −0.102 < kartın YÖN/TEŞHİS sınırı −0.10 ("İHLAL = teşhis, ÖLDÜR değil"). Bu belge önce teşhisi, sonra kararın
denetimini (S/D/I), kartın ve vekil ön-kaydının öngörülerini, Δ kırılımlarını ve başarısız denemeler satırını verir.*

**Kapsam kilitleri.** Setler OffE + TSAT, bölmeler `val` / `val_fewshot`. **Test ve TTC okunmadı. H06a koşumlarına bakılmadı.**
`runs/` altına yazılmadı; kart, karar ve beklenti dosyaları değiştirilmedi. Yeni varyant koşulmadı: teşhis, ince ayarsız (donmuş)
gömmelerle yapılan bir CPU sondasıdır.

**Tekrar üretim.**
- `OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/analiz_tur3_h05a.py` (≈20 sn). `analiz_tur2.kosum_satiri`
  ile aynı tanımlar. Çıktılar `sonuclar/tur3_h05a_{kosum,eslesik,hucre}.csv`, `tur3_h05a_ozet.json`.
- `CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 env/.venv/Scripts/python.exe scripts/teshis_h05a_sonda.py --cache <scratch>`
  (4 gövde × 1,680 metin gömme ≈ 6 dk + başlıklar ≈ 1 dk). Çıktılar `sonuclar/tur3_h05a_sonda.csv` (50 üçlü × 24 koşul),
  `tur3_h05a_sonda_ozet.json`. Gömme önbelleği WS dışında (scratch).

---

## 1. TEŞHİS — düşüş kurulum hatası mı, e5'in gerçek özelliği mi?

### 1a. Kurulum hipotezleri (kartın İHLAL kuralının saydığı nedenler + ek)

| Hipotez | Ölçülebilir test | Sonuç | Hüküm |
|---|---|---|---|
| Önek eksik / çift | `onek_uygulandi`, `onek_cift`, modele giden metin sayımı (gözlemci) | 50/50 `onek_uygulandi`=1, `onek_cift`=0. Eğitim metinlerinin tamamı ve çıkarım metinlerinin tamamı (OffE 3,374, TSAT 893) "query: " ile başlıyor. `uzunluk_kar_girdi` = özgün uzunluk + 7 (tam 7 karakter, tek önek) | Reddedildi |
| Yanlış tokenizer / sözlük | `govde_sozluk`, `govde_tokenizer` | 50/50 sözlük 250,002 (XLM-R), param 278,043,648 ∈ [2.70e8, 2.85e8] | Reddedildi |
| Normalize düşmüş | `govde_moduller` | 50/50 `Transformer,Pooling,Normalize`, havuzlama mean | Reddedildi |
| Ağırlık yüklenmemiş (rastgele başlatma) | stdout.log'da "not initialized / newly initialized" uyarısı; anlamsal sağlık testi | 0/50 uyarı. Sağlık testi (aynı snapshot, CPU): eş-anlamlı cümle çifti kosinüsü 0.976 / 0.966, ilgisiz çift ≈ 0.79 → ağırlıklar doğru yüklenmiş | Reddedildi |
| Örnekler / seçim farklı | `kshot_ids.json` dosya düzeyinde H02 ve H04 ile karşılaştırma, seçim dosyası sha256 diskte yeniden hesap | 50/50 aynı (sıra dahil), 50/50 sha eşleşiyor, `h02_run`/`h04_run` 50/50 doğru | Reddedildi |
| Sarmalayıcı H04 yolunu bozmuş | Kontrol satırı `kontrol_H05a_emrecan_onekyok_offe_k8_s0` ↔ `20261001-233048_H04_…_offe_k8_s0` | valfs 0.637060187518903 = aynı, val 0.6477489567532229 = aynı, **3,374 tahminin ve olasılık vektörünün tamamı bit-bit aynı** | Reddedildi |
| Tek değişken bozulmuş (adım/çift sayısı, max_len, gömme dondurma) | `n_adim`, `n_cift` = H04; `govde_max_seq_length`, `govde_gomme_donuk`, `gpu_tasma` | 50/50 / 50/50; 256; 1; 0 | Reddedildi |
| Metrik hesabı | `metrics.json` ↔ `preds_val.jsonl` yeniden hesap, karışıklık matrisi, etiket, argmax | en büyük fark 0.0; 0 uyumsuz (50/50) | Reddedildi |
| Plasebo | valfs ve tahmin vektörü H05a = H04 | 0/50, 0/50 | Yok |

**Kurulum hatası bulunmadı.** Şefin mekanik denetimi dosya düzeyinde bağımsız olarak doğrulandı.

### 1b. Mekanizma hipotezleri — donmuş gömme sondası

**Tasarım.** Aynı H02 k-shot dosyaları, aynı valfs kümesi, 50 üçlü (2 set × 5 k × 5 seed). İnce ayar YOK. Başlık sklearn
`LogisticRegression`. SetFit'in gerçek başlık yolu: e5 → L2 + C=1 (Normalize gövdede); emrecan ve mmpnet → ham + C=1 (Normalize yok,
`normalize_embeddings=False`). Not: CosineSimilarityLoss ölçekten bağımsızdır, yani Normalize gövde ince ayarını değiştirmez, yalnız
başlığın gördüğü vektörü değiştirir. Bu yüzden Normalize×LR sorusu donmuş sondayla ayrıştırılabilir. Sondanın ölçmediği şey ince
ayarın kendisidir.

**Ana tablo (valfs makro-F1, 50 üçlü ortalaması, ana metrikle aynı ağırlık):**

| Gövde | ham, C=1 | L2, C=1 | L2, C=100 | L2, StandardScaler+C=1 | SetFit yolu | ham norm (OffE / TSAT) |
|---|---|---|---|---|---|---|
| e5 + "query: " | 0.5162 | **0.5126** | 0.5218 | 0.5249 | L2, C=1 → **0.5126** | 15.8 / 16.6 |
| e5 öneksiz | 0.5184 | 0.5196 | 0.5266 | 0.5245 | — | 15.9 / 16.6 |
| emrecan | **0.5370** | 0.5649 | 0.5494 | 0.5474 | ham, C=1 → **0.5370** | 18.7 / 20.0 |
| mmpnet | **0.5532** | 0.5622 | 0.5511 | 0.5414 | ham, C=1 → **0.5532** | 2.2 / 2.2 |

**İstenen karşılaştırmalar (eşleştirilmiş, 50 üçlü, iki yönlü Wilcoxon, tanımlayıcı; puan):**

| Test | Δ | +/− | p | Okuma |
|---|---|---|---|---|
| (c) e5: C=1 → C=100 (L2) | **+0.92** | 33/16 | 0.010 | Başlık aşırı düzenlileştirilmiş, ama etki küçük |
| (c) e5: C=1 → StandardScaler+C=1 | **+1.23** | 33/17 | 0.020 | Aynı yön, aynı ölçek |
| (b) e5: L2 → ham (C=1) | +0.36 | 32/18 | 0.37 | Normalize'ı kaldırmak tek başına ayırt edilemiyor (ham norm ≈16, ama anizotropi kalıyor) |
| (d) e5: "query: " → öneksiz | +0.70 | 29/21 | 0.069 | Önek hafifçe zararlı olabilir; ayırt edilemiyor |
| (e) e5 vs emrecan, ikisi de SetFit yolunda | **−2.44** | 17/33 | 0.004 | Fark donmuş temsilde zaten var |
| (e) e5 vs mmpnet, ikisi de SetFit yolunda | −4.05 | 9/41 | 2e-7 | |
| e5 vs emrecan, aynı başlık (L2, C=1) | −5.22 | 7/43 | 5e-9 | |
| e5 vs emrecan, aynı başlık (L2, C=100) | −2.76 | 17/32 | 8e-4 | |
| e5 vs emrecan, aynı başlık (StandardScaler) | −1.20 | 20/30 | 0.045 | Farkı en çok daraltan başlık; yine de e5 geride |
| **Her gövde kendi en iyi başlığıyla** | e5 0.5266 · emrecan 0.5649 · mmpnet 0.5622 | — | — | **e5 −3.8 puan** (başlık ayarı farkı kapatmıyor) |
| Kontrol: emrecan ham → L2 (C=1) | **+2.78** | 40/10 | 1e-8 | Az örnekte güçlü düzenlileştirme diğer gövdelere **yarıyor** |
| Kontrol: mmpnet ham → L2 (C=1) | +0.91 | 33/17 | 0.020 | Aynı yön |

**İstenen hücreler (5 seed ortalaması):**

| Hücre | e5q L2 C1 (SetFit yolu) | e5q ham C1 | e5q L2 C100 | e5q std | e5 öneksiz L2 C1 | emrecan ham C1 (SetFit yolu) | emrecan L2 C1 | mmpnet ham C1 | e5q güven / emrecan güven |
|---|---|---|---|---|---|---|---|---|---|
| OffE k=8 | 0.528 | 0.549 | 0.547 | 0.553 | 0.535 | 0.602 | 0.626 | 0.576 | 0.51 / 0.75 |
| OffE k=32 | 0.613 | 0.653 | 0.649 | 0.647 | 0.636 | 0.659 | 0.698 | 0.668 | 0.51 / 0.84 |
| TSAT k=8 | 0.472 | 0.481 | 0.479 | 0.470 | 0.473 | 0.478 | 0.506 | 0.490 | 0.35 / 0.68 |
| TSAT k=32 | 0.524 | 0.538 | 0.539 | 0.537 | 0.531 | 0.523 | 0.570 | 0.561 | 0.37 / 0.80 |

Bu 20 üçlüde başlık etkisi daha büyük: C=100 **+1.97** (15/5, p=0.014), Normalize yok +2.13 (18/2, p=0.003), öneksiz +0.96 (p=0.11).
OffE k=32'de başlık düzeltmesi donmuş sondada +3.6…+4.0 puan veriyor (0.613 → 0.649/0.653).

**Anizotropi (valfs, donmuş, L2):**

| Gövde | ort. ikili kosinüs (OffE / TSAT) | std | sınıf-içi − sınıf-arası kosinüs (OffE / TSAT) | fark / std |
|---|---|---|---|---|
| e5 + "query: " | **0.832 / 0.826** | 0.028 / 0.026 | **0.0013 / 0.0036** | 0.05 / 0.14 |
| emrecan | 0.170 / 0.133 | 0.102 / 0.104 | 0.0137 / 0.0258 | 0.13 / 0.25 |
| mmpnet | 0.336 / 0.312 | 0.143 / 0.133 | 0.0141 / 0.0248 | 0.10 / 0.19 |

e5 uzayında tüm metinler ≈0.83 kosinüsle tek bir dar koni içinde. Model kartı bunu beklenen davranış olarak belgeliyor: "expected
behavior as we use a low temperature 0.01 for InfoNCE contrastive loss" (model kartı FAQ Q3, https://huggingface.co/intfloat/multilingual-e5-base ,
erişim 2026-10-02). Yayılıma göre ölçeklenmiş sınıf sinyali bile (fark/std) e5'te en düşük. Sağlık testindeki anekdot (n=1, kanıt değil,
yalnız örnek): olumsuz ve olumlu iki film yorumunun kosinüsü 0.87, eş-anlamlı çiftinki 0.97, ilgisiz çiftinki ≈0.79. Konu ekseni kutup
ekseninden baskın görünüyor. Bu, duygu ve saldırganlık görevleri için olumsuz bir özellik.

### 1c. İnce ayar izleri (mevcut H05a/H04 koşumları; yeni koşum yok)

| Ölçü (50 koşum ort.) | H04 (emrecan) | H05a (e5) | Okuma |
|---|---|---|---|
| İlk kayıt adımındaki CosineSimilarityLoss | 0.259 | **0.377** | Hedefler 0/1, başlangıç kosinüsü ≈0.83 → negatif çiftlerde (0.83−0)² ≈ 0.69. Anizotropiyle tutarlı |
| Son kayıt adımındaki kayıp, k=2 (10 adım) OffE / TSAT | 0.066 / 0.081 | **0.250 / 0.261** | Küçük k'da gövde hedefe ulaşamıyor (az adım, uzun yol) |
| Son kayıp, k=32 (160/240 adım) OffE / TSAT | 0.0012 / 0.0039 | 0.0007 / 0.0037 | Büyük k'da eğitim çiftlerine tam uyum, valfs yine de −10.2 / −4.9 |
| valfs güveni (ort. max olasılık) | 0.799 | **0.601** (TSAT k=2: 0.357 ≈ 1/3) | Başlık zayıf logit üretiyor (Normalize×C=1 izi), en çok küçük k'da |
| ECE val | 0.209 | 0.128 | Güven doğruluktan daha çok düştü. İyileşme diye yazılamaz (§3c) |
| İnce ayar kazancı (SetFit − donmuş SetFit yolu) | 0.5887 − 0.5370 = **+5.2** | 0.5282 − 0.5126 = **+1.6** | e5 ince ayardan çok daha az kazanıyor |

**Açığın kaba ayrıştırması (toplamsal muhasebe, nedensel değil):** −6.05 ≈ donmuş temsil farkı (SetFit başlık yollarıyla) **−2.4** + ince
ayar kazancı farkı **−3.6**. Başlık düzenlileştirmesinin donmuş sondadaki payı (+0.9…+1.2; k=8/32'de +2.0) bu −6'nın küçük bir kısmı.
Fark kapatılsa bile en iyimser taşımada Δ_ana ≈ −4 kalır.

### 1d. Teşhis hükmü

**"Kurulum hatası yok, ÖLDÜR geçerli."** Normalize×LR etkileşimi **var ve ölçüldü**, ama **baskın değil**:

1. Kartın İHLAL kuralının saydığı üç kurulum nedeni (önek eksik/çift, yanlış tokenizer, Normalize düşmüş) ve beş ek kurulum hipotezi
   dosya düzeyinde reddedildi. Kontrol satırı bit-bit.
2. Ana hipotez (Normalize + C=1 → aşırı düzenlileştirme) **yön olarak doğrulandı, büyüklük olarak reddedildi.** Başlık gerçekten
   kısıtlı (donmuş güven 0.43, ince ayarlı güven 0.60). Ama düzeltme (C=100 / ölçekleme) donmuş e5'e yalnız +0.9…+1.2 puan
   kazandırıyor. Her gövde kendi en iyi başlığını alınca e5 hâlâ −3.8 puan geride. Aynı güçlü düzenlileştirme emrecan'a +2.8
   kazandırıyor. Yani "az örnekte aşırı düzenlileştirme" genel bir zarar değil. e5'i e5 yapan anizotropik geometriyle birleşince
   küçük bir zarar.
3. Anizotropi hipotezi **destekleniyor** (kosinüs 0.83 ± 0.03, sınıf sinyali en zayıf, başlangıç kaybı yüksek, k=2'de kayıp
   düşmüyor, ince ayar kazancı +1.6 vs +5.2). Bu bir kurulum hatası değil, checkpoint'in belgelenmiş özelliği (model kartı Q3).
4. Önek hipotezi: öneksiz +0.7 puan (p=0.07), ayırt edilemiyor. Model kartı doğrusal yoklama için "query: " öneriyor (FAQ Q1).
   Kart doğru uygulamış.
5. OffE k=32'deki İHLAL sınırda (−0.102, sınır −0.10, marj 0.2 puan). Kartın ters risk (3) maddesi Normalize/C=1'i **önceden yazmıştı**.
   Yani bu, kart sözleşmesinin içinde kalan bilinen bir risk. Kurulum hatası sinyali değil. Eşik gevşetilmez. Kapı tasarlandığı
   gibi çalıştı: alarm → teşhis → arıza yok.

"Beklenti yanlış-kaynaklı" sonucuna varılmıyor: daha iyi bir sayısal literatür kaynağı bulunmadı. Kartın üst/merkez çıpası (TR-MTEB)
kartın kendi beyanıyla nitel ve donmuş gömme sıralamasıydı. Bu iç ölçüm, o nitel sıralamanın bu iki görevin valfs'ine
**taşınmadığını** gösteriyor (donmuş e5 < emrecan < mmpnet, SetFit başlık yollarıyla). Bu bir sınırlılık notudur, beklenti düzeltmesi değil.

### 1e. Makalede nasıl raporlanmalı

- **Doğru kapsam:** "SetFit'in varsayılan protokolünde (LogisticRegression C=1, checkpoint'in belgelenmiş Normalize modülü ve
  "query: " öneki) multilingual-e5-base, aynı 50 örnek kümesinde emrecan'ın 6.1 puan, mmpnet'in 4.2 puan gerisinde kaldı ve kök
  baseline düzeyine indi (−0.1 puan, p=0.98)." **"e5 Türkçe için kötü bir gövde"** yazılmaz. Bu, iki görev ve tek bir protokolle
  sınırlı bir bulgu.
- **Mekanizma cümlesi taslağı:** "Donmuş gömme sondası, farkın büyük kısmının ince ayardan önce var olduğunu (−2.4 puan) ve e5'in
  ince ayardan daha az kazandığını (+1.6 vs +5.2) gösteriyor. e5'in gömme uzayı, düşük sıcaklıklı kontrastif ön-eğitimin beklenen
  sonucu olarak, dar bir koni içindedir (ortalama ikili kosinüs 0.83). Bu uzayda 0/1 hedefli CosineSimilarityLoss'un az adımla katetmesi
  gereken yol uzundur (k=2'de son kayıp 0.25 vs 0.07). Başlık düzenlileştirmesinin (L2 normalize gömme + C=1) payı donmuş sondada
  yaklaşık 1 puandır."
- **Nerede:** Encoder tablosu (H02-seçimli üç gövde, aynı 50 örnek kümesi: mmpnet 0.570 · emrecan 0.589 · e5 0.528) + ekte donmuş
  sonda tablosu (§1b ana tablo) + başarısız denemeler tablosu satırı (§5).

### 1f. K5'te ek ablasyon gerekir mi? (öneri; karar şefte/kullanıcıda)

**Önerim: gerekmiyor. Kalan ≈0.5 sa e5'e harcanmasın.** Gerekçe: (i) ÖLDÜR'ü tersine çevirmek için ince ayarlı sistemde ≥ +6 puanlık bir
başlık etkisi gerekir. Donmuş sondadaki en büyük başlık etkisi +2 (k=8/32), tüm ızgarada +1. (ii) Teşhis sorusu donmuş sondayla zaten
yanıtlandı, CPU'da ve ek GPU maliyeti olmadan. (iii) Başlık değişikliği yeni bir değişken. Ayrı kart (ör. H05c) ve şef onayı ister,
K4 tur bütçesi kapalı. **Kullanıcı yine de ince ayarlı doğrulama isterse** en ucuz form: OffE k=32 × 5 seed, e5 SetFit + StandardScaler
veya C=100 başlık (≈5 × 4 dk ≈ 20 dk GPU). Bu, yalnız İHLAL hücresinde başlık payını ölçer. Kararı değiştiremez. Öncelik olarak
tahlil-tur2 §8'deki `H04 offe k2 s3` determinizm koşumunun (≈1 dk) **altında** kalır.

---

## 2. Ölçüm okuması (karar dosyasının bağımsız yeniden hesabı)

| Ölçü | Değer |
|---|---|
| Ana metrik H05a / H04 | 0.5282 / 0.5887 (karar dosyasıyla aynı) |
| Δ_ana (50) | **−6.05** puan · medyan −6.46 · Hodges–Lehmann −6.49 · bootstrap GA95 [−7.62, −4.38] |
| d>0 / d<0 | 4 / 46 · p tek yönlü (greater, kart) = 1.0 · iki yönlü 1.1e-8 |
| Tam-val (ikincil) | −6.27 puan (3/47) |
| Hücre-içi seed korelasyonu H05a–H04 | 0.33 (H01'de 0.08; kartın "korelasyon düşük → MDE üst uca yakın" varsayımı geçerli, etki MDE'nin ≈3 katı) |
| Diğer kollara göre (aynı 50 üçlü) | vs H02 (mmpnet) −4.16 (11/39) · vs H01 −3.88 · vs **kök EB −0.08 (26/24, p=0.98)** |
| Çökme (valfs >%90 tek sınıf) | **0/50** (H04: 2/50) |
| Süre / bellek | eğitim 70.6 s vs 60.6 s (+16.5%) · GPU tepe 2,394 MB vs 1,757 MB (+637 MB) |

## 3. S/D/I denetimi

### 3a. S — uygulama doğru mu?
**Temiz** (§1a tablosu). Ek: `.done` ↔ `metrics.json` farkı 0. Bölme dışı satır 0. Örnek sayıları doğru (OffE 3,174/200, TSAT 593/300).
`preds_val.jsonl` `uzunluk_kar` özgün metin uzunluğuna döndürülmüş (ebeveynle aynı anlam).

### 3b. D — davranış makul mü?
Evet, gerçek bir gövde etkisiyle tutarlı. Düşüş yaygın ve tek yönlü: 46/50 üçlü, iki sette de (OffE −5.99, TSAT −6.11), OffE k=2
dışındaki tüm hücrelerde. Rastgele bir arızanın (seed bağlanmamış, belirli hücrede bozulma) imzası değil. OffE k=2'deki tek pozitif
hücre H04'ün çöküşlerinin onarımı (§4). Hücre içi seed std'si mantıklı (0.019–0.084). Çökme yok. Güven düşük ama tahmin dağılımı
dengeli (OffE valfs tahmin-OFF 0.552 vs H04 0.542). Donmuş sonda aynı sıralamayı bağımsız olarak yeniden üretiyor (e5 < emrecan).

### 3c. I — iddia dürüst mü?
- "e5 ≤ emrecan **bu protokolde**" iddiası güçlü (GA tamamen 0'ın altında). "e5 kötü" genellemesi yasak (§1e).
- **ECE iyileşmesi (−8.1 puan) kazanç diye yazılamaz.** Güven 0.80 → 0.60 düştü, doğruluk 0.593 → 0.526 düştü. Aşırı güven azaldı,
  çünkü başlık zayıf logit üretiyor. Makale "kalibrasyon daha iyi" demez, "daha düşük güven, daha düşük doğruluk" der.
- OffE k=32 İHLAL'i sınırda. Kurulum alarmı olarak açıldı ve kapandı. Raporlanır, gizlenmez (M7).

### 3d. Kırmızı bayrak taraması

| Bayrak | Durum |
|---|---|
| Δ > görülmemiş-iyi eşiği (+5.0) / hücre tavanı (+0.10) / SOTA tavanı | Yok (en büyük hücre +0.038) |
| Ebeveynle bit-bit aynı (plasebo) | Yok (0/50) |
| n yetersiz | Yok (50/50, hücre başına 5) |
| İkincil bedel | Süre +16.5%, bellek +637 MB. ÖLDÜR'de ödünleşim sorusu doğmuyor |
| **Beklentinin tersi + mekanizma açıklanamıyor** | **1 bayrak açıldı** (Δ −6.05, kart bandı −2.5…+2.0; aşama-3 İHLAL). §1'deki teşhisle **kapandı**: kurulum hatası yok, mekanizma ölçüldü (donmuş temsil farkı + anizotropi kaynaklı küçük ince ayar kazancı + küçük başlık payı) |
| Doygun benchmark gürültüsü | Değil (etki MDE'nin ≈3 katı) |

**Kırmızı bayrak: 1 açıldı, 1 kapandı. Açık bayrak: 0.**

## 4. Δ kırılımları (H04'ün 5 kötü üçlüsü dahil/hariç, set bazında)

Kötü üçlüler (tahlil-tur2 §6 madde 1): OffE k2 s2/s3/s4, k4 s2/s4.

| Dilim | n | Δ (puan) | medyan | +/− | p iki yönlü | GA95 |
|---|---|---|---|---|---|---|
| **Tümü (kart)** | 50 | **−6.05** | −6.46 | 4/46 | 1.1e-8 | [−7.6, −4.4] |
| Kötü-5 hariç | 45 | **−7.16** | −7.02 | 1/44 | 6e-13 | [−8.4, −5.9] |
| Yalnız kötü-5 | 5 | +3.90 | — | 3/2 | — | — |
| OffE | 25 | −5.99 | −7.02 | 3/22 | 9e-4 | [−8.7, −3.0] |
| OffE, kötü-5 hariç | 20 | **−8.46** | −8.09 | 0/20 | 2e-6 | [−10.4, −6.5] |
| TSAT (kötü üçlü yok) | 25 | −6.11 | −5.95 | 1/24 | 4e-7 | [−7.6, −4.6] |
| k ≤ 4 | 20 | −3.62 | −4.59 | 4/16 | 0.024 | [−6.5, −0.4] |
| k = 8 | 10 | −7.57 | −6.94 | 0/10 | 0.002 | [−10.9, −4.5] |
| k ≥ 16 | 20 | −7.72 | −7.35 | 0/20 | 2e-6 | [−9.3, −6.1] |

Kötü-5 üçlü ayrıntısı (valfs; H04 → H05a, H02 referans): k2 s2 0.368 → 0.499 (+13.0; H02 0.547) · k2 s3 0.384 → 0.523 (+13.9; H02 0.639)
· k2 s4 0.491 → 0.495 (+0.4; H02 0.619) · k4 s2 0.533 → 0.470 (−6.4; H02 0.662) · k4 s4 0.537 → 0.521 (−1.5; H02 0.700).
"Ortalamaya dönüş" payı Δ_ana'ya **+0.39 puan** katkı verdi. Tur-2'nin öngördüğü üst sınır +1.7'ydi. Onarım, iki çöküşü kaldırmakla
sınırlı kaldı. Hiçbir kötü üçlü H02 düzeyine dönmedi. Kötü-5 hariç tutulunca düşüş büyüyor (−7.2). Yani ortalamaya dönüş, gerçek
kaybın bir kısmını maskelemiş.

## 5. Kartın ön-kayıtlı öngörüleri — tek tek

(Δ = H05a − H04, aynı 50/25 üçlü; ikincil p'ler iki yönlü, düzeltmesiz, tanımlayıcı.)

| # | Öngörü | Ölçülen | Hüküm |
|---|---|---|---|
| Ana | Δ ∈ [−2.5, +2.0], merkez 0 | −6.05, GA95 [−7.6, −4.4] | **TUTMADI** (bandın tamamen altında; ters risk (1)+(3) ve ölçülmemiş anizotropi) |
| Hücre | Kazanç olursa TSAT (notr) ve OffE k=4–8'de; k=32'de ±2 | TSAT 5/5 hücre negatif; OffE k=4 −6.3, k=8 −9.6; k=32 OffE −10.2, TSAT −4.9 | **TUTMADI** |
| (1) | k≤8 seed std oranı ortancası ≤ 1.25 | Ortanca **0.775** (OffE k2/k4/k8 0.45/0.57/0.47; TSAT 1.50/2.31/0.98) | **TUTTU**, ama çekinceli: OffE oranları H04'ün çöküşlerle şişmiş std'sinden geliyor. TSAT'ta ortanca 1.50 > 1.25 (ters risk (2) lehine zayıf kanıt) |
| (2) | TSAT notr F1 Δ ≥ 0 | val −3.04 (5/20, p=0.005) · valfs −3.64 (9/16, p=0.004) | **TUTMADI** (mekanizmanın hedef sınıfı da düştü; negatif −8.6, positive −6.4 daha çok düştü) |
| (3) | Z1 URL'li non-positive FP: \|Δ\| ≤ 5 puan | +2.90 (14/11, p=0.21) | **TUTTU**. Ek: URL'siz FP +5.19 (21/4, p=5e-4), URL'li positive recall −6.1. Kısayol geri gelmedi, genel ayrım zayıfladı |
| (4) | ECE: öngörü yok | val −8.13, valfs −9.14; güven −0.20 | Raporlanır; §3c gereği iyileşme diye yazılmaz |
| Diğer | Çökme 0 | 0/50 | **TUTTU** |
| Diğer | Süre ≈ +%12 | +16.5% | Yaklaşık tuttu |
| Diğer | GPU bellek ≈ +635 MB | +637 MB | **TUTTU** |
| Diğer | `n_adim`/`n_cift` = H04; param ∈ [2.70e8, 2.85e8] | 50/50; 278,043,648 | **TUTTU** |
| Encoder tablosu | (ek koşum yok) | mmpnet (H02) 0.5697 · emrecan (H04) 0.5887 · e5 (H05a) 0.5282; set bazında OffE 0.625/0.623/0.563, TSAT 0.514/0.554/0.493 | Kartın ÖLDÜR satırı: "e5 (H02-seçimli) ≤ emrecan" |

### 5b. Vekil ön-kaydı (`onkayit-vekil-tur3.md`, sha cbbf3708…) — H05a

| Kural | Öngörü | Ölçülen (OffE valfs) | Hüküm |
|---|---|---|---|
| **K1** (k=2, birincil) | 0–1 çöküş, yalnız s2'de olabilir (vekil 0.735). s0/s1/s3/s4'te çöküş K1'i yanlışlar | **0 çöküş.** Baskın pay: s0 0.625, s1 0.54, **s2 0.82**, s3 0.62, s4 0.80 | **TUTTU** (yanlışlanmadı). Not: s4 (vekil 0.604 ≤ 0.68) çöküş eşiğine (0.90) yaklaştı: 0.80. K1'in "riskli değil" sınıfı sınırda bir koşum içeriyor |
| **K2** (k=2, birincil) | s0↓ s2↓ s3↓ s4↓ (s1 belirsiz); hücre ↓ (H04 0.751) | s0 0.540→0.375 ↓, s2 0.965→0.820 ↓, s3 0.925→0.620 ↓, **s4 0.795→0.800 ↑** (+0.005); hücre 0.751 → **0.615 ↓** | **TUTTU, sınırda**: 3/4 = %75 (ölçüt ≥ %75) ve hücre yönü doğru. Yanlış seed'deki fark 0.005 (pratikte sıfır) |
| **K2** (k=4, ikincil) | s0↓ s1↓ s2↑ s3↓ s4↓; hücre ↓ | İşaretler 5/5 doğru (s2 0.26→0.64 ↑). Ama s0 −0.005, s3 −0.02, s4 −0.005 pratikte düz. Hücre 0.539 → **0.601 ↑** (s2'nin +0.38'i sürüklüyor) | **TUTMADI** (bileşik ölçüt: hücre yönü yanlış) |
| Kalibrasyon (yeni, e5 uzayı) | — | Vekil ↔ gözlenen tahmin-OFF, H05a OffE k≤4: Spearman ρ = **0.79** (p=0.006, n=10) | e5 uzayında vekilin ilk bağımsız kalibrasyon kanıtı. Tur-2'deki ρ=0.82 ile aynı düzey |
| Ana metriğe çeviri (bilgi) | H04 çöküşlerinden en az biri yinelenmez → Δ_ana kötü üçlülerin onarımından pay alır | İkisi de yinelenmedi. Pay +0.39 puan (§4) | Yön tuttu. Pay küçük, kayıp onu bastırdı |

## 6. Mod 1b — arıza tablosu ve sonraki adım

**Günlüğün arıza tablosuna satır önerisi** (şef ekler; bu belge günlüğe yazmadı):

| Tarih | Kuyruk / aşama | Belirti | Hipotezler (test → sonuç) | Kök neden | Eylem | Yeniden başlatma |
|---|---|---|---|---|---|---|
| 2026-10-02 | k4-t3-H05a / aşama 3 | Beklenti İHLAL: OffE k=32 Δ vs H04 −0.102 < YÖN/TEŞHİS −0.10 | önek eksik/çift (gözlemci sayımı → 50/50 tam, çift 0) · tokenizer (sözlük 250,002 ✓) · Normalize düşmüş (modüller T,P,N ✓) · ağırlık yükleme (uyarı 0, sağlık testi ✓) · seçim farkı (50/50 aynı) · sarmalayıcı (kontrol satırı 3,374 tahmin bit-bit) · metrik (fark 0) · Normalize×LR (donmuş sonda: C=100 +0.9, ölçekleme +1.2, en iyi başlıkla bile e5 −3.8) | **Arıza yok.** Gerçek gövde etkisi: e5 donmuş temsilde zayıf (−2.4), anizotropik uzay (kosinüs 0.83) ince ayar kazancını küçültüyor (+1.6 vs +5.2). Başlık payı küçük. Kartın ters risk (3) maddesinde önceden yazılı | Yok. Karar `k4_karar.py` ile ÖLDÜR. Eşik değişmez | Gerekmez (kuyruk tamamlandı, 50/50) |

**Yöntem notu (eşik gevşetme DEĞİL):** −0.10 YÖN/TEŞHİS sınırının dayanağı ("daha büyük düşüş ≈ kurulum hatası") künyesizdi. Gelecekteki
gövde-değişimi kartlarında yön kapısı, kart yazımından önce 1 dakikalık donmuş sondayla (aynı k-shot dosyaları, CPU) çıpalanabilir.
Bu kartta bu yapılmış olsaydı, donmuş e5'in emrecan'ın −2.4 puan gerisinde olduğu (OffE k=32'de −4.6) önceden görülürdü.

## 7. Başarısız denemeler tablosu — satır taslağı (günlüğe şef ekler)

| Tur | Kart | Ne denendi | Ön-kayıtlı beklenti | Ölçülen | Karar | Neden başarısız (mekanizma) | Kanıt |
|---|---|---|---|---|---|---|---|
| 3 | H05a | SetFit gövdesini emrecan (Türkçe NLI-STS BERT) → multilingual-e5-base (XLM-R, Normalize, "query: " öneki) ile değiştirmek; H02'nin k-means örnekleri aynen | Δ −2.5…+2.0 (merkez 0); kazanç TSAT-notr ve OffE k=4–8'de; çökme 0 | Δ **−6.05** (4/50, p=1; GA95 −7.6…−4.4); kötü-5 hariç −7.2; OffE −6.0, TSAT −6.1; notr F1 −3.0; çökme 0 (H04: 2); OffE k=32 −10.2 (beklenti kapısı İHLAL → teşhis: kurulum hatası yok); e5 ≈ kök baseline (−0.1) | ÖLDÜR | e5 uzayı dar bir koni (ort. kosinüs 0.83; düşük sıcaklıklı InfoNCE'nin belgelenmiş sonucu). Sınıf sinyali donmuş halde zayıf (emrecan'a göre −2.4 puan). 0/1 hedefli CosineSimilarityLoss az adımda bu uzayı açamıyor (k=2 son kayıp 0.25 vs 0.07) ve ince ayar kazancı küçük (+1.6 vs +5.2). Normalize + LR(C=1) başlığı aşırı düzenlileştiriyor ama payı ≈1 puan. TR-MTEB'deki nitel E5 üstünlüğü bu iki görevin az-örnekli SetFit protokolüne taşınmadı | `sonuclar/karar-H05a.md`; `sonuclar/tahlil-tur3-H05a.md` §1–§5; `tur3_h05a_*.csv`, `tur3_h05a_sonda.csv` |

**Kısa "öğrenilen" cümlesi (kart Sonuç bölümü / günlük):**
> "Gövde değişimi bu sistemde belirleyici, ama yönü genel gömme benchmark'ı sıralamasından okunamıyor. e5, SetFit varsayılan protokolünde
> emrecan'ın 6 puan gerisinde ve kök baseline düzeyinde kaldı. Farkın çoğu ince ayardan önce var (donmuş sonda −2.4). Anizotropik
> uzay ince ayar kazancını küçültüyor. Başlık düzenlileştirmesinin payı ≈1 puan. Kurulum hatası yok."

## 8. Sonraki tura öneri ve bütçe görüşü

- **Tur-3:** H05a ÖLDÜR → H04 ebeveyn kalır. Turun TUT'u yalnız H06a'dan gelebilir (bu tahlil H06a'ya bakmadı). Yeni kart önerilmiyor.
- **Hata kütlesi değişmedi** (tahlil-tur2 §8): (i) OffE OFF aşırı tahmini (H04 val tahmin-OFF 0.45 vs gerçek 0.19), (ii) TSAT notr
  (val F1 0.38), (iii) OffE k=2 kararsızlığı. H05a hiçbirini iyileştirmedi. (iii)'te çöküşleri kaldırdı ama düzeyi H02'nin altında kaldı.
- **Durma kuralı:** H05a artışa katkı vermez (ÖLDÜR). H06a da TUT almazsa tur-3 artışı 0 olur ve sayaç 1'e çıkar (tahlil-tur2 §6.4).
- **Bütçe:** kalan pay ≈0.5 sa. e5 için ek GPU ablasyonu önerilmiyor (§1f). Bu tahlilin teşhisi CPU'da ≈8 dk sürdü, GPU kullanmadı.
  Pay önceliği: (1) TTC/K5 planı, (2) `H04 offe k2 s3` determinizm koşumu (≈1 dk, tahlil-tur2 §8), (3) kullanıcı isterse e5 başlık
  doğrulaması (≈20 dk, kararı değiştiremez).
- **K5 raporlama maddeleri (ek):** encoder tablosu üç gövdeyle. Ekte donmuş sonda tablosu ve anizotropi ölçüsü. "e5 kötü" değil,
  "SetFit varsayılan protokolünde e5 < emrecan" kapsamı. ECE düşüşü kazanç değil.
