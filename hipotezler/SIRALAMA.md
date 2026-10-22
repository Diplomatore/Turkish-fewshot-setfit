# Hipotez Sıralaması — K4 Tur 1 (TASLAK, kullanıcı onayı bekliyor)

*hipotez-tasarimcisi · 2026-10-01 05:50 · Hiçbir kart koşulmadı. Ön-kayıt bloğu (konu.md) DEĞİŞTİRİLMEDİ.*

## Bağlam
- Ebeveyn (tüm tur-1 kartları): `baseline_setfit_mmpnet` — ana metrik `valfs_macro_f1` (OffE + TSAT, 2 set × 5 k eşit ağırlık) **0.5290**
  (FT rakibi 0.5052). FT ebeveynli kart önerilmedi: FT ana metrikte geride, Z6 (FT aşırı güven) makalenin katkısı değil, ve
  tur bütçesi tek varyant ızgarasına göre hesaplanmış.
- Karar istatistiği (üç kartta aynı, betikle denetlenebilir): 50 (set, k, seed) üçlüsü üzerinde d = varyant − ebeveyn;
  **TUT** ⇔ 50/50 tamam ∧ ort(d) > 0 ∧ tek yönlü Wilcoxon (`alternative="greater"`) p < 0.05 ∧ kart eşiğinin altında;
  **İNCELE** ⇔ ort(d) > kart eşiği veya tavan ihlali; **ÖLDÜR** ⇔ diğerleri. Hücre başına karar yok (n=5'te en küçük p = 0.0625).
  Tek yönlülük gerekçesi: yön kartta önceden yazılı; K5 TTC kuralıyla (ön-kayıt madde 3) tutarlı.
- MDE (hata-analizi §5, iki yönlü α=0.05, güç 0.8; tek yönlü ≈ %11 küçük): ana metrik ρ=0 → 2.9–3.4, ρ=0.5 → 2.0–2.4, ρ=0.8 → 1.3–1.5 puan.
  ρ = varyant–ebeveyn seed korelasyonu; gövde/örnek değiştiren kartlarda düşük (H01, H02), yalnız girdi önişleyen kartta yüksek (H03) beklenir.
- Bütçe: tur (bir varyantın 50 koşumluk ızgarası) ≈ 1.2 sa (ön-kayıt) – 1.5 sa (ebeveyn hücre eğitim süreleri toplamı ≈ 1.0 sa +
  koşum başı sabit yük ≈ 0.45 sa). K4 payı ön-kayıt planında ≈ 9.6 sa (8 ızgara-eşdeğeri). Kalan gerçek bütçe şef tarafından
  günlükten doğrulanmalı (kapı B ve TTC baseline'ı henüz K3 hesabında).

## Sıra (öncelik = beklenen kazanç × başarı olasılığı / maliyet)

| Sıra | Kart | Aile | Hedef (hata-analizi) | Beklenen Δ ana metrik | MDE'ye göre | E[Δ \| TUT] | P(TUT) (öznel önsel) | Maliyet | Skor (puan/sa) | Makale değeri |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **H01** — gövde mmpnet → `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr` | A4 | Z2 notr çukuru, Z3 k≤8 varyans | +1…+5 (merkez +2.5) | alt yarısı MDE altında | ≈ +3.0 | ≈ 0.40 | 1.2–1.5 sa + 0.45 GB indirme; kod yok | ≈ 0.9 | Yüksek: katalog stratejisi 2; FT rakibiyle aynı BERTurk omurgası → yöntem/omurga karışıklığını çözer |
| 2 | **H02** — k-shot seçimi rastgele → sınıf-içi k-means temsilci (seed'in 10·k havuzundan) | A10 | Z3 (birincil), Z1/Z4 (ikincil; ters risk yazılı) | −1…+3 (merkez +1) | **MDE altında** (ρ düşük) | ≈ +2.5 | ≈ 0.15 | 1.2–1.5 sa + seçim betiği + gömme önbelleği (dakikalar) | ≈ 0.27 | Yüksek: kütüphane 1.8 için birinci aile; varyans öngörüsü ön-kayıtlı |
| 3 | **H03** — URL/@USER/check-in meta-belirteç silme (train + çıkarım) | A3 | Z1 (birincil), Z4, Z2'nin bir kısmı | −1…+2 (merkez +0.5) | **MDE altında** (ama en düşük MDE: ρ≈0.8 → 1.3–1.5) | ≈ +1.5 | ≈ 0.20 | 1.2–1.5 sa + küçük önişleme fonksiyonu | ≈ 0.22 | Orta: dayanıklılık/kısayol bulgusu; alt-grup öngörüleri ön-kayıtlı |

**Neden bu sıra.** H01, ana metrik MDE'sinin üstüne çıkma olasılığı en yüksek tek aile (çıpa +1…+5; hata analizinin 1 numaralı
önerisi) ve uygulama maliyeti sıfır (mevcut `--model` argümanı). H02 ve H03'ün merkez beklentileri MDE'nin altında; ana metrikte
ÖLDÜR almaları olasıdır, ama ikisi de ölçülmüş bir zayıflığa (Z3 ve Z1) yönelik ön-kayıtlı ikincil öngörü taşır ve başarısız
olsalar bile "başarısız denemeler" tablosuna mekanizmalı bir satır verir (D4). H02, H03'ün önünde: kütüphane 1.8 için A10'u
"tezin kendisi" sayar ve Z3 ana metrikteki açığın yoğunlaştığı k≤4 hücrelerini hedefler; H03'ün hedef hatası yalnız TSAT
(OffE val'de URL yok) ve @USER kısmı valfs'in dengeli yapısı nedeniyle ters yönde ölçülebilir (hata-analizi §5).
P(TUT) değerleri öznel önseldir; dayanakları: H01 için çıpa aralığının MDE'yle örtüşmesi, H02 için Pecher ve ark. (arXiv:2402.03038)
"çeşitlilik tabanlı seçim çoğu zaman rastgelenin altında, ortalama +0.5", H03 için çıpa §5 satır 3 (0…+2) ve yüksek ρ.

**Önerilen tur-1 planı (kullanıcı seçer):**
- (Önerilen) **H01 → H02 → H03** sırayla, GPU'da seri; ≈ 3.6–4.5 sa = 8 ızgara-eşdeğerinin 3'ü. Her kart kendi kuyruğu ve beklenti
  dosyasıyla, duman → ön-uçuş → tam.
- (Tasarruflu) yalnız **H01 + H02** (≈ 2.4–3.0 sa); H03, tur-2'de H01 sonucuna göre (H01 TUT alırsa ebeveyn H01 olur → H03b) açılır.
- Not: üçü de aynı ebeveyne (baseline) karşı ölçülür. Birden fazlası TUT alırsa birleşim **ayrı** bir "birleşim" kartıyla denenir (M2);
  bir sonraki turun ebeveyni o anki en iyi TUT varyanttır.

## Kapanmış / öldürülmüş kartlar
Henüz yok (ilk tur). Değerlendirilip kart açılmayanlar (gerekçeli):
- A5/A8 önsel düzeltme, eşik, sınıf-ağırlıklı kayıp, önsel-oranlı örnekleme — valfs dengeli olduğu için sistematik ÖLDÜR alır
  (hata-analizi §5: önsel düzeltme tam val +7.9, valfs −5.1); aşağıdaki protokol sorusu (b) yanıtlanmadan açılmaz.
- Morfolojik önişleme (Zemberek) — çıpa §5 satır 4: −2…+1, MDE altı; Java bağımlılığı riski.
- Çift sayısı R / A11 — çıpa §5 satır 5: < 2 puan.
- `intfloat/multilingual-e5-base` gövdesi — "query: " öneki ikinci değişken; H01 ölürse ayrı kart adayı.
- A9 seed ensemble — tablo kapatıcı, son itme.

---

## KULLANICIYA PROTOKOL SORULARI (karar kullanıcıda; ön-kayıt bloğu değiştirilmedi — değişiklik ancak tarihli ek olarak)

### (a) Durma kuralının 1,0 puan eşiği ana metrik MDE'sinin (≈ 2 puan) altında
Bulgu (hata-analizi §5): 5 seed × 10 hücrede ana metrik MDE'si ρ'ya göre 1.3–3.4 puan; "ardışık 2 turda ana metrik artışı < 1,0 puan"
koşulu gürültü içinde tetiklenebilir ya da tetiklenmeyebilir (gerçek etki 1,5 puanken ölçülen artış 0 çıkabilir; tersine gürültü
1 puanı aşan sahte artış üretebilir). Seçenekler:
1. **Değiştirme.** Kural olduğu gibi kalır; makalede "durma eşiği ana metriğin MDE'sinin altındadır" sınırlılığı beyan edilir.
2. **Tarihli ek — yorum netleştirmesi (sayı değişmez).** "Artış" = o turda **TUT almış** en iyi varyantın ana metriği − önceki en iyi
   TUT varyantın ana metriği; TUT alan kart yoksa artış 0 sayılır. Gürültülü (TUT almamış) farklar durma sayacını etkilemez.
3. **Tarihli ek — eşiği MDE'ye çek.** Eşik 1,0 → 2,0 puan (ρ=0.5 MDE alt ucu). Daha erken durma olasılığı artar.
4. **Tarihli ek — test temelli durma.** "Ardışık 2 turda hiçbir kart TUT almazsa → K5." (Eşik sayısı yerine kartların karar kuralı.)
Tasarımcı notu (karar değil): 2 ve 4 ön-kayıtlı TUT/ÖLDÜR kuralıyla en tutarlı olanlar; 1 en az müdahaleli.

### (b) valfs dengeli olduğu için önsel/eşik değişiklikleri sistematik cezalandırılıyor — tam-val'i ikincil raporlamak yeterli mi?
Bulgu (hata-analizi §5): OffE `val_fewshot` 100/100 dengeli, doğal önsel %19.3 OFF; train önseliyle olasılık düzeltmesi SetFit k=8'de
tam-val makro-F1'i **+7.9** artırırken valfs'i **−5.1** düşürüyor. Tur-1 kartları önsel/eşik kartı değil, ama H01–H03'ün OFF tahmin
oranını yan etki olarak değiştirmesi mümkün (özellikle H03'ün @USER silmesi) → üç kartta da tam-val makro-F1 ikincil metrik olarak
önceden yazıldı. Seçenekler:
1. **Yalnız ikincil raporlama (mevcut durum).** Karar valfs ile; tam-val her kartta raporlanır; A5/A8 önsel/eşik kartları K4'te açılmaz,
   makalede "seçim ölçüsü dengeli kümedir; önsel düzeltmeleri ölçemez" sınırlılığı yazılır.
2. **Tarihli ek — kart sınıfına özgü ikinci karar metriği.** Yalnız önsel/eşik/sınıf-ağırlığı kartları için, kart açılmadan önce
   ön-kayıtlı olarak tam-val makro-F1 (OffE 3.174 + TSAT 593 örnek, aynı 50 üçlü, aynı Wilcoxon kuralı) karar metriği olur; diğer
   kartlar valfs ile kalır. Kart sınıfının tanımı ekte sabitlenmelidir.
3. **Tarihli ek — ana metriği değiştir (valfs → tam val).** Ön-kayıt madde 1'i değiştirir (en ağır seçenek); OffE'de valfs ile tam-val
   koşum-düzeyi sıralama korelasyonu yalnız 0.70 (TSAT 0.97) olduğundan seçimleri değiştirebilir; ayrıca tam val OffE'de 3.174 örnek →
   değerlendirme süresi artar (koşum başı ≈ 22–35 s zaten dahil).
Tasarımcı notu (karar değil): 1 tur-1 için yeterli; 2 yalnız A5/A8 ailesi denenmek istenirse gerekir.

### Diğer onay notları (protokol değişikliği değil)
- **H01** yeni bir model indirir: `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr@7e10e2fb…` — HF API'de `gated: false`, Apache-2.0
  (2026-10-01) → hesap/lisans kabulü gerekmez; ağ erişimi gerekir.
- **H03** önişlemeyi değerlendirme metnine de uygular (id/etiket/bölme aynı). Protokol değişikliği sayılmadı; kullanıcı yine de teyit etsin.
- **"KULLANICI ONAYI GEREKİR (protokol/veri)" işaretli kart: YOK.** Üç kartın hiçbiri split, metrik veya veri seti değiştirmez.
  (İlk tur olduğu için üçü de genel ilk-tur onayına tabidir.)

---
---

# Tur 2

*hipotez-tasarimcisi · 2026-10-01 (H03 kuyruğu koşarken; **H03'ün hiçbir sonucuna bakılmadı**) · Tur-1 metni yukarıda değiştirilmedi.
Girdi: `sonuclar/karar-H01.md`, `karar-H02.md`, `sonuclar/tahlil-tur1.md` (§3 tamamlayıcılık, §4 Seçenek A/B, §6 açık riskler).
Konu.md tarihli ek 3a (durma: TUT almış varyantın Δ'sı) ve 3b (önsel/eşik kart sınıfı K4'te KAPALI) uygulanır.*

## Tur-1 durumu (şef kararları; burada yeniden verilmez)
| Kart | Karar | Δ_ana vs kök (`baseline_setfit_mmpnet` 0.5290) | p (tek yönlü) | Not |
|---|---|---|---|---|
| H01 gövde → emrecan | **TUT** | +3.80 (0.5670) | 3.2e-4 | ödünleşim: ECE +5.1 (val); Z2 (notr) öngörüsü tutmadı |
| H02 k-means seçim | **TUT** | +4.08 (0.5697) | 1.7e-4 | ön-kayıtlı bandın (−1…+3) üstünde, İNCELE eşiği (+7) altında; OffE k=8 −1.8 |
| H03 meta-belirteç silme | koşuyor | — (görülmedi) | — | bu tur planına girmez; aşağıdaki koşullu nota bakın |

**Ebeveyn:** kural (en iyi TUT, nokta tahmini) → **H02** (0.5697). H02 − H01 = +0.27 puan (p = 0.57, iki yönlü; doğrudan karşılaştırma
MDE ≈ 1.8) → **ayırt edilemez**; seçim gürültü içindedir ve makalede "H01 ve H02 eşdeğer" yazılır (tahlil §6 risk 1).
Durma sayacı (ek 3a): tur-1 artışı +4.08 ≥ 1.0 → sayaç 0.

## Sıra

| Sıra | Kart | Aile | Hedef | Beklenen Δ vs ebeveyn (H02) | MDE'ye göre | E[Δ \| TUT] | P(TUT) (öznel önsel) | Maliyet | Skor (puan/sa) | Makale değeri |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **H04** — birleşim (Seçenek A): ebeveyn H02, değişen yalnız gövde mmpnet → emrecan; k-shot dosyaları H02'ninkiyle birebir | A4 (H01'in manipülasyonu, H02 bağlamında) | kalan Z1 (URL FP 0.450), OffE k=8 zayıf hücresi, OffE k≥16 / TSAT k=8 bantları | −0.5…+3.0 (merkez +1.5) | **merkez MDE (≈1.8–2.5) altında**; güç merkezde ≈ %45–65 | ≈ +2.5 | ≈ 0.45 | 1.3–1.5 sa + yeni sarmalayıcı (dakikalar); indirme/seçim yok | ≈ 0.75–0.85 | Yüksek: 2×2 faktöriyel (EB, H01, H02, H04) bileşen katkısı ve etkileşim tablosu ek koşumsuz çıkar; nihai sistem adayı |

**Neden bu sıra / neden tek kart.**
- H04, tur-1'in iki TUT bileşenini M2'ye uygun biçimde (ayrı birleşim kartı, ebeveyn bir TUT varyantı, tek değişken) birleştiren
  **en saf** tasarımdır: H02'de ölçülmüş seçim dosyaları aynen kullanılır, değişen yalnız gövde → H01 kartıyla aynı "gövde etkisi"
  sorusu, örnek-sabit eşleştirmeyle.
- Seçenek B (ebeveyn H01 + emrecan gömmeli k-means) bu turda **kart değil**: seçimi H02'ninkiyle şans düzeyinde örtüşüyor (%12.8),
  H02'nin ölçülen seçim özelliklerini (kısa OFF, düşük positive-URL) tersine çeviriyor (tahlil §4b) → H02'nin TUT kanıtı aktarılamaz;
  ayrıca gövde + gövdeye bağlı seçim birlikte değişir. B, H04 TUT alırsa **H04 ebeveynli** tek değişkenli ablasyon/kart olur
  ("seçim gömmesi mmpnet → emrecan"; H04 Ablasyon (a)).
- E[Δ|TUT] ≈ +2.5: TUT ancak Δ ≳ MDE (≈1.8–2.5) bölgesinde olası; üst bant +3.0. P(TUT) ≈ 0.45: merkez +1.5'te güç %45–65,
  bant alt ucunda (≈0) güç ≈ α. Skor ≈ 0.45 × 2.5 / 1.4 sa ≈ 0.8 puan/sa.
- Tur-2'ye ikinci bir kart eklenmedi: tahlil §4d — MDE sınırındaki etkiler için iki karttan fazlası bütçeyi verimsiz harcar; diğer
  adaylar (tahlil §4c) ya K5 ablasyonu (H02 havuz/küme-içi rastgele), ya K4'te kapalı sınıf (önsel/eşik, ek 3b), ya da argmax'ı
  değiştirmediği için valfs'te ayırt edilemez (kalibrasyon) ya da tablo kapatıcı (A9).

**Bütçe (tur-2):** H04 ≈ 1.3–1.5 sa. K4 payı ≈ 9.6 sa; tur-1 ≈ 2.75 sa (H01 + H02) + H03 (≈ 1.3–1.5 sa, koşuyor) → kalan ≈ 5.4 sa;
H04 sonrası ≈ 3.9–4.1 sa (≈ 3 ızgara-eşdeğeri). Şef günlük bütçe sayacından doğrulamalı.

**Durma kuralı (ek 3a) bağlantısı:** H04 TUT → tur-2 artışı = Δ_ana (vs H02); H04 ÖLDÜR ve (koşullu) H03 taşıma kartı da yoksa/TUT
almazsa → tur-2 artışı 0, sayaç 1. Tur-3'te de artış < 1.0 olursa → K5.

## Koşullu not — H03 (sonucu görülmeden yazılmıştır; yalnız plan, kart değil)
- **H03 TUT alırsa:** tur-2 veya tur-3'te H03'ün manipülasyonunu (meta-belirteç silme) **o anki en iyi TUT ebeveynine** (H04 TUT
  alırsa H04, aksi hâlde H02) taşıyan ayrı bir kart yazılacak (M2: birleşim kartı, tek değişken). Kart, H03'ün kendi kararı ve
  tahlili (deney-tahlilci) okunduktan sonra yazılır; **şimdi yazılmadı**. Not: H01 ve H02 Z1'in büyük kısmını zaten azalttı
  (URL'li FP 0.61 → 0.40 / 0.45; tahlil §4c-1) — taşıma kartının beklenen etkisi bu kalan kütleye göre kurulmalı.
- **H03 ÖLDÜR / İNCELE alırsa:** bu sıralamaya "H03 kapandı çünkü …" satırı (karar dosyasına referansla) eklenir; tur-2 planı H04 ile sınırlı kalır.
- H03'ün sonucu H04'ün kararını, eşiklerini veya beklentisini **değiştirmez** (H04 ön-kayıtlıdır).

## Kapanmış / öldürülmüş kartlar (tur-2 itibarıyla)
- Öldürülen kart yok (H01, H02 TUT; H03 açık).
- Tur-2'de değerlendirilip kart açılmayanlar: Seçenek B (yukarıda; H04 ablasyonuna ertelendi) · kalibrasyon (H01 ECE ödünleşimi —
  valfs'te ayırt edilemez, K5 raporlama) · OffE k=4–8 önsel/eşik çözümleri (ek 3b, kapalı) · H02 ablasyonları (havuz 10·k → tüm sınıf,
  merkez-en-yakın → küme-içi rastgele; K5) · `intfloat/multilingual-e5-base` gövdesi (H01 TUT aldı; "query:" öneki ikinci değişken) ·
  A9 seed-ensemble (tablo kapatıcı).
- **"KULLANICI ONAYI GEREKİR (protokol/veri)" işaretli kart: YOK.** H04 split, metrik, veri seti değiştirmez; tur ≥ 2 ve bütçe içi
  olduğundan otomatik koşar (SKILL.md).

### Kapanış eki (şef, 2026-10-01 22:50 — H03 kararından sonra; yukarıdaki ön-kayıtlı metin değişmedi)
- H03 (A3, meta-belirteç silme) — **ÖLDÜR** (`sonuclar/karar-H03.md`: Δ_ana −0.35 puan, p = 0.73, 24/50). Kapandı çünkü belirteç kısayolu söküldü ama taşıdığı gerçek positive önseli de kayboldu (tahlil-tur1 §7d). **"H03'ün yeni ebeveyne taşınması" koşullu notu KAPANDI** (koşul "H03 TUT" tetiklenmedi; H02'de kalan Z1 kütlesi küçük, aynı sinyal kaybı beklenir). Ön-kayıtlı alt-grup öngörüleri (4/4 tuttu) K5/makalede dayanıklılık bulgusu olarak raporlanır (M9).

---
---

# Tur 3 (TASLAK — H04 kararı bekleniyor)

*hipotez-tasarimcisi · 2026-10-01 (H04 kuyruğu koşarken; **H04'ün hiçbir sonucuna bakılmadı, `runs/` okunmadı**) · Tur-1 ve tur-2 metni
yukarıda değiştirilmedi. Girdi: H01–H04 kartları, `sonuclar/tahlil-tur1.md` (§2–§4, §6–§8), `sonuclar/hata-analizi.md` §9 (kalan hata kütlesi),
kütüphane, `notlar/literatur-cipa.md`. Konu.md tarihli ek 3a (durma) ve 3b (önsel/eşik kart sınıfı KAPALI) uygulanır.
Kart dosyaları: **Dal-T → `H05a.md`, `H06a.md`; Dal-Ö → `H05b.md`, `H06b.md`** (hepsinin ilk satırı "DURUM: TASLAK — şef H04 kararından
sonra dalı seçip damgalar"). Sonek a/b DALI gösterir (a = Dal-T, b = Dal-Ö), düzeltme değildir. Şef H04 kararından sonra bir dalı damgalar;
seçilmeyen dalın iki dosyası "KAPANDI — dal seçilmedi" alır ve id'leri yeniden kullanılmaz. Sonraki yeni kart id'si **H07**.*

## Bağlam
- **Tur-2 durumu:** H04 koşuyor (sonuç görülmedi). H03 ÖLDÜR (kapanış eki yukarıda).
- **Bütçe:** H04 sonrası K4'e kalan ≈ **3.2 GPU-sa** (şef); TTC baseline (8.7 sa) ve K5 (≈ 6 sa) ayrılmış, dokunulmaz. Kart başına
  ≈ 1.3–1.55 sa → **tur-3 en çok 2 kart** (≈ 2.7–3.05 sa). Geriye ≈ 0.15–0.5 sa kalır → **tur-4 sığmaz**: tur-3 fiilen K4'ün son turudur;
  bütçe kuralı gereği tur-3'ten sonra K5 (kullanıcı bütçeyi uzatmazsa). Bir kart `-v2` yeniden koşumu gerektirirse ikinci kart sığmayabilir →
  sıra önemlidir (aşağıda).
- **Durma kuralı (ek 3a):** *Dal-T* — tur-2 artışı = Δ_H04 (≥ 1.0 → sayaç 0, < 1.0 → 1). *Dal-Ö* — tur-2 artışı 0 → sayaç 1; tur-3'te
  Δ_ana ≥ 1.0 olan bir TUT yoksa sayaç 2 → K5. İki dalda da bütçe tur-3'ten sonra K5'i zorunlu kılar; sayaç ayrıca raporlanır.
- **Karar istatistiği:** tur-1/2 ile aynı (50 eşleştirilmiş üçlü, tek yönlü Wilcoxon p < 0.05 ve Δ > 0 → TUT; kart eşiği/hücre tavanı → İNCELE;
  SOTA tavanı → KIRMIZI). Her kartta `scripts/k4_karar.py` komutu `--incele`/`--tavan` değerleriyle birebir yazıldı.
- **MDE:** doğrudan (ebeveyn TUT varyant) karşılaştırmaların tek yönlü MDE'si ≈ **1.8–2.5 puan** (tahlil §3). Dört kartın da merkez beklentisi
  bunun **altında** → P(TUT) düşük; skorlar tur-1/2'nin (0.75–0.9 puan/sa) belirgin altında (0.14–0.30). **Azalan getiri açıkça kabul edilir;**
  kartların ikinci değeri makale tablolarıdır (encoder tablosu, seçim mekanizması, tek-model sistem).
- **Çoklu karşılaştırma:** turda 2 kart, her biri α = 0.05 tek yönlü; aile düzeltmesi yok (tur-1 ile tutarlı) → makalede beyan.
- **Kapalı sınıflar (kart yapılmadı):** önsel/eşik/sınıf-ağırlığı/önsel-oranlı örnekleme (ek 3b); test kümesine bakan her seçim; split/metrik/veri
  seti değişikliği; TTC'ye dokunan her şey (ön-kayıt: TTC yalnız K5 doğrulaması).

## Dal-T — H04 TUT → ebeveyn `H04_setfit_emrecan_h02sec`

| Sıra | Kart | Aile | Değişen tek şey | Hedef (ölçülmüş zayıflık) | Beklenen Δ vs H04 | MDE'ye göre / güç | E[Δ \| TUT] | P(TUT) (öznel) | Maliyet | Skor (puan/sa) | İNCELE / hücre tavanı | Makale değeri |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **H05a** | A4 | gövde emrecan → `intfloat/multilingual-e5-base@d1287505` (XLM-R tokenizer, Normalize, "query: " öneki checkpoint sözleşmesi olarak); H02 seçim dosyaları birebir | TSAT notr (val F1 0.34–0.37), OffE k=4–8 bandı, OffE k=8 hücresi (hata-analizi §9) | −2.5…+2.0 (merkez ≈ 0) | merkez MDE altında; güç merkezde ≈ α, +2.0'da %64–87 | ≈ +2.3 | ≈ 0.13 | 1.4–1.55 sa + 1.1 GB indirme (MIT, gated değil) | ≈ 0.20 | +0.05 / +0.10 | Yüksek: örnek-sabit **üç-gövde encoder tablosu** (mmpnet H02 · emrecan H04 · e5 H05a) = katalog strateji 2 |
| 2 | **H06a** | A10 | k-means seçim gömmesi mmpnet → emrecan (gövde emrecan sabit; = Seçenek B, H04 Ablasyon (a)) | k≤8 kalan varyans, OffE k=8 (mmpnet-tipik kısa OFF arızası); ters risk Z4/Z1 ölçülü (tahlil §4b) | −2.0…+1.5 (merkez ≈ −0.25) | merkez < 0; +1.5'te güç %44–67 | ≈ +2.0 | ≈ 0.10 | 1.3–1.45 sa; indirme yok; emrecan train önbelleği (dakikalar) | ≈ 0.14 | +0.05 / +0.10 | Orta-yüksek: **tek-model sistem**; seçim-uzayı × gövde sorusu; TUT → K5 TTC'deki mmpnet önbellek borcu kalkar |

**Neden bu sıra.**
- **H05a önce:** skor daha yüksek (0.20 vs 0.14) ve ÖLDÜR alsa bile makaleye örnek-sabit üç-gövde karşılaştırması verir (aynı 50 örnek kümesinde
  üç farklı gövde — tur-1/2'de yalnız iki gövde vardı). Merkez 0'dır çünkü tek çıpa nitel (TR-MTEB: E5 varyantları genel ortalamada önde; sayısal
  tablo çıkarılamadı) ve iki yönlü ters risk var (XLM-R tokenizer'ın Türkçe dezavantajı; Normalize/önek). Kartın "önek = checkpoint sözleşmesi"
  sınıflaması tur-1 kararından (önek = ikinci değişken) sapmadır — açıkça yazıldı, ayrı etkisi Ablasyon (a); **şef reddederse H05a açılmaz ve
  Dal-T yalnız H06a ile koşar.**
- **H06a ikinci:** H04 kartının önceden yazılmış ablasyon önceliği ((a) > H02-(c) > H01-(a)) bu manipülasyonu ilk sıraya koyar; ölçülmüş bileşim
  ters riski (uzun OFF, yüksek positive-URL payı) merkez beklentiyi sıfırın altına çeker → skor düşük. Değeri pratik (tek model; K5 borcu) ve
  mekanizma (kapsama tezi: öngörü (3)).
- **Operasyonel istisna:** H05a'nın indirmesi başarısız olursa (ağ) sıra değişir: H06a önce koşar (indirme gerektirmez).

## Dal-Ö — H04 ÖLDÜR veya İNCELE → ebeveyn `H02_setfit_mmpnet_kmeans` (0.5697)

| Sıra | Kart | Aile | Değişen tek şey | Hedef (ölçülmüş zayıflık) | Beklenen Δ vs H02 | MDE'ye göre / güç | E[Δ \| TUT] | P(TUT) (öznel) | Maliyet | Skor (puan/sa) | İNCELE / hücre tavanı | Makale değeri |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **H05b** | A4 | gövde mmpnet → `intfloat/multilingual-e5-base@d1287505` (**tokenizer aynı**: XLM-R 250k; değişen ağırlıklar + Normalize + "query: " öneki); H02 seçim dosyaları birebir | H02'de kalan Z1 (URL FP 0.450 vs H01 0.404), TSAT negative/positive ayrımı, OffE k=8 (0.609), TSAT notr | −1.5…+3.0 (merkez ≈ +0.5) | merkez MDE altında; güç merkezde %13–17, +3.0'da %91–99 | ≈ +2.5 | ≈ 0.18 | 1.4–1.55 sa + 1.1 GB indirme (MIT, gated değil) | ≈ 0.30 | +0.07 / +0.14 (H04 ile aynı ebeveyn, aynı tür değişiklik) | Yüksek: H02-seçimli encoder tablosu (mmpnet · emrecan[H04] · e5); "seçim üzerine gövde değişimi" bulgusunun ikinci örneği |
| 2 | **H06b** | A10 | k-means temsilci kuralı merkez-en-yakın → küme-içi rastgele (kümeler, havuz, gömme, gövde H02 ile aynı; = H02 Ablasyon (c)) | OffE k=8 arızası (aşırı tipik kısa OFF; std ×1.77), positive temsilcilerde check-in payı artışı (0.145 → 0.209) | −2.0…+1.5 (merkez ≈ −0.3) | merkez < 0; +1.5'te güç %44–60 | ≈ +2.0 | ≈ 0.10 | 1.4–1.5 sa; indirme yok; önbellek hazır | ≈ 0.14 | +0.05 / +0.10 | **Yüksek (mekanizma):** H02'nin kazancı tipiklikten mi kapsamadan mı — tahlil §6 risk 2'nin istediği ablasyon; Pecher ve ark. ile ayrışmanın açıklaması |

**Neden bu sıra.**
- **H05b önce:** dört adayın en yüksek skoru (0.30). Beklenti dal koşuluna bağlı olarak önceden kuruldu: H04 kartının merkezi (+1.5) bu dalda
  1 puan aşağı (+0.5) çekildi, çünkü "H04 TUT almadı" koşulu, H02 seçimi üzerine gövde değişiminin MDE üstü katkısının olası olmadığına dair
  önceden belirlenmiş kanıttır; **H04'ün sayısı kullanılmadı.** e5, mmpnet ile tokenizer ve XLM-R başlangıcını paylaşan tek aday olduğundan
  H04'ün "tokenizer + uzay" uyumsuzluğundan tokenizer kısmını taşımaz (uzay uyumu ölçülmedi — yorum).
- **H06b ikinci:** skor düşük (ÖLDÜR beklenen sonuç), ama tez ailesinin (A10, kütüphane 1.8 birinci aile) mekanizma kartıdır; kartta yazılı
  "okuma tablosu" her sonucu makaleye çevirir. Seçim dosyaları koşumdan önce üretilir ve `--kural merkez` ile H02'nin 50 dosyası yeniden üretilerek
  kod yolu doğrulanır.
- **H04 İNCELE alt-durumu:** orkestratör talimatıyla ebeveyn yine H02'dir. İNCELE soruşturması H04'ü sonradan "gerçek etki" diye temize çıkarırsa
  dal değişikliği şefin/kullanıcının kararıdır; bu kartların beklentileri o durumda yeniden yazılmaz (yeni kart gerekir).

## Açılmayan adaylar (iki dal için) ve neden
1. **Önsel/eşik/sınıf-ağırlığı/önsel-oranlı örnekleme (A5/A8)** — ek 3b ile K4'te kapalı. Kalan en büyük OffE kütlesi (OFF kesinliği ≤ 0.37,
   OFF aşırı tahmini; hata-analizi §9 (iii)) bu yüzden hedeflenemiyor → makalede sınırlılık.
2. **Self-training / pseudo-label (A10, etiketsiz train havuzu)** — etiketsiz train metni kullanmak az-örnekli veri rejimini değiştirir →
   **protokol/veri: KULLANICI ONAYI GEREKİR**; FT rakibine eşit hak gerekir (M3); maliyet ≈ 2–3 ızgara-eşdeğeri > kalan bütçe. Bu turda çıpa aranmadı.
3. **Daha güçlü Türkçe-özel gömme gövdeleri** — `newmindai/TurkEmbed4STS@813afca0` (HF API: gated değil; **lisans belirtilmemiş**; gte-multilingual
   tabanlı, `trust_remote_code` özel kod; 305M) ve `trmteb/turkish-embedding-model@b4f74908` / `trmteb/turkish-embedding-model-fine-tuned@9156a7bb`
   (gated değil; 110.6M; BERTurk-uncased tabanlı; **lisans belirtilmemiş**; TR-MTEB yazarlarının modelleri) → lisans belirsizliği nedeniyle
   **KULLANICI ONAYI GEREKİR**; bütçe iki kartla dolu olduğundan sıranın sonunda, açılmadı. Kullanıcı lisansı onaylar ve bütçe uzatılırsa trmteb modeli
   Dal-T'de H05a'nın alternatifidir (Türkçe tokenizer korunur; önek gerekmez).
4. **`BAAI/bge-m3`, `intfloat/multilingual-e5-large`, LaBSE** — ≥ 470M parametre; 4 GB GPU'da SetFit gövde eğitimi riskli; e5-base aynı ailenin sığan sürümü.
5. **H02-(a) havuz 10·k → tüm sınıf** — seed yalnız KMeans tohumunu belirler; seçimler seed'ler arasında büyük ölçüde örtüşür → ön-kayıttaki
   "her seed yeniden çekilen örnek alt kümesi" varsayımı zayıflar; K5 ablasyonu. **H02-(b) TF-IDF gömme** — çıpa yok; K5.
6. **H01-(a) ham BERTurk, H01-(b) eğitilebilir sözcük gömmesi** — ablasyon (beklenen ≤ 0 / ± küçük); K5.
7. **Dal-T'de küme-içi rastgele (H06b'nin H04 ebeveynli karşılığı)** — Dal-T'nin ikinci yuvası H06a'ya verildi (H04 ablasyon önceliği, tek-model
   sistem, K5 borcu); K5 ablasyonu.
8. **Dal-Ö'de "seçim gömmesi mmpnet → emrecan, gövde mmpnet"** — §4b ters bileşim + gövde-uzayı uyumsuzluğu → en düşük P(TUT); açılmadı.
9. **Dal-Ö'de Seçenek B'yi H01 ebeveyniyle açmak** — kural ebeveyni H02 olarak belirler; H01–H02 eşdeğer olsa da sonuç beklenirken ebeveyn
   değiştirmek çatallanan yoldur. Şef/kullanıcı isterse ayrı kart (H07) olarak yazılır.
10. **A3 artırma (Türkçe EDA, geri çeviri), morfolojik önişleme** — çıpa §5 satır 3–4: 0…+2 / −2…+1 → MDE altı.
11. **Çift sayısı R / kayıp türü (A11)** — çıpa §5 satır 5: < 2 puan; R = 20 makale protokolü.
12. **Başlık değişimi (LR → prototip/kosinüs sınıflandırıcı, A6)** — çıpa çelişkili ve görsel alandan (Tian ve ark. 2020 ECCV: donmuş gömmede
    LR ≥ en-yakın-komşu; Chen ve ark. 2019 ICLR: kosinüs sınıflandırıcı > doğrusal); SetFit'te ölçüm yok → açılmadı.
13. **Kalibrasyon** (H01 ECE ödünleşimi) — argmax değişmez, valfs'te ayırt edilemez → K5 raporlama.
14. **A9 seed-ensemble** — tablo kapatıcı. **H03 taşıma** — kapandı (yukarıdaki kapanış eki).

## Tur-3 sonrası kurallar (önceden yazılır)
- Aynı dalda **iki kart da TUT** alırsa: birleşim kartı için bütçe yok → K4 kazananı = Δ_ana nokta tahmini yüksek olan TUT; iki varyantın
  doğrudan farkı MDE altındaysa makalede "eşdeğer" yazılır. Hiçbiri TUT almazsa K4 kazananı dalın ebeveynidir (Dal-T: H04, Dal-Ö: H02).
- K4 kazananı K5 için dondurulur (ön-kayıt madde 3); K5 TTC borcu kazanana göre: H02/H04/H05a/H05b/H06b → TTC train'de mmpnet seçim önbelleği;
  H06a → yalnız emrecan önbelleği (yalnız train; val/test'e dokunulmaz).
- **Önerilen tur-3 planı (şef/kullanıcı seçer):** (Önerilen) seçilen dalın iki kartı sırayla, seri (≈ 2.7–3.05 sa ≤ 3.2 sa). (Tasarruflu) yalnız
  sıra-1 kartı (≈ 1.5 sa); kalan ≈ 1.7 sa `-v2`/teşhis payı veya kullanıcı kararıyla K5 ablasyonlarına (ör. H06b'nin mekanizma sorusu Dal-T'de).

## Onay notları
- **"KULLANICI ONAYI GEREKİR (protokol/veri)" işaretli kart: YOK.** Dört kartın hiçbiri split, metrik veya veri seti değiştirmez; tur ≥ 2 ve
  bütçe içi → dal damgalandıktan sonra otomatik koşabilir (SKILL.md).
- **H05a/H05b** yeni model indirir: `intfloat/multilingual-e5-base@d128750597153bb5987e10b1c3493a34e5a4502a` — MIT, HF API `gated: false`
  (2026-10-01), özel kod yok → hesap/lisans kabulü gerekmez; ağ erişimi gerekir.
- **Şef denetimi istenen tek sınıflama:** H05a/H05b'de "query: " önekinin checkpoint sözleşmesinin parçası sayılması (tur-1'de "ikinci değişken"
  notu vardı). Reddedilirse ilgili kart açılmaz (Dal-T → yalnız H06a; Dal-Ö → yalnız H06b).
- Onay gerektiren adaylar (açılmadı, sıranın sonunda): self-training (protokol/veri), TurkEmbed4STS ve trmteb modelleri (lisans belirtilmemiş).

### Tur-3 dal eki (şef, 2026-10-02 00:50 — H04 kararından sonra; yukarıdaki metin değişmedi)
- H04 **TUT** (`sonuclar/karar-H04.md`: Δ_ana +1.89, p=0.0017, 37/50) → **Dal-T seçildi**: H05a → H06a koşulur. **H05b, H06b KAPANDI — dal seçilmedi** (id yeniden kullanılmaz).


### K4/K5 kapanış eki (şef, 2026-10-03 23:35; yukarıdaki ön-kayıtlı metin değişmedi)
- Tur-3 (Dal-T): **H05a ÖLDÜR** (`sonuclar/karar-H05a.md`, Δ −6.05; teşhis: kurulum hatası yok, e5 anizotropisi) · **H06a İNCELE** (`karar-H06a.md`, Δ +1.74, p=0.039, OffE k=2 hücre tavanı +0.114; teşhiste hata yok; kullanıcı kararıyla TUT-eşdeğeri SAYILMADI → Sınırlılıklar). H05b/H06b KAPANDI (dal seçilmedi).
- K4 bütçe payı bitti (3 tur / 8). **Nihai sistem H04** (kullanıcı, 2026-10-02 07:40). K5: TTC val GENELLEŞTİ (+2.82, p=7.3e-4); test (225 koşum, bir kez) — çıkış **A — GEÇTİ** (kullanıcı, 2026-10-03).

---
---

# K5 sonrası keşifsel (2026-10-22) — ANA SİSTEMİ DEĞİŞTİRMEZ

*hipotez-tasarimcisi · 2026-10-22 · Kaynak: konu.md TARİHLİ EK 2026-10-22 (kullanıcı kararı "a"; dış eleştiri §A ve §B). Yukarıdaki ön-kayıtlı metin
değişmedi. **Bu dosya Edit aracı olmadığı için tümüyle yeniden yazıldı. Önceki metin Read çıktısından birebir kopyalandı ve yalnız bu bölüm
eklendi.***
- **Görülme durumu:** H04'ün ve rakiplerin test sonuçları ekip tarafından görülmüştür. **H06a ve H07 için hiçbir test sonucu yoktur.**
- **Ana sistem H04 kalır.** Bu bölümdeki kartlar seçim yapmaz. Test kümesine bakarak seçim yasaktır (ön-kayıt madde 4).

| Sıra | Kart | Soru (eleştiri) | Birincil karşılaştırma | Beklenen (merkez; aralık) | "Kazanç" türü | Maliyet (GPU-sa) | Değer / sa | Kullanıcı onayı |
|---|---|---|---|---|---|---|---|---|
| 1 | **H06a-K5S** — H06a test kipi (OffE+TSAT 50 + TTC 25) | §B: tek-model mimari neden ana yöntem değil | H06a − H04, test makro-F1, 50 üçlü | +0.6; −1.5…+2.5 (OffE k=2 +12; TSAT k=16 < 0; TTC 0 ± 2) | Hakem itirazını kapatan keşifsel tablo. Seçim değeri yok | ≈ 4.4 (üst 7.3) | Yüksek: tasarım riski yok, sonucu ne olursa olsun Tartışma alt bölümünü tamamlar | E2 ile alındı |
| 2 | **H07** — etiketsiz soğuk başlangıç (H07 + R kontrol + H07T tamamlama) | §A: "10k etiketli havuz paradoksu" (P-002) | K1: H07 − H01 (valfs, K4 kuralı). K2: H07 − R (eşit gerçek bütçe) | K1 −5 (−9…−1; P(TUT) ≈ 0.01). K2 +0.5 (−3…+3). Testte (doğal önsel) K1 −2 | Eşit-etiket-bütçesi panelini kuran ölçüm. P-002'nin doğrulanması ya da çürütülmesi | ≈ 8.1 (tavan 10; önceden sabit kırpma sırası) | Yüksek: eleştirinin "en kritik" maddesi. Tek ölçülebilir yanıt | E3 ile alındı. **Ek teyit: H01'in test kipi (50 koşum)** |

**Neden bu sıra.**
- **H06a-K5S önce:** Kod ve seçim dosyaları hazır (K4 ve K5_H06a_ttc). Mekanik risk en düşük. OffE/TSAT bölümü (≈ 0.55 sa) aynı zamanda test kipinin bit-bit kapısını yeniden sınar.
- **H07 ikinci:** Yeni seçim kodu (A0) ve etiket-körlük denetimleri gerektirir. A0 CPU'da H06a-K5S koşarken hazırlanabilir. CPU yükü yalnız süreyi etkiler, sonucu etkilemez.
- **Önerilen GPU seri sırası:**
  1. H06a-K5S OffE+TSAT
  2. H07 A1–A3 (OffE+TSAT val ve test)
  3. H06a-K5S TTC
  4. H07 A4 (TTC)
- Bu sırada uzun TTC kuyrukları sona kalır, gece koşabilir. Bütçe aşılırsa H07'nin önceden yazılmış kırpma sırası uygulanır.
- **Toplam ≈ 12.5 GPU-sa / 20 sa keşifsel bütçe.** E1 (çevrimdışı duman) ihmal edilebilir. Kalan ≈ 7 sa isteğe bağlı E4'e (10 seed duyarlılık) ayrılır.
- **Skor notu:** Bu kartlar ana metriği artırmak için değil, hakem itirazlarını önceden yazılmış ölçümle yanıtlamak için var. "Beklenen kazanç × olasılık / maliyet" burada makale değeri üzerinden okunur. İkisi de sonucu ne olursa olsun bir tablo verir (M9).

**Kapanmış kartlara referans (bu bölümün dayanağı).**
- H03 öldü, çünkü kısayol söküldü ama gerçek önsel de gitti.
- H05a öldü, çünkü e5'in anizotropisi var (kurulum hatası yok).
- H06a İNCELE'de kaldı: tavan aşımı ebeveynin deterministik çöküşünden geldi, teşhiste hata çıkmadı ve kullanıcı kararıyla TUT-eşdeğeri sayılmadı. **H06a-K5S bu kararı değiştirmez, yalnız testte ölçer.**
- H05b ve H06b dal seçilmediği için kapandı.
- **Id'ler:** "H06a-K5S" kullanıcı tarafından adlandırılmış keşifsel bir alt karttır, H06a id'sini yeniden kullanmaz. H07, tur-3'te ayrılmış sıradaki yeni id'dir. Bir sonraki yeni kart **H08** olur.

**Onay notları.**
- **Kullanıcı teyidi gerekir:** H07'nin A3'ünde **H01 test kipinde koşulur** (50 koşum, ≈ 0.55 sa). H01 test kümesine ilk kez maruz kalır. Tarihli ek E3 bunu açıkça saymıyor.
- **Bilgi:** Bit-bit şartı (H06a OffE/TSAT ve H01) yerel GTX 1650 + `env/.venv` gerektirir. Colab L4'te bit-bit üretim beklenemez.
- **"KULLANICI ONAYI GEREKİR (protokol/veri)" işaretli yeni kart: YOK.** İki kart da split, metrik ve veri setini değiştirmez ve tarihli ek 2026-10-22 kapsamındadır.
