# K3.5 — Rakibin Hata Analizi (OffensEval-TR + TSATweets, val/val_fewshot)

*deney-tahlilci (mod: hata-analizi; general-purpose ajan rol dosyasıyla) · 2026-10-01 · yalnız CPU, mevcut `runs/` çıktıları*

**Kapsam ve kilitler.** 100 baseline koşumu (2 yöntem × 2 set × k∈{2,4,8,16,32} × seed 0–4), hepsi `.done rc=0`.
Yetim `20261001-041953_baseline_setfit_mmpnet_tsat_k16_s3` (rc=96, metrics yok) dışlandı; yerine `20261001-042329_…_s3` sayıldı.
TTC-3600'a bakılmadı (ön-kayıt madde 2). Test bölmesi okunmadı; `leaderboard.csv`'deki kapı B `rep_*` sütunlarına bakılmadı.
`metrics.json` ile `preds_val.jsonl`'dan yeniden hesaplanan valfs makro-F1 farkı = 0.0 (100/100 koşum).

**Tekrar üretim:** `env/.venv/Scripts/python.exe scripts/analiz_hata_kirilim.py` (≈3 dk CPU; K5'te `--onek <kazanan> --cikti-onek kazanan_kirilim`)
ve `scripts/analiz_leaderboard_hucre.py` (leaderboard.md'ye hücre tablosu ekler). Leaderboard:
`SK/leaderboard.py --kok WS --metrik valfs_macro_f1 --yon max --baseline YOK_hucre_bazli` (varyant-bazlı; Δ sütunu anlamsız olduğu için baseline verilmedi).

Çıktılar (`sonuclar/`): `leaderboard.md/csv` · `hata_kirilim_hucre.csv` (hücre özeti, sınıf-F1, çökme, ECE, süre) ·
`_eslesik.csv` (SetFit−FT eşleştirilmiş) · `_kshot.csv` (örnek denetimi) · `_sinif.csv` · `_karisiklik.csv` · `_kisayol.csv`
(URL/@USER/emoji/check-in/uzunluk) · `_valvs.csv` · `_mde.csv` · `_onsel.csv` (önsel tanısı) · `_ozet.json`.

---

## 1. k-eğrisi: SetFit (paraphrase-multilingual-mpnet) vs BERTurk FT — valfs makro-F1, ort ± std (n=5)

| set | k | SetFit | FT | Δ (S−F) | SetFit önde (seed) | Wilcoxon p (n=5) | yöntemler arası r |
|---|---|---|---|---|---|---|---|
| OffE | 2 | 0.469 ± 0.099 | **0.565 ± 0.038** | −9.5 | 1/5 | 0.19 | 0.24 |
| OffE | 4 | **0.569 ± 0.074** | 0.527 ± 0.078 | +4.2 | 4/5 | 0.44 | 0.14 |
| OffE | 8 | **0.627 ± 0.037** | 0.549 ± 0.070 | +7.8 | 5/5 | 0.0625 | 0.69 |
| OffE | 16 | **0.625 ± 0.052** | 0.595 ± 0.065 | +3.0 | 4/5 | 0.19 | 0.81 |
| OffE | 32 | 0.650 ± 0.018 | 0.653 ± 0.032 | −0.4 | 2/5 | 1.0 | −0.66 |
| TSAT | 2 | **0.378 ± 0.084** | 0.300 ± 0.042 | +7.8 | 4/5 | 0.13 | 0.00 |
| TSAT | 4 | **0.408 ± 0.069** | 0.371 ± 0.057 | +3.7 | 3/5 | 0.31 | 0.66 |
| TSAT | 8 | **0.495 ± 0.064** | 0.422 ± 0.028 | +7.3 | 5/5 | 0.0625 | 0.17 |
| TSAT | 16 | **0.524 ± 0.020** | 0.493 ± 0.036 | +3.0 | 5/5 | 0.0625 | 0.18 |
| TSAT | 32 | 0.545 ± 0.016 | **0.576 ± 0.018** | −3.1 | 0/5 | 0.0625 | 0.23 |

- Havuzlanmış (25 (k,seed) çifti): **TSAT S−F +3.75 puan, Wilcoxon p=0.020** (17/25); **OffE +1.0 puan, p=0.29** (16/25).
- Ana metrik (ön-kayıt: 10 hücre eşit ağırlık): **SetFit 0.5290, FT 0.5052**.
- **Kesişim:** iki sette de 16 < k* ≤ 32 (TSAT'ta k=32'de FT 5/5 seed'de önde). OffE k=2'de FT önde (aşağıda §3: FT'nin
  OFF-ağırlıklı tahmini dengeli valfs'te ödüllendiriliyor; tam val'de fark −2.1 puana iner ve FT k=2 tam-val makro-F1 0.442,
  hep-NOT tabanı 0.447'nin altında).
- **k-shot örnek denetimi (`_kshot.csv`):** aynı (set,k,seed)'de iki yöntem **birebir aynı örnekleri aynı sırayla** kullanıyor
  (50/50); k kümeleri iç içe (k=2 ⊂ 4 ⊂ … ⊂ 32, 40/40); seed'ler arası örtüşme en çok 0–6 örnek (TSAT k=32'de 6/96). Yani
  eşleştirme geçerli ve k-eğrisi aynı seed içinde iç içe kümelerle ölçülüyor.
- n=5 ile iki yönlü Wilcoxon'un **alabileceği en küçük p = 0.0625** → hücre başına p<0.05 **imkânsız**; TUT/ÖLDÜR kararları
  ön-kayıttaki gibi (set,k,seed) üçlüleri üzerinden havuzlanmalı (n=50).
- Monotonluk: FT OffE k=2→4 düşüş −3.8 puan (çıpa §5 "≥3 puan monotonluk ihlali → teşhis" eşiğinde) — seed std'si (0.04/0.08)
  içinde; mekanizması §3'te (k=2'de FT'nin uzunluk/önsel güdümlü OFF tahmini). SetFit OffE k=8→16 düz (−0.2).

## 2. Seed varyansı

- En büyük std: SetFit OffE k=2 **0.099**, SetFit TSAT k=2 0.084, FT OffE k=4 0.078, SetFit OffE k=4 0.074, SetFit TSAT k=4/8
  0.069/0.064. SetFit std'si k≤8'de 0.037–0.099, k≥16'da 0.016–0.052 (TSAT k=16'dan sonra ≤0.02).
- **Kaynak:** aynı seed iki yöntemde aynı örnekleri kullandığı hâlde yöntemler arası seed korelasyonu düşük
  (valfs r ort. ≈0.25; yalnız OffE k=8/16'da 0.69/0.81, TSAT k=4'te 0.66; OffE k=32'de −0.66). → Varyansın büyük kısmı
  "hangi örnekler seçildi"den çok **yöntem-içi** (FT optimizasyonu; SetFit'te çift örnekleme + LR başlığı) kaynaklı; ancak
  §4'teki URL bulgusu SetFit'te örnek seçiminin belirli bir hata türünü sistematik sürdüğünü gösteriyor (ρ=0.60).
- Değerlendirme gürültüsü (örnek-bootstrap, `_ozet.json`): tek koşum valfs makro-F1 SE ≈ **3.4 puan (OffE)**, **2.8 (TSAT)**;
  aynı seed SetFit−FT farkının SE'si 4.3 / 3.5 puan. Seed std'sinin önemli kısmı yalnız 200/300 örneklik ölçüm gürültüsüdür.
- Bit-bit aynı seed: **0**. Yakın vaka: FT OffE k=2 seed 0 ve 3 valfs makro-F1 birebir aynı (0.53342), **farklı** k-shot
  örnekleriyle; valfs tahminleri 196/200 aynı, tam val farklı (0.3686 / 0.3735) → seed bağlama hatası değil, FT k=2'nin
  girdiden büyük ölçüde bağımsız (önsel/uzunluk güdümlü) karar verdiğinin işareti.

## 3. Sınıf bazlı (karışıklık: `_karisiklik.csv`, toplam 5 seed)

**OffensEval — OFF azınlık sınıfı.** Dengeli k-shot (1:1) → doğal önselli val'de (OFF %19.3) iki yöntem de OFF'u aşırı tahmin ediyor:

| k | FT tahmin OFF oranı (val) | FT OFF P / R (val) | SetFit tahmin OFF | SetFit OFF P / R (val) |
|---|---|---|---|---|
| 2 | 0.62 | 0.23 / 0.73 | 0.58 | 0.24 / 0.67 |
| 8 | 0.43 | 0.27 / 0.55 | 0.51 | 0.28 / 0.72 |
| 32 | 0.44 | 0.31 / 0.70 | 0.47 | 0.31 / 0.76 |

OFF F1 tam val'de 0.33–0.44 (valfs'te 0.53–0.68); **OFF kesinliği hiçbir hücrede 0.32'yi geçmiyor**. Hata kütlesi OFF yanlış-pozitiflerinde.
- **Tek sınıfa çökme** (valfs'te tahminlerin >%90'ı tek sınıf): **yalnız SetFit OffE k=2, 2/5 seed** (seed 3: %98 OFF,
  seed 4: %92 OFF; tam val'de 1/5). FT'de 0/50 (beklenen FT k=2/4 çökmesi gözlenmedi). FT k=2 çökmüyor ama seed'lerin 2'sinde %78 OFF.
- TSAT FT k=2 **girdiye kayıtsız**: karışıklık satırları neredeyse özdeş (gerçek negative/notr/positive için tahmin
  negative 0.52/0.50/0.48) → valfs 0.300 < 1/3 (şans düzeyi). TSAT FT k=4 de benzer (Cramér V 0.12–0.23).

**TSATweets — notr çukuru ve positive çekicisi.** notr en zayıf sınıf (tam val F1: SetFit 0.19→0.39, FT 0.26→0.40, k=2→32).
SetFit'te notr→positive (k=2..32: 0.45, 0.47, 0.37, 0.35, 0.31) notr→negative'den (0.35, 0.23, 0.28, 0.18, 0.19) büyük;
negative→notr 0.23–0.37. Yani "negative/notr karışması" var ama **notr'un positive'e kaçışı daha büyük** — bu §4'teki URL/check-in
kısayoluyla örtüşüyor (val notr'un %30'u URL içeriyor).

## 4. Kısayol / alt-grup kırılımı (tam val; `_kisayol.csv`)

**TSATweets URL → positive (ölçüldü, güçlü).** Val'de URL'li tweet'lerin %48.5'i positive, URL'sizlerin %19.4'ü.

| k | SetFit: URL'li → tahmin positive | URL'siz → positive | FT: URL'li → positive | URL'siz → positive |
|---|---|---|---|---|
| 2 | **0.71** | 0.30 | 0.21 | 0.18 |
| 8 | **0.67** | 0.23 | 0.50 | 0.24 |
| 32 | **0.66** | 0.21 | 0.66 | 0.25 |

- Positive OLMAYAN URL'li tweet'lerde yanlış-positive oranı: **SetFit 0.61 vs URL'siz 0.22**; FT 0.42 vs 0.21 (25 koşum ort.).
- Nedensellik izi: SetFit'te k-shot positive örneklerindeki URL oranı ile (URL'li − URL'siz) yanlış-positive farkı arasında
  **Spearman ρ=0.60, p=0.0014 (n=25)**; FT'de ρ=0.23, p=0.28. SetFit kısayolu k=2'den itibaren taşıyor, FT k≥16'da ediniyor.
- **Check-in kalıbı** ("(@ yer)", "I'm at"; train positive %21, negative %4): SetFit tahmin positive 0.79–0.84 (gerçek 0.47),
  alt-grup makro-F1 0.23–0.34 (genel 0.37–0.52); FT k=16'da 0.87.
- **Emoji kaybı ("??", val 72 tweet):** makro-F1 tüm hücrelerde düşük: SetFit 0.32–0.45 vs 0.38–0.53 (k=8: 0.398 vs 0.491);
  FT k≥8: 0.32–0.46 vs 0.42–0.56. Not: "??" grubunda notr payı yüksek (val %18 vs negative %8) → kısmen sınıf karışımı etkisi.
- @USER: SetFit @USER'li tweet'lerde positive'e kayıyor (tahmin positive 0.61–0.76 vs gerçek 0.47); makro-F1 farkı küçük.
- Uzunluk (çeyrek): TSAT'ta SetFit düz (fark ≤4 puan); FT k≤8'de en uzun çeyrekte 5–14 puan düşük.

**OffensEval uzunluk → OFF (ölçüldü).** OFF önseli Q1→Q4: 0.11 → 0.28 (2.4×). Tahmin OFF oranı:
FT k=2 **0.25 → 0.95**, FT k=4 0.38 → 0.89, SetFit k=8 0.34 → 0.72, SetFit k=32 0.27 → 0.67. FT k=2 Q4 makro-F1 0.255.
→ Az örnekte iki model de "uzun tweet = saldırgan" kısayolu kuruyor (en sert FT k≤4).
- @USER (val %48): OFF önseli 0.22 vs 0.17; tahmin OFF oranı SetFit k=32 0.60 vs 0.36 → @USER da OFF'a itiyor
  (önsel farkından büyük). OffE val'de URL içeren tweet yok (0/3174) → URL kırılımı uygulanamaz.

## 5. val_fewshot vs tam val — seçim ölçüsünün ayırt ediciliği (`_valvs.csv`, `_mde.csv`, `_onsel.csv`)

- Sıralama korelasyonu (Spearman): **TSAT** koşum-düzeyi 0.97, hücre-ortalaması 1.00, hücre-içi seed 0.90 (SetFit)/0.72 (FT);
  **OffE** koşum-düzeyi **0.70**, hücre-ortalaması 0.93, hücre-içi seed **0.54 (SetFit)**/0.75 (FT). SetFit−FT fark işareti
  iki bölmede aynı: OffE 19/25 (%76), TSAT 22/25 (%88).
- **OffE'de valfs ile val farklı şeyi ödüllendiriyor (ölçüldü):** train önseliyle olasılık düzeltmesi (val'e bakmadan;
  p·π_train) tam val makro-F1'i SetFit k=8 **+7.9**, k=16 +4.1, k=32 +3.6 puan artırırken valfs'i k=8 **−5.1**, k=4 −18.9,
  k=2 −13.4 düşürüyor. Dengeli valfs, OFF'u aşırı tahmin eden modeli ödüllendiriyor (FT OffE k=2'nin valfs'teki "üstünlüğü" bu).
  → Önsel/eşik/sınıf-ağırlığı tipi manipülasyonlar (A5, A8, sınıf-dengeli/önsel-oranlı örnekleme) **valfs ile değerlendirilirse
  sistematik olarak ÖLDÜR alır**. Bu ön-kayıt değişikliği değil, kartlara yazılması gereken ölçüm sınırlılığıdır (kart ikincil
  metrik olarak tam-val makro-F1'i raporlamalı; karar kuralı ön-kayıtta kalır). TSAT'ta etki küçük (|Δ| ≤3 puan).
- **1 örnek kaç puan:** valfs accuracy 0.50 (OffE, 200) / 0.33 (TSAT, 300) puan; bir yanlışı düzeltmenin makro-F1 etkisi
  ort. 0.56 / 0.36 puan (p90 0.68 / 0.48).
- **Minimum saptanabilir etki** (eşleştirilmiş, α=0.05 iki yönlü, güç 0.8; σ_d = σ_hücre·√(2(1−ρ)), ρ = varyant–ebeveyn seed korelasyonu):
  - Ana metrik (50 üçlü havuz): ρ=0 → **2.9–3.4 puan**, ρ=0.5 → **2.0–2.4**, ρ=0.8 → 1.3–1.5 (SetFit ebeveynli kartlar için üst değerler).
  - Tek hücre (5 seed): SetFit k≤8'de ρ=0.5 ile 6–17 puan, k=32'de ≈3 puan → hücre bazlı iddia pratikte yalnız k≥16'da mümkün.
  - Öneri (eşik gevşetme değil, bilgi): kart "beklenen etki"si ana metrikte **≥2 puan** olmayan aileler 5 seed × 10 hücrede
    ayırt edilemez; çıpa §5'teki A3 (0–2), A5/çift sayısı (<2), morfoloji (−2…+1) beklentileri bu sınırın altında/eşiğinde.
    Durma kuralının 1.0 puan eşiği MDE'nin altında — iki tur <1 puan, gürültü içinde olası.

## 6. Kalibrasyon ve hız

- **ECE (15 kutu, tam val):** FT 0.33–0.47 (ort. güven 0.88–0.98, doğruluk 0.35–0.64) → ağır aşırı-güven; SetFit 0.10–0.34
  (güven 0.50–0.91), k arttıkça SetFit ECE'si yükseliyor (OffE 0.19→0.29, TSAT 0.11→0.34).
- **Eğitim süresi** (`egitim_sure_sn`, hücre ort.): OffE k=32 SetFit 209 s vs FT 157 s; TSAT k=32 SetFit 169 s vs FT 197 s;
  k=2'de 10–15 s. Tur maliyeti ön-kayıt tahminiyle (≈1.2 sa/tur) tutarlı. Hız ayırt edici değil.

## 7. Kırmızı bayrak denetimi

| Denetim | Sonuç |
|---|---|
| Bit-bit aynı seed | 0 (FT OffE k=2 s0/s3 valfs eşitliği tesadüfi: farklı örnek, farklı tam-val; §2) |
| Tavan (OffE ≥0.80, TSAT ≥0.70) | yok — en yüksek tek koşum OffE 0.689, TSAT 0.605 |
| Şans/taban altı | **TSAT FT k=2 valfs 0.300 < 0.333** (girdiye kayıtsız); **OffE tam val**: FT k=2 0.442, FT k=4 0.437, SetFit k=2 0.421 ≤ hep-NOT tabanı 0.447 |
| Literatür yönü (çıpa §5: FT > SetFit +10 puan k≤8 → teşhis) | OffE k=2 FT +9.5 (eşiğin hemen altı) — mekanizma ölçüldü (OFF-ağırlıklı tahmin × dengeli valfs; §3, §5). Tam val'de +2.1. Arıza değil, ölçüm-önsel etkileşimi |
| Monotonluk ihlali ≥3 puan | FT OffE k=2→4 −3.8 (seed std içinde; k=2 değeri yukarıdaki etkileşimle şişkin) |
| Metrik yeniden hesap | 0.0 fark (100/100) |
| Çökme (>%90 tek sınıf) | SetFit OffE k=2 2/5; diğer 95 koşumda 0 |

## 8. Sonuç — ölçülmüş zayıflıklar ve hedefleyen aileler

| # | Zayıflık (ölçülen) | Hedefleyen aile (kütüphane) | konu.md stratejisi |
|---|---|---|---|
| Z1 | **TSAT URL/check-in → positive kısayolu:** SetFit URL'li non-positive tweet'lerde yanlış-positive 0.61 vs 0.22; check-in grubunda tahmin positive 0.79–0.84 (gerçek 0.47); k-shot URL oranıyla ρ=0.60 (p=0.001) | A10 (k-shot seçimi: URL/kısayol-dengeli seçim) · A3 (artırma: URL/check-in token'ını maskeleme/silme, yalnız train) | 3 (Türkçeye uygun artırma/önişleme); 1.8 için kütüphane önceliği A10 |
| Z2 | **notr çukuru:** notr F1 tam val 0.19–0.40 (en düşük sınıf); SetFit notr→positive 0.31–0.47 | A4 (Türkçe-özel / NLI-STS eğitilmiş gövde: emrecan…-nli-stsb-tr, multilingual-e5) · A11/çift sayısı (R) | 2 (encoder kıyası), "contrastive çift sayısı" |
| Z3 | **k≤8 seed varyansı:** SetFit std 0.037–0.099 (k≥16: 0.016–0.052), SetFit OffE k=2 2/5 çökme; MDE hücre başına 6–17 puan | A10 (çeşitlilik/k-means tabanlı k-shot seçimi — varyans ↓) · A9 yalnız tablo kapatıcı | 4 (k-eğrisi), sınıf-dengeli/çeşitli örnekleme |
| Z4 | **OffE uzunluk/@USER → OFF kısayolu + OFF aşırı tahmini:** tahmin OFF Q1→Q4 FT k=2 0.25→0.95, SetFit k=8 0.34→0.72; OFF kesinliği ≤0.31 (tam val) | A3 (uzunluk-dengeleyici artırma) · A5 (sınıf-dengeli kayıp) · A8 (önsel/eşik) — **uyarı: A5/A8 valfs'te ölçülemez (§5)** | 3; "sınıf-dengeli örnekleme" |
| Z5 | **Emoji kaybı:** "??" tweet'lerde makro-F1 6–12 puan düşük (SetFit k=8 0.398 vs 0.491) — kısmen sınıf karışımı | veri sorunu; düzeltilemez (ham veride kayıp). A3 ile "??" token normalizasyonu en fazla küçük kazanç | 3 (önişleme) — düşük öncelik |
| Z6 | **FT aşırı güven:** ECE 0.33–0.47 (güven 0.88–0.98); FT k=2 TSAT girdiye kayıtsız (0.300) | A11 (FT erken durdurma/daha az epoch, label smoothing=A5) — FT ebeveynli kart | — (FT rakibi; makalenin katkısı değil) |

**Hipotez için en umut verici 3 yön (öncelik):**
1. **A4 — Türkçe-özel/NLI-STS gövde (SetFit ebeveyn):** Z2 (notr) ve Z3 (k≤8 varyans) hedefli; çıpa beklentisi +1…+5 puan,
   ana metrik MDE'si (≈2–2.4) üzerinde kalma olasılığı en yüksek aile. konu.md strateji 2.
2. **A10 — kısayol/çeşitlilik bilinçli k-shot seçimi (ör. sınıf içi URL/uzunluk-dengeli veya gömme k-means çeşitliliği):** Z1, Z3, Z4;
   kütüphanenin 1.8 için birinci ailesi. Dikkat: seçim yalnız train metadatası/gömmeleriyle; val'e bakmadan.
3. **A3 — kısayol nötrleştiren önişleme/artırma (URL/check-in/@USER token'ını train'de maskeleme veya rastgele düşürme; Türkçe EDA):**
   Z1 doğrudan; beklenen etki çıpaya göre küçük (0–2) → tek başına MDE sınırında; alt-grup (URL'li non-positive yanlış-positive oranı)
   ikincil metrik olarak önceden yazılmalı.

Düşük öncelik/uyarılı: morfolojik önişleme (çıpa −2…+1, MDE altı); A5/A8 önsel düzeltmeleri (valfs dengeli olduğu için
sistematik ÖLDÜR alır — §5; tam-val ikincil metriği olmadan kart açılmamalı); çift sayısı R (<2 puan beklenti).

---

## 9. K4 tur-1 sonrası — Z1–Z6 üzerinde H01 ve H02'nin ölçülmüş etkisi (eklendi 2026-10-01, deney-tahlilci)

*Yukarıdaki §1–§8 değiştirilmedi. Kaynak: `scripts/analiz_tur1.py` → `sonuclar/tur1_eslesik.csv`, `tur1_hucre.csv`, `tur1_ozet.json`
(her kol 50/50 üçlü, varyant adı tam eşleşme, `.done rc=0`; duman_/kontrol_ ve H03 koşumları hariç; TTC ve test okunmadı).
Ebeveyn = `baseline_setfit_mmpnet`. Δ = varyant − ebeveyn, aynı (set,k,seed); p iki yönlü Wilcoxon, düzeltmesiz, tanımlayıcı.
Ayrıntı ve tamamlayıcılık: `sonuclar/tahlil-tur1.md`.*

*H03 sütunu eklendi 2026-10-01 (deney-tahlilci; H03 50/50 tamamlandıktan sonra, aynı kilitler, `duman_H03`/`kontrol_H03` hariç):
`scripts/analiz_tur1.py --varyant H01=… --varyant H02=… --varyant H03=H03_setfit_mmpnet_metasil` + `scripts/analiz_tur1_h03.py` →
`sonuclar/tur1_h03_ek.json`. Şef kararı H03 **ÖLDÜR** (Δ_ana −0.35, p=0.73; `karar-H03.md`). Hüküm sütunu H01/H02 içindir; H03 yorumu tablonun altında.*

| # | Ölçü (tam val; aksi yazılmadıkça) | Ebeveyn | H01 (emrecan gövde) | H02 (k-means seçim) | H03 (meta-belirteç silme; ÖLDÜR) | Hüküm |
|---|---|---|---|---|---|---|
| **Z1** | TSAT URL'li non-positive yanlış-positive | 0.612 | 0.404 (−20.8, p=4e-5) | 0.450 (−16.2, p=0.002) | **0.351** (−26.0, p=2e-5) | ikisi de azalttı; **H01 güçlü** |
| | URL'li − URL'siz FP farkı | 0.394 | 0.244 (−15.1, p=5e-5) | 0.305 (−8.9, p=0.045) | **0.153** (−24.1, p=5e-6) | H01 kısayolu daha çok söküyor |
| | check-in tahmin-positive (gerçek 0.47) / check-in makro-F1 | 0.818 / 0.279 | 0.640 / 0.359 | 0.679 / 0.355 | **0.392** / 0.398 (aşırı düzeltme: gerçek 0.47'nin altı) | ikisi de; kalan kütle büyük (0.64–0.68) |
| | k-shot positive URL oranı ↔ FP farkı Spearman (n=25) | 0.60 (p=0.001) | 0.13 (p=0.53) | 0.09 (p=0.66) | −0.03 (p=0.88) | nedensellik izi iki kartta da kayboldu |
| | H02 ters riski: k-shot positive'lerde check-in payı | 0.145 | (aynı örnekler) | 0.209 (+6.4, p=0.22) | (aynı örnekler) 0.145 | bileşimde zayıf iz, çıktıya yansımadı |
| **Z2** | TSAT notr F1 val / valfs | 0.311 / 0.376 | 0.335 / 0.397 (+2.4, p=0.18) | 0.366 / 0.441 (+5.6, p=0.002) | 0.338 / 0.407 (+2.7, p=1e-4) | **H02 düzeltti; H01 düzeltmedi** (H01 kartının birincil hedefi) |
| | notr→positive / notr→negative | 0.388 / 0.244 | 0.318 / 0.278 | 0.288 / 0.241 | 0.303 / 0.268 (positive→notr 0.245→0.303) | H01'de kaçış negative'e kaydı |
| **Z3** | k≤8 seed std oranı (ortanca, 6 hücre) | 1 | 0.86 | **0.52** | 1.05 | H02 öngörüsü tuttu; H01 kısmi |
| | k≤8 ortalama hücre std'si | 0.071 | 0.054 | 0.046 | 0.072 | |
| | valfs çökme (> %90 tek sınıf) | 2/50 (OffE k2 s3,s4) | 0/50 | 0/50 | 2/50 (aynı: OffE k2 s3,s4) | ikisi de giderdi |
| | ebeveynin en kötü çeyreği (13 üçlü) Δ / kalan 37 Δ | — | +9.2 / +1.9 | +11.5 / +1.5 | −0.6 / −0.3 | kazancın çoğu taban onarımı |
| **Z4** | OffE tahmin-OFF Q4−Q1 | 0.321 | 0.260 (−6.1, p=0.07) | 0.250 (−7.1, p=0.21) | 0.331 (+1.0, p=0.43) | yön doğru, gürültü sınırında |
| | OffE Q4 tahmin-OFF / Q4 makro-F1 | 0.660 / 0.486 | 0.652 / 0.512 | **0.546 / 0.556** (p=0.009 / 6e-4) | 0.664 / 0.480 | H02 uzun-tweet kısayolunu zayıflattı (kısa OFF temsilcileri: 142→118 kar.) |
| | @USER'li − @USER'siz tahmin-OFF | 0.100 | 0.067 (p=0.07) | 0.167 (p=0.67) | **0.030** (−7.1, p=0.059; k32 0.234→0.056) | H02'de artış eğilimi (n.s.) |
| | tahmin-OFF oranı (gerçek 0.193) / OFF kesinliği | 0.485 / 0.277 | 0.507 / 0.289 | 0.414 / 0.304 (p=0.07 / 0.02) | 0.481 / 0.280 | OFF aşırı tahmini sürüyor; H02 hafif azalttı |
| **Z5** | "??" alt-grup makro-F1 / fark ("??" − diğer) | 0.390 / −7.1 | 0.419 / −8.3 (p=0.38) | 0.444 / −5.0 (p=0.29) | 0.423 / −3.2 (p=2e-4) | genel artışla birlikte yükseldi; fark kapanmadı (veri kaybı, beklendiği gibi) |
| **Z6** | FT aşırı güveni | — | — | — | uygulanamaz; SetFit ECE val **0.178** (−2.2, p=0.003) | **uygulanamaz**: iki kart da SetFit ebeveynli; FT koşulmadı. İlgili SetFit ölçüsü: ECE val 0.200 → H01 **0.251** (+5.1, p=0.002; güven 0.72→0.80) / H02 **0.136** (−6.4, p=2e-5) — H01 kalibrasyonda ödünleşim |

**H03 okuması (tahlil-tur1 §7):** Z1 belirteç kısayolu söküldü (dört ön-kayıtlı alt-grup öngörüsü tuttu), ama URL/check-in
dengeli valfs'te de gerçek positive önseli taşıyor (URL'li %50.6 positive vs %26.7) → URL'li positive recall 0.765→0.544 (−22.1), positive
F1 −4.6 (valfs); kazanılan non-positive doğruları kaybedilen positive'lerle dengelendi → ana metrik ≈ 0. OffE'de URL yok; @USER farkı
kapandı ama OFF aşırı tahmini (0.485→0.481) ve uzunluk kısayolu (Z4) @USER kaynaklı değil. Z1'in kalan URL'li−URL'siz FP farkı 0.153
artık belirteç kaynaklı olamaz (içerik/başka ipucu; ayrıştırılamadı).

**Kalan hata kütlesi (tur-2 için):** (i) TSAT check-in/URL kısayolu hâlâ belirgin (URL'li FP 0.40–0.45 vs URL'siz 0.15–0.16); (ii) TSAT
notr hâlâ en zayıf sınıf (0.34–0.37 val F1); (iii) OffE OFF kesinliği ≤0.37, OFF aşırı tahmini (önsel/eşik çözümleri 3b gereği K4'te
kapalı); (iv) OffE k=4–8 bandında iki kartın da kazancı küçük (H01 +0.7/+1.2, H02 +2.9/−1.8).

---

## 10. Kazanan (H04) kırılımı: kök baseline ile önce/sonra, val ve test (eklendi 2026-10-03, deney-tahlilci; K6 devri)

*§1–§9 değiştirilmedi.*

**Kaynak.** `scripts/hata_kirilim_kazanan.py` → `sonuclar/hata-kirilim-kazanan.csv` (666 satır; val ve test ayrı sütunlar) ve
`hata-kirilim-kazanan_ozet.json`. Betik `analiz_hata_kirilim.py`'nin yardımcılarını (`jl`, `ece`, `mf1`) aynen içe aktarır. Alt-grup tanımları
(URL, @USER, "??", check-in, uzunluk çeyreği) birebir aynıdır. Çeyrek sınırları tam val'den alınır (OffE 56/86/141, TSAT 40/59/82 karakter) ve test'e de aynen uygulanır.
`analiz_hata_kirilim.py` değiştirilmedi. O betik iki sabit yöntem adına bağlı bir eşleştirme bölümü içerdiği için H04 ile doğrudan koşamıyor; bu yüzden ayrı betik yazıldı.

**Kollar ve koşumlar.** EB = `baseline_setfit_mmpnet` (kök), H04 = `H04_setfit_emrecan_h02sec` (nihai). Her set için 5 k × 5 seed = 25 koşum alındı:
val koşumları (OffE/TSAT K3–K4, TTC K3/K5) ve `test_` koşumları (K5, kilit bir kez açıldı). Toplam 150 val + 150 test koşumu.
`metrics.json` / `metrics_test.json` ile yeniden hesap farkı 0.0. 150/150 test koşumunda `val_bitbit = 1`.
Test koşumları aynı seed'le yeniden eğitilmiş ve val'i bit-bit üretmiş modellerdir. Yani val ve test sütunları, **aynı modellerin** iki bağımsız değerlendirme kümesindeki davranışını gösterir.

**İstatistik notu.** p değerleri iki yönlü Wilcoxon'dur ((k, seed) çiftleri, n = 25), düzeltmesizdir ve yalnız tanımlayıcıdır. Seed'ler aynı belgeleri paylaştığı için bu p'ler iyimserdir.
Kısayol ölçüleri tam val'de hesaplandı (doğal önsel; test ile aynı dağılım). Ana metrik satırı ayrıca `val_fewshot` ile verildi.

### 10a. Genel ve k eğrisi (makro-F1)

| set | bölme | EB | H04 | Δ (puan) | p | k=2 | k=4 | k=8 | k=16 | k=32 |
|---|---|---|---|---|---|---|---|---|---|---|
| OffE | val_fewshot (ana) | 0.588 | 0.623 | +3.50 | 0.052 | +0.7 | −1.4 | +3.3 | +5.5 | +9.4 |
| OffE | val (tam) | 0.522 | 0.567 | +4.42 | 0.024 | −5.3 | −0.8 | +9.9 | +7.4 | +10.8 |
| OffE | **test** | 0.521 | 0.572 | **+5.12** | 0.014 | **−5.5** | −0.1 | +10.8 | +8.3 | +12.1 |
| TSAT | val_fewshot (ana) | 0.470 | 0.554 | +8.45 | 4e-7 | +8.9 | +10.2 | +6.5 | +10.2 | +6.4 |
| TSAT | val (tam) | 0.455 | 0.536 | +8.14 | 1e-6 | +8.1 | +8.9 | +7.1 | +10.5 | +6.2 |
| TSAT | **test** | 0.441 | 0.497 | **+5.64** | 3e-6 | +5.0 | +9.9 | +5.0 | +5.4 | +3.0 |
| TTC | val (= val_fewshot) | 0.872 | 0.900 | +2.82 | 0.0015 | +2.4 | +0.5 | +3.2 | +4.9 | +3.1 |
| TTC | **test** | 0.882 | 0.904 | **+2.14** | 0.0046 | +3.9 | +0.1 | +2.2 | +3.1 | +1.4 |

Test sütunu `karar.md` §1–§2 ile birebir (OffE 52.07 → 57.19, TSAT 44.09 → 49.73, TTC 88.22 → 90.36). k eğrisinin biçimi val'den teste korunuyor:
- OffE'de kazanç k ≥ 8'de; k=2'de kayıp var.
- TSAT'ta kazanç her k'da var, ama testte val'den küçük (karar.md S1, seçim iyimserliği).
- TTC'de k=4 nötr.

### 10b. Z1–Z6: K3.5 zayıflıkları kazananda (tam val → test)

| # | ölçü | EB val | H04 val | Δ val (p) | EB test | H04 test | Δ test (p) | hüküm |
|---|---|---|---|---|---|---|---|---|
| **Z1** | TSAT URL'li non-positive → positive (yanlış-positive) | 0.612 | 0.299 | **−31.3** (2e-4) | 0.562 | 0.345 | **−21.7** (0.001) | Kısayol testte de büyük ölçüde söküldü |
| | URL'li − URL'siz FP farkı | 0.394 | 0.167 | −22.7 (2e-4) | 0.355 | 0.200 | −15.5 (0.016) | Fark yarıya iniyor, kapanmıyor |
| | URL'li positive recall (gerçek sinyal) | 0.765 | 0.688 | −7.7 (0.11) | 0.753 | 0.664 | **−8.9** (0.029) | **Bedel:** URL'nin taşıdığı gerçek positive önselinin bir kısmı kayboluyor. H03'teki etkinin hafif hâli (H03 val −22.1) |
| | check-in tahmin-positive (gerçek val 0.47) / check-in makro-F1 | 0.818 / 0.279 | 0.548 / 0.484 | −27.1 / +20.6 | 0.796 / 0.335 | 0.584 / 0.425 | −21.1 (0.002) / +9.0 (0.007) | Testte de iyileşme var, val'den küçük |
| | @USER'li − @USER'siz tahmin-positive | 0.368 | 0.173 | −19.4 | 0.372 | 0.246 | −12.6 (0.008) | Aynı yön |
| **Z2** | TSAT notr F1 (val_fewshot / tam val) | 0.376 / 0.311 | 0.460 / 0.383 | +8.4 / +7.2 (4e-4) | 0.301 | 0.330 | **+2.9 (0.19)** | **Testte zayıf.** Kazanç yalnız k ≤ 4'te (+8.7, +6.0); k ≥ 8'de −0.7 / −0.5 / +0.8. Val'deki notr kazancının çoğu teste taşınmadı (S1 ile tutarlı) |
| | notr → positive / negative → positive | 0.388 / 0.227 | 0.269 / 0.105 | −11.9 / −12.2 | 0.329 / 0.228 | 0.275 / 0.127 | −5.4 (0.20) / **−10.1** (5e-4) | Positive çekicisi testte de zayıfladı. Kazanç notr'dan çok negative'de (negative F1 test +9.1, p = 0.012) |
| **Z3** | k ≤ 8 seed std oranı std(H04)/std(EB), ortanca (OffE / TSAT / TTC) | — | 1.04 / 0.53 / 0.50 (valfs; TTC val) | — | — | 0.90 / 0.55 / 0.83 | — | Varyans azalması TSAT'ta tekrarlandı. OffE'de yok. TTC'de testte daha küçük |
| | çöküş (> %90 tek sınıf), OffE k=2 (valfs / tam val / test) | 2 / 1 / 1 | 2 / 2 / 2 | — | — | — | — | H04'ün OffE k=2 OFF-çöküşleri (s2, s3) testte de var. TSAT ve TTC'de 0 |
| | OffE k=2 seed std (valfs / test) | 0.099 / 0.161 | 0.104 / 0.141 | — | — | — | — | k=2 belirsizliği iki kolda da yüksek |
| **Z4** | OffE tahmin-OFF Q4 − Q1 (uzunluk kısayolu) | 0.321 | 0.129 | **−19.2** (0.002) | 0.333 | 0.128 | **−20.5** (6e-4) | **Tamamen tekrarlandı**, beş k'nın hepsinde |
| | Q4 (en uzun çeyrek) makro-F1 | 0.486 | 0.567 | +8.1 (0.003) | 0.484 | 0.574 | +9.1 (0.001) | Tekrarlandı |
| | OFF kesinliği / OFF F1 | 0.277 / 0.383 | 0.332 / 0.437 | +5.5 (0.007) / +5.4 | 0.285 / 0.391 | 0.346 / 0.449 | +6.1 (0.006) / +5.8 (9e-4) | İyileşti, ama **OFF kesinliği hâlâ ≤ 0.35**. Tahmin-OFF oranı test 0.498 → 0.452 (gerçek 0.203), yani OFF aşırı tahmini sürüyor (önsel/eşik kartları K4'te kapalıydı, ek 3b) |
| | @USER'li − @USER'siz tahmin-OFF | 0.100 | 0.064 | −3.7 (0.30) | 0.117 | 0.064 | −5.3 (0.16) | Aynı yön, ayırt edilemiyor |
| **Z5** | TSAT "??" alt-grup makro-F1 / fark ("??" − diğer) | 0.390 / −7.1 | 0.481 / −5.9 | +9.1 (1e-5) / +1.2 | 0.407 / −3.7 | 0.454 / −4.5 | +4.7 (0.063) / −0.9 | Genel artışla birlikte yükseliyor, fark kapanmıyor (veri kaybı; beklenen) |
| **Z6** | ECE (15 kutu): OffE / TSAT / TTC | 0.199 / 0.201 / 0.120 | 0.197 / 0.221 / 0.084 | −0.2 / +2.0 / −3.6 | 0.204 / 0.215 / 0.117 | 0.195 / 0.262 / 0.088 | −0.9 / **+4.7** (0.0015) / −2.9 (0.005) | **TSAT'ta kalibrasyon bedeli testte büyüdü** (karar.md S4). OffE'de k=2'de bozulma (test 0.176 → 0.310), k ≥ 8'de iyileşme. TTC'de iyileşme. Güven her sette +6…+10 puan (H04 daha emin) |

Z6'nın K3.5'teki tanımı FT'nin aşırı güveniydi. Burada iki kol da SetFit olduğu için Z6 satırı SetFit kalibrasyonunu ölçüyor. FT ECE'si `karar.md` §1'de (test 5k: OffE 0.415, TSAT 0.432).

### 10c. TTC-3600 sınıf kırılımı (bilgi; K3.5 kapsamı dışındaydı)

- **En büyük kazanç teknoloji sınıfında.** F1 val +4.7 (p = 0.001), test +4.7 (p = 7.5e-5); test duyarlılığı 0.829 → 0.933.
  teknoloji → ekonomi karışması val'de 0.059 → 0.019, testte 0.048 → 0.012. K3 TTC teşhisindeki ana hata kütlesi ekonomi ↔ teknoloji idi (`teshis-k3-ttc-tavan.md`).
- **Testte yeni, küçük bir kayma var: siyaset → ekonomi** 0.006 → 0.026 (+2.0, p = 5.6e-4). Val'de bu kayma yok (0.041 → 0.039). Sağlık duyarlılığı testte −2.2 (p = 0.029).
  İkisinin büyüklüğü de 1–2 belge/koşum düzeyinde. Bilgi notudur, iddia değil.
- Spor ve kültür-sanat testte +2.6 / +4.6 F1. Spor doygun (≥ 0.94).

### 10d. Özet: zayıflıkların kazanandaki durumu

| # | K3.5 zayıflığı | H04'te durum (val → test) | makalede |
|---|---|---|---|
| Z1 | TSAT URL/check-in → positive kısayolu | **Büyük ölçüde azaldı, testte tekrarlandı** (URL'li FP val −31, test −22 puan). Bedel: URL'li positive recall −9 (test) | Bulgular: kısayol kırılımı önce/sonra figürü (Z1, Z4) |
| Z2 | notr çukuru | Val'de +7 puan, **testte +3 (n.s.)**. Kalıcı kazanç negative ve positive sınıflarında | Sınırlılık; S1 ile birlikte |
| Z3 | küçük k varyansı + çöküş | TSAT ve TTC'de varyans yarıya iniyor. **OffE k=2 çöküşü sürüyor** (testte 2/5) | S3 ödünleşimi |
| Z4 | OffE uzunluk → OFF kısayolu | **Tamamen tekrarlandı** (Q4 − Q1 val −19, test −21). OFF aşırı tahmini ve düşük OFF kesinliği sürüyor | Bulgular + kalan hata kütlesi |
| Z5 | "??" emoji kaybı | Ortalamayla birlikte yükseliyor, fark kapanmıyor | Veri sınırlılığı |
| Z6 | kalibrasyon | TSAT ECE +4.7 (test). OffE ve TTC'de iyileşme | S4 ödünleşimi |

**Kalan hata kütlesi (test):**
1. OffE'de OFF aşırı tahmini (tahmin 0.45 vs gerçek 0.20) ve k=2 çöküşleri.
2. TSAT notr (test F1 0.33, en zayıf sınıf).
3. TSAT'ta URL'li non-positive FP hâlâ URL'sizlerin 2.4 katı (0.345 vs 0.145).
4. TTC'de ekonomi ↔ siyaset/teknoloji sınırı.

Bu dört madde, makalenin "gelecek çalışma" paragrafının ölçülmüş dayanağıdır. Hiçbiri bu deneyde yeni kart açılarak sınanmadı (K4 kapandı).
