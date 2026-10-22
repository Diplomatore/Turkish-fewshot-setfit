# K4 Tur-1 Tahlili — H01, H02, H03 (H03 §7'de eklendi 2026-10-01; üç kartlı tur-1 özeti §8)

*deney-tahlilci (mod 2: tur-tahlili; general-purpose ajan rol dosyasıyla) · 2026-10-01 · yalnız CPU, mevcut `runs/` çıktıları.
Kararlar şefindir (`scripts/k4_karar.py`, kart kuralı birebir): **H01 TUT**, **H02 TUT**, **H03 ÖLDÜR** (`karar-H03.md`) — burada yeniden verilmez; bu belge
ölçüm okuması, kırmızı bayrak denetimi, ikincil metrikler ve tur-2 önerisidir.*

**Kapsam kilitleri.** Seçim setleri OffE + TSAT, bölmeler `val` / `val_fewshot` (`preds_val.jsonl`, `metrics.json`). TTC ve test
okunmadı. Koşum seçimi: `config.varyant` **tam eşleşme** `H01_setfit_emrecan_<offe|tsat>_k<k>`, `H02_setfit_mmpnet_kmeans_…`,
ebeveyn `baseline_setfit_mmpnet_…`; `.done rc=0` + `metrics_var`, aşama 2–3 → her kolda 50/50 üçlü, çift koşum yok. Dışlananlar
(kalıba uymadığı için): `duman_H01_…`, `duman_H02_…` ×2 (biri rc=96), `kontrol_H02_ilkk_…`, yetim ebeveyn `…041953_…tsat_k16_s3` (rc=96),
tüm H03 koşumları (§1–§6 yazılırken bakılmadı; H03 §7'de okundu, dışlananlar orada). `metrics.json` ile `preds_val.jsonl`'dan yeniden hesaplanan valfs/val makro-F1 farkı = 0 (150/150).

**Tekrar üretim:** `PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/analiz_tur1.py` (≈1 dk CPU; H03 için
`--varyant H01=H01_setfit_emrecan --varyant H02=H02_setfit_mmpnet_kmeans --varyant H03=H03_setfit_mmpnet_metasil`) →
`sonuclar/tur1_kosum.csv` (koşum başına tüm türetilmiş ölçüler), `tur1_eslesik.csv` (her ikincil metrik için Δ, +/−, iki yönlü
Wilcoxon; kollar H01, H02, H02−H01; setler offe/tsat/ikisi), `tur1_hucre.csv`, `tur1_tamamlayici.json`, `tur1_ozet.json`.
Seçim örtüşmesi (tur-2 tasarım sorusu): `scripts/analiz_tur1_secim_ortusme.py` → `sonuclar/tur1_secim_ortusme.csv`.

İkincil metriklerdeki p değerleri **iki yönlü, düzeltmesiz, tanımlayıcıdır** (≈40 ikincil metrik × 2 kart; çoklu karşılaştırma
düzeltmesi yapılmadı) — karar değildir, yalnız "yön tutarlı mı / gürültü mü" okumasıdır. Alt-grup ölçüleri tam val'de (n büyük).

---

## 0. Leaderboard (ana metrik, valfs, 2 set × 5 k eşit; n = 50 üçlü)

| Varyant | Ana metrik | Δ vs ebeveyn | d>0 | p (tek yönlü, kart) | tam-val (ikincil) | Karar (şef) |
|---|---|---|---|---|---|---|
| `baseline_setfit_mmpnet` (ebeveyn) | 0.5290 | — | — | — | 0.4884 | — |
| **H02** `H02_setfit_mmpnet_kmeans` | **0.5697** | **+4.08** | 35/50 | 1.7e-4 | 0.5328 (+4.44) | TUT |
| **H01** `H01_setfit_emrecan` | 0.5670 | +3.80 | 38/50 | 3.2e-4 | 0.5164 (+2.80) | TUT |
| H03 `H03_setfit_mmpnet_metasil` *(eklendi, §7)* | 0.5255 | −0.35 | 24/50 | 0.73 | 0.4885 (+0.003) | ÖLDÜR |
| H02 − H01 (doğrudan, aynı üçlü) | — | **+0.27** | 26/50 | 0.57 (iki yönlü) | +1.64, p=0.08 | — |

**H01 ile H02 ana metrikte ayırt edilemez** (+0.27 puan, p=0.57; doğrudan karşılaştırmanın tek yönlü MDE'si ≈ 1.8 puan). "Bir sonraki
turun ebeveyni o anki en iyi TUT varyant" kuralı nokta tahminiyle H02'yi seçer, ama bu seçim gürültü içindedir (bkz. §4).

---

## 1. H01 — gövde mmpnet → emrecan (Türkçe NLI-STS BERTurk)

### 1a. Ölçüm okuması (S — sayı doğru mu?)
- Δ_ana **+3.80** (0.5290 → 0.5670), 38/50, p=3.2e-4; set bazında OffE +3.63 (18/25, iki yönlü p=0.055), TSAT +3.98 (20/25, p=0.0025).
  10/10 hücrede Δ>0 (+0.7…+8.8). Beklenen bant +1…+5 (merkez +2.5) **içinde**; İNCELE eşiği +10'un çok altında.
- Sağlamlık: ebeveynin OffE k=2 çöken iki seed'i (s3, s4) çıkarılınca Δ = +3.11 (48 üçlü, p=1.0e-3); herhangi bir hücre
  çıkarıldığında (leave-one-cell-out) en küçük Δ +3.25, en büyük p 2.8e-3 → kazanç tek hücreye/iki seed'e dayanmıyor.
- Kimlik denetimi: k-shot id'leri ebeveynle **50/50 birebir aynı** (tek değişken korunmuş); bit-bit aynı valfs 0/50 (değişiklik devrede);
  `param_sayisi` 110,617,344 (doğru gövde), `n_adim` ve `n_cift` ebeveynle aynı.

### 1b. Kart "Yan etkiler / izlenecek ikincil metrikler" satırı — madde madde (Δ = H01 − ebeveyn; aynı 25/50 üçlü)

| İkincil metrik (kart sırası) | Ebeveyn | H01 | Δ | +/− | p (iki yönlü) | Okuma |
|---|---|---|---|---|---|---|
| tam-val makro-F1 (2 set) | 0.4884 | 0.5164 | +2.80 | 36/14 | 0.015 | valfs ile aynı yön; OffE'de küçük (+1.64, p=0.34), TSAT'ta +3.95 (p=0.009) |
| valfs accuracy — OffE / TSAT | 0.607 / 0.486 | 0.632 / 0.516 | +2.56 / +3.05 | 17/7, 21/4 | 0.052 / 0.009 | |
| val accuracy — OffE / TSAT | 0.582 / 0.483 | 0.581 / 0.518 | −0.09 / +3.53 | 15/10, 18/7 | 0.89 / 0.021 | OffE'de tam-val doğruluk değişmedi (OFF tahmin oranı aynı kaldı, aşağıda) |
| TSAT notr F1 — val / valfs | 0.311 / 0.376 | 0.335 / 0.397 | +2.38 / +2.14 | 14/11 | 0.18 / 0.40 | **Z2 hedefi tutmadı**: notr F1 artışı gürültü içinde |
| TSAT notr→positive (val) | 0.388 | 0.318 | **−6.99** | 5/20 azaldı | 0.006 | positive çekicisi zayıfladı; ama notr→negative +3.4 (p=0.14) — kaçış yön değiştirdi |
| hücre seed std'si k≤8 (std oranı H01/ebeveyn) | — | ortanca **0.86** | — | — | — | offe k2 0.47, k4 0.97, k8 0.90; tsat k2 0.98, k4 0.83, k8 0.53 — **Z3'te kısmi**; k≥16'da artış (tsat k32 1.84, std 0.030 — mutlak düzey hâlâ düşük) |
| çökme sayısı (valfs > %90 tek sınıf) | 2/50 | **0/50** | −2 | — | — | ebeveynin OffE k=2 s3/s4 çöküşü giderildi (s3 0.353→0.579, s4 0.420→0.605) |
| Z1: URL'li non-positive yanlış-positive | 0.612 | **0.404** | **−20.75** | 1/24 | 4e-5 | kısayol belirgin zayıfladı; URL'siz 0.217→0.160 (−5.7, p=0.03) |
| Z1: URL'li−URL'siz FP farkı | 0.394 | 0.244 | −15.06 | 5/20 | 5e-5 | |
| Z1: check-in tahmin-positive / check-in makro-F1 | 0.818 / 0.279 | 0.640 / 0.359 | −17.8 / +8.0 | 2/23, 20/5 | 2e-4 / 2e-4 | |
| Z1: k-shot positive URL oranı ↔ FP farkı Spearman (n=25) | ρ=0.60 (p=0.001) | **ρ=0.13 (p=0.53)** | — | — | — | aynı örneklerle bile örnek bileşimi artık kısayolu sürmüyor → gövdenin temsili URL belirtecine daha az duyarlı |
| Z4: OffE tahmin-OFF Q4−Q1 | 0.321 | 0.260 | −6.11 | 7/18 | 0.07 | yön doğru, gürültü sınırında |
| Z4: OffE tahmin-OFF @USER−@USER'siz | 0.100 | 0.067 | −3.34 | 7/18 | 0.07 | yön doğru, gürültü sınırında |
| ECE (15 kutu) val / valfs | 0.200 / 0.191 | **0.251 / 0.235** | **+5.07 / +4.41** | 35/15, 36/14 | 0.002 / 4e-5 | **ödünleşim:** ort. güven 0.717→0.799 (49/50 arttı), doğruluk daha az arttı → aşırı güven |
| `egitim_sure_sn` | 71.7 s | 63.6 s | −8.1 s (−11 %) | 1/49 | <1e-5 | daha kısa BERTurk dizileri |
| `gpu_bellek_tepe_mb` | 2394 | 1759 | −635 MB | 0/50 | <1e-5 | 32k sözlük (donuk gömme 24.6M vs 192M) |
| `param_sayisi` / `n_adim` | 278.0M / 62–93 | 110.6M / aynı | — | — | — | beklenti `ikincil_aralik` [1.10e8, 1.12e8] içinde |

Ek (kartta yok, bilgi): OffE val OFF F1 +2.6 (p=0.005), OFF kesinliği 0.277→0.289 (p=0.26); TSAT negative F1 +7.1 (p=0.02),
positive F1 +2.4 (p=0.02); tahmin-positive oranı 0.362→0.292 (gerçek 0.288 ile neredeyse eşit). Emoji kaybı ("??") farkı değişmedi
(−7.1 → −8.3, p=0.38).

### 1c. Kırmızı bayrak taraması (D — doğru mu ölçüldü? / I — ne anlama geliyor?)
| Bayrak | Sonuç |
|---|---|
| Δ > "görülmemiş" eşiği (+10) | Hayır (+3.80) |
| Ebeveynle bit-bit aynı | Hayır (0/50) |
| n < 3 | Hayır (5 seed × 10 hücre) |
| SOTA tavanı (OffE ≥0.80 / TSAT ≥0.70 hücre ort.) | Hayır (en yüksek OffE k32 0.708, TSAT k32 0.584) |
| Hücre tavanı (+0.20) | OK (en büyük +0.088, OffE k2 — ebeveyn çöküşü kaynaklı) |
| Beklentinin tersi | Hayır. Yalnız Z2 öngörüsü (notr) zayıf: notr F1 +2.4, gürültü içinde |
| **İkincil bedel** | **ECE +5.1 puan (kalibrasyon kötüleşti, p=0.002)** → "ödünleşim" notu; makalede gizlenmez (M7). Süre/bellek tersine iyileşti |

**Yorum (I).** Kazanç ağırlıkla Z1 (URL/check-in kısayolu) ve "positive çekicisi"nin zayıflamasından geliyor; kartın birincil
mekanizması olarak yazılan Z2 (notr çukuru) ölçülebilir biçimde düzelmedi. Bu ön-kayıtlı öngörüden kısmi sapmadır, arıza değildir:
yön tutarlı ve mekanizması ölçülü (tahmin-positive oranı gerçek önsele indi). FT rakibiyle aynı omurga (BERTurk) → "yöntem vs omurga"
ayrımı K5'te (H01 ablasyon a: ham `dbmdz/bert-base-turkish-cased`) mümkün.

---

## 2. H02 — k-shot seçimi rastgele → sınıf-içi k-means temsilci

### 2a. Ölçüm okuması (S)
- Δ_ana **+4.08** (0.5290 → 0.5697), 35/50, p=1.7e-4; OffE +3.70 (15/25, iki yönlü p=0.10), TSAT +4.45 (20/25, p=4e-4).
  9/10 hücrede Δ>0; OffE k=8 −1.8.
- **Beklenen bandın (−1…+3, merkez +1) üstünde** (İNCELE +7'nin altında). Sağlamlık: ebeveyn çöküş seed'leri (OffE k2 s3/s4) çıkarılınca
  Δ = +3.24 (p=5e-4) — yine bandın üstünde; leave-one-cell-out en küçük Δ +3.22, en büyük p 9e-4. Yani bant aşımı tek hücreden
  gelmiyor; TSAT'ta tutarlı (+4.5), OffE'de k=2'ye yoğun (+11.8) ve k=8'de negatif.
- Kimlik/mekanik: k-shot id'leri ebeveynden 50/50 farklı (manipülasyon devrede); aşama-1 ilk-k kontrolü ebeveynle bit-bit aynı
  (kart Sonuç); seçimler yalnız train havuzundan (`kshot_gecerli`=1). Gövde, `n_adim`, `n_cift`, `param_sayisi` ebeveynle aynı.

### 2b. Kart "Yan etkiler / izlenecek ikincil metrikler" satırı — madde madde

| İkincil metrik (kart sırası) | Ebeveyn | H02 | Δ | +/− | p (iki yönlü) | Okuma |
|---|---|---|---|---|---|---|
| tam-val makro-F1 (2 set) | 0.4884 | 0.5328 | **+4.44** | 36/14 | 3e-4 | OffE **+5.16** (p=0.027), TSAT +3.72 (p=0.004) — valfs'ten büyük; mekanizma aşağıda (OFF tahmin oranı düştü) |
| k≤8 hücre seed std'si, std oranı | — | ortanca **0.52** | — | — | — | ön-kayıtlı öngörü (≤0.8) **destekleniyor**: offe k2 0.52, k4 1.08, **k8 1.77**; tsat k2 0.27, k4 0.53, k8 0.34. k≥16: offe 0.68/1.63, tsat 1.21/1.38 |
| valfs çökme sayısı | 2/50 | **0/50** | −2 | — | — | ön-kayıtlı öngörü (≤ ebeveyn) destekleniyor |
| Z1: URL'li non-positive yanlış-positive | 0.612 | 0.450 | **−16.17** | 3/21 | 0.002 | **ters risk gerçekleşmedi** (artmadı, azaldı); URL'siz 0.217→0.145 |
| Z1: URL'li−URL'siz FP farkı | 0.394 | 0.305 | −8.92 | 9/16 | 0.045 | H01'den zayıf (−15.1) |
| Z1: check-in tahmin-positive | 0.818 | 0.679 | −13.96 | 7/18 | 0.007 | ebeveyn bandı 0.79–0.84 → H02 hücre 0.60–0.83 (k=4'te 0.83, düzelme yok) |
| k-shot positive'lerde URL / check-in oranı (`kshot_ids.json`) | 0.400 / 0.145 | 0.381 / **0.209** | −1.9 / **+6.4** | 6/10, 9/6 | 0.42 / 0.22 | **ters riskin bileşim tarafı kısmen görüldü**: k-means positive temsilcisi olarak check-in tweet'ini daha sık seçiyor (k=2'de 0.10→0.30), anlamlı değil; çıktıya yansımadı |
| k-shot URL oranı ↔ FP farkı Spearman (n=25) | ρ=0.60 (p=0.001) | **ρ=0.09 (p=0.66)** | — | — | — | rastgele seçimdeki nedensellik izi kayboldu |
| TSAT notr F1 — val / valfs | 0.311 / 0.376 | **0.366 / 0.441** | **+5.55 / +6.49** | 20/5 | 0.002 / 0.002 | Z2'de **H01'den güçlü** (H02−H01 val +3.2, p=0.017) |
| TSAT notr→positive | 0.388 | 0.288 | −10.04 | 7/18 | 0.010 | notr→negative değişmedi (−0.3) |
| OffE tahmin-OFF Q4−Q1 | 0.321 | 0.250 | −7.12 | 11/14 | 0.21 | gürültü içinde; ama Q4 (en uzun çeyrek) tahmin-OFF 0.660→**0.546** (−11.4, p=0.009), Q4 makro-F1 +7.0 (p=6e-4) |
| seçilen örneklerin ort. karakter uzunluğu | OffE 118.0 / TSAT 60.5 | 105.6 / 58.0 | −12.4 / −2.5 | 8/17, 7/18 | 0.034 / 0.051 | **"tipik = kısa" eğilimi doğrulandı, OffE OFF sınıfında güçlü:** OFF örnekleri 142.0→117.5 (−24.5, p=0.005); NOT değişmedi (94.0→93.6) |
| ECE (15 kutu) val / valfs | 0.200 / 0.191 | **0.136 / 0.145** | **−6.41 / −4.52** | 13/37, 10/40 | 2e-5 / <1e-5 | kalibrasyon **iyileşti** (güven 0.717→0.697) |
| `egitim_sure_sn` / `gpu_bellek_tepe_mb` | 71.7 s / 2394 | 71.4 s / 2395 | −0.3 s / +1 MB | — | 0.62 / 0.71 | bedel yok (seçim adımı CPU < 1 s/koşum + tek seferlik gömme önbelleği) |

Ek (bilgi): OffE val tahmin-OFF oranı 0.485→0.414 (−7.1, p=0.07; gerçek önsel 0.193), OFF kesinliği 0.277→0.304 (p=0.02), NOT F1
0.662→0.738 (+7.7, p=0.04), OFF F1 +2.6 (p=3e-4); valfs OFF tahmin 0.561→0.504 (dengeli kümede 0.5'e indi). Emoji alt-grubu makro-F1
+5.4 (p=0.003), "??" farkı −7.1 → −5.0 (p=0.29).

### 2c. Kırmızı bayrak taraması
| Bayrak | Sonuç |
|---|---|
| Δ > "görülmemiş" eşiği (+7) | Hayır (+4.08) — ama **beklenen bandın üstünde** (aşağıda) |
| Ebeveynle bit-bit aynı | Hayır (0/50; k-shot id'leri 50/50 farklı) |
| n < 3 | Hayır |
| SOTA / hücre tavanı | OK (hücre en büyük +0.118 ≤ +0.14; OffE k2) |
| Beklentinin tersi | Hayır. Ters risk (check-in kısayolunun artması) bileşimde zayıf iz (+6.4 puan check-in payı, n.s.), çıktıda yok |
| İkincil bedel | Yok (süre, bellek, ECE iyi yönde). **Tek olumsuz nokta: OffE k=8** (Δ −1.8, std oranı 1.77): s1 valfs 0.658→0.503 (valfs tahmin-OFF 0.34), s3 tahmin-OFF 0.39 — k-means'in kısa OFF temsilcileri bu hücrede iki seed'de OFF'u eksik tahmine itti. Açık soru; tek hücre, kart kararını değiştirmez |
| Bant aşımı (+4.08 vs −1…+3) | İNCELE eşiği altında; çıpa (Pecher ve ark. arXiv:2402.03038: gradyan-tabanlı öğrenmede ort. ≈ +0.5) SetFit'in kontrastif çift üretimini kapsamıyor. Sızıntı/split testi: seçim yalnız train havuzundan, val'e dokunmuyor (`sec.py`; kart mekanik denetimi); metrik yeniden hesap 0 fark. Kalan açıklama mekanizmadır (aşağıda), arıza işareti bulunmadı |

**Yorum (I).** H02'nin kazancı iki mekanizmaya ayrışıyor: (i) **varyans/çöküş onarımı** (k≤8 std yarıya, çöküş 2→0;
ebeveynin en kötü çeyreğindeki 13 üçlüde Δ +11.5, kalan 37'de +1.5); (ii) **sınıf-içi "tipik" örnek seçimi**, OffE'de daha kısa OFF
örnekleri → "uzun = saldırgan" kısayolu zayıflıyor (Q4 tahmin-OFF −11.4) ve tam-val'de OFF aşırı tahmini azalıyor. (ii)'nin bir yan
okuması: tam-val kazancının (+5.2 OffE) bir kısmı OFF tahmin oranının doğal önsele yaklaşmasıdır — bu bir önsel manipülasyonu değil
(seçim sınıf-dengeli kalıyor; 3b kapsamına girmez), ama makalede "seçim, sınıf-içi tipiklik üzerinden karar sınırını kaydırıyor"
diye yazılmalı.

---

## 3. H01 ile H02 tamamlayıcı mı?

| Kanıt | Değer | Okuma |
|---|---|---|
| d_H01 ile d_H02 korelasyonu (50 üçlü) | Pearson r = 0.76, Spearman ρ = 0.62 | **yanıltıcı derecede yüksek**: iki fark aynı ebeveyn değerini çıkarıyor; d ile ebeveyn değeri arasında ρ = −0.42 (H01), −0.52 (H02) |
| Varyantların kendi değerleri, hücre içi seed korelasyonu (H01 vs H02) | r ≈ 0.21–0.24 | ortak ebeveyn terimi çıkınca iki varyantın seed-düzeyi başarısı neredeyse bağımsız |
| Dört çeyrek (d>0) | ikisi de + 31 · yalnız H01 7 · yalnız H02 4 · ikisi de − 8 | |
| Ebeveynin en kötü çeyreği (13 üçlü) / kalan 37 | H01 +9.2 / +1.9 · H02 +11.5 / +1.5 | **iki kart da kazancının çoğunu aynı yerden alıyor: ebeveynin kötü seed'lerini onarmak** → birleşimde bu kısım ikinci kez kazanılamaz |
| Set × k bandı (puan) | OffE k≤4: H01 +4.7, H02 **+7.4** · OffE k8: H01 **+1.2**, H02 −1.8 · OffE k≥16: H01 **+3.7**, H02 +2.8 · TSAT k≤4: H01 +4.7, H02 **+5.9** · TSAT k8: H01 **+3.5**, H02 +2.3 · TSAT k≥16: H01 +3.5, H02 **+4.1** | k-bandında kısmi ayrışma: H02 en küçük k'da, H01 k=8'de ve OffE k≥16'da önde |
| Örnek düzeyi (tam val): ebeveyn hatalarından düzeltilenlerin Jaccard'ı | 0.30 (OffE 0.33, TSAT 0.28) | iki kart çoğunlukla **farklı örnekleri** düzeltiyor |
| Doğruluk göstergesi phi | H01–H02 0.20 · EB–H01 0.35 · EB–H02 0.25 | H01 ile H02 birbirine ebeveynden daha az benziyor |
| Tahmin uyumu (val) | H01–H02 0.56 · EB–H01 0.63 · EB–H02 0.58 | |
| Alt-grup | **H01 önde:** Z1 URL FP (−20.8 vs −16.2), URL−URL'siz farkı (−15.1 vs −8.9), TSAT negative F1 (+7.1 vs +4.2), valfs OFF F1 (H02−H01 −3.6, p=0.03). **H02 önde:** notr F1 (+5.6 vs +2.4; H02−H01 p=0.017), OffE NOT F1/val acc (H02−H01 +7.0 / +5.9, p≤0.003), Q4 uzunluk kısayolu (H02−H01 Q4 makro-F1 +4.4, p=0.01), ECE (H02−H01 −11.5, 48/50) | mekanizmalar farklı alt-gruplarda |
| Toplamsal projeksiyon / kâhin üst sınırı | Δ1+Δ2 = +7.9 · üçlü başına max(d1,d2) ort. = +5.9 | **tahmin değil**; çöküş onarımı ortak olduğundan birleşimin gerçek Δ'sı toplamdan belirgin küçük beklenir |

**Sonuç.** Örnek ve alt-grup düzeyinde **tamamlayıcı** (farklı örnekler, farklı kısayollar, farklı k-bantları; phi 0.20), ama
**ortalama kazancın büyük kısmı ortak** (ikisi de ebeveynin k≤4 çöküş/kötü seed'lerini onarıyor). Birleşimin ebeveynine (H01 veya
H02) karşı beklenen artışı, toplamsal +3.8…+4.1 değil, kabaca **+1…+2.5 puan** bölgesindedir (gerekçe: kötü çeyrek dışındaki
kazançlar H01 +1.9, H02 +1.5; alt-grup kazançlarının kısmen üst üste binmesi) — bu, birleşim kartının doğrudan MDE'si (tek yönlü,
H01/H02 hücre std'leriyle, ρ 0–0.25: **≈1.9–2.5 puan**; gözlenen H02−H01 fark std'siyle 1.8) **sınırındadır**. Bu bir yargı, ölçüm değil;
hipotez-tasarımcısı beklenen etkiyi çıpayla kendisi kurmalı.

---

## 4. Tur-2 önerisi (kart YAZILMADI — hipotez-tasarımcısı yazar)

### 4a. Birleşim kartı (öncelik 1): H01 gövdesi + H02 seçimi
Tek-değişken kuralı: ebeveyn bir TUT varyantıdır, değişen tek şey diğer kartın manipülasyonudur. İki tutarlı tasarım var ve
**farklı nesneleri** sınar:

**Seçenek A — ebeveyn H02, değişen: gövde mmpnet → emrecan; k-shot seçim dosyaları H02'ninkiler aynen (`varyantlar/H02_kmeans/kshot/*.json`, mmpnet gömmesiyle seçilmiş).**
- Tek değişken saf: aynı (set,k,seed)'de örnekler H02 ile birebir aynı; H01'in manipülasyonunun (gövde) H02 bağlamında tekrarı → H01
  ile aynı "gövde etkisi" sorusu, eşleştirme gücü H01 kartındaki kadar (örnekler sabit).
- Mevcut seçim dosyaları ve sha256'ları hazır; yeni seçim kodu yok. Not: `varyantlar/H02_kmeans/varyant_kos.py` `--model`'in mmpnet
  olmasını zorunlu kılıyor (satır 39) → birleşim için ayrı varyant klasörü/sarmalayıcı gerekir (deney-yürütücü; rakip koduna dokunmadan).
- Bedel: nihai sistem iki model kullanır (seçimde 278M mmpnet, sınıflandırmada 110M emrecan); "gövdeden bağımsız seçim" olarak yazılmalı.
  H02'nin OffE k=8 zayıflığı (−1.8, std ×1.77) aynen devralınır.

**Seçenek B — ebeveyn H01, değişen: rastgele → k-means seçimi, gömme = ebeveyn gövdesinin (emrecan) ön-eğitimli gömmesi.**
- H02 kartının tanımına **harfiyen** uyar ("ebeveyn gövdesinin ön-eğitimli gömmeleri"); tek-model sistem; seçim-gövde uyumu tezi.
- Ama sınanan seçim H02'de ölçülen seçim değildir: gömme değişince seçilen örnekler değişir. Ölçülen örtüşme: §4b (aşağıda).
- Bedel: emrecan gömme önbelleği (≈6.1k havuz metni, CPU'da birkaç dakika — bu tahlilde zaten hesaplandı, scratch'ta).

**Tahlilcinin kanıt temelli görüşü (karar değil):** §4b — B'nin seçimi A ile yalnız şans düzeyinde örtüşüyor (%12.8) ve H02'nin
ölçülen seçim özelliklerini (kısa OFF, düşük positive-URL) taşımıyor; bu yüzden A önerilir. Kural metni ("bir sonraki turun ebeveyni en iyi TUT varyant")
nokta tahminiyle H02'yi gösteriyor → **Seçenek A** kurala doğrudan uyar ve en saf tek değişkendir; B ise bilimsel olarak daha
ilginç (seçim gövdeye uyarlanınca ne olur) ama iki şeyi birlikte değiştirir sayılabilir (gövde + gövdeye bağlı seçim). Bir tur
bütçesiyle tek birleşim koşulacaksa A önerilir; B, A TUT alırsa K5 ablasyonu ("seçim gömmesi mmpnet vs emrecan", ebeveyn = A) olarak
planlanabilir — bu sırayla her adım tek değişkenlidir.

### 4b. Seçim örtüşmesi (Seçenek B'nin A'dan ne kadar farklı olduğu)
`scripts/analiz_tur1_secim_ortusme.py` (CPU; GPU koruması `torch.cuda.is_available=False`; eğitim yok): H02'nin kendi kodu
(`varyantlar/H02_kmeans/sec.py`: aynı havuz `create_samples(df,10k,seed)`, aynı `KMeans(k, n_init=10, random_state=seed)`) ile önce
mmpnet önbelleğinden seçim yeniden üretildi — **mevcut 50 kshot dosyasıyla 50/50 birebir** — sonra yalnız gömme emrecan'a
(`@7e10e2fb`, max_len 256, mean, L2) değiştirildi. Gömmeler yalnız train havuzu (OffE 2,981 + TSAT 3,113 metin; CPU 5.5 dk), scratch'ta.
Çıktı `sonuclar/tur1_secim_ortusme.csv`.

| Ölçü | A (mmpnet k-means = H02) | B (emrecan k-means) | Ebeveyn (rastgele ilk-k) |
|---|---|---|---|
| Ortak id A∩B (toplam 1550 seçim) | — | **199 (%12.8)** | A∩eb 144 (%9.3), B∩eb 148 (%9.5); havuzdan rastgele beklenen ≈ %10 |
| OffE seçilen ort. uzunluk (k=2…32) | 98–110 | 110–137 | 115–126 |
| OffE **OFF** örnekleri ort. uzunluk | **110–133** | 127–158 | 132–154 |
| TSAT positive'lerde URL payı | 0.32–0.45 | **0.40–0.60** | 0.30–0.44 |
| TSAT positive'lerde check-in payı | 0.17–0.30 | 0.05–0.23 | 0.05–0.20 |

**Okuma:** B'nin seçimi A ile **şans düzeyinde** örtüşüyor (%12.8 vs ≈%10 rastgele) — yani B, H02'de ölçülen seçimin tekrarı değil,
**sınanmamış yeni bir seçimdir**. Dahası H02'nin ölçülen mekanizmalarından ikisi B'de **tersine dönüyor**: emrecan uzayındaki küme
merkezleri OffE'de kısa değil uzun OFF örnekleri (Z4 "uzun = saldırgan" kısayolunu besleyebilir) ve TSAT'ta URL'li positive'leri
daha sık seçiyor (Z1 kısayolunu besleyebilir; rastgele seçimde URL payı ↔ FP ρ=0.60 idi). Bu, B'nin başarısız olacağı anlamına
gelmez (seçimin değeri kısmen varyans azaltmadan da gelebilir), ama **H02'nin TUT kanıtı B'ye aktarılamaz**.
→ **Seçenek A önerilir** (H02 ebeveyn, değişen yalnız gövde; seçim dosyaları sabit). B ancak A'dan sonra, A ebeveynli ayrı bir kart
(veya K5 ablasyonu "seçim gömmesi mmpnet → emrecan") olarak; ön-kayıtta Z1/Z4 ters riski yukarıdaki bileşim sayılarıyla yazılmalı.

### 4c. Diğer adaylar (kanıt temelli; hata kütlesi hâlâ nerede)
1. **H03 sonucuna bağlı.** H03 (meta-belirteç silme) Z1'i hedefliyor; H01 ve H02 Z1'in büyük kısmını zaten azalttı (URL FP 0.61 → 0.40/0.45).
   H03 TUT alırsa bile H01/H02 üzerine eklenmesinin marjı küçük olabilir: kalan Z1 kütlesi URL'li FP 0.40 vs URL'siz 0.16 (H01).
2. **Kalibrasyon (H01 ödünleşimi).** H01 ECE +5.1. Karar metriğini (valfs makro-F1) değiştirmeyen bir kalibrasyon kartı K4'te
   ayırt edilemez (argmax değişmez) → kart değil, K5'te raporlama maddesi.
3. **OffE k=8 (H02'nin tek olumsuz hücresi) ve OffE k=4 (H01 +0.7, H02 +2.9).** Hata kütlesi OffE'de k=4–8'de; OFF kesinliği
   hâlâ ≤0.37 (tam val). Önsel/eşik tipi çözümler 3b gereği K4'te kapalı. Seçim tarafında: H02 ablasyonları (havuz boyutu 10·k → tüm
   sınıf; merkez-en-yakın → küme-içi rastgele) "tipiklik mi, kapsama mı" sorusunu ayırır — K5 ablasyonu olarak kalmalı, K4 turu değil.
4. **TSAT notr** hâlâ en zayıf sınıf (val F1 0.335 H01 / 0.366 H02; k=32'de 0.42/0.44). `intfloat/multilingual-e5-base` gövdesi
   (H01 kartında elenen aday; "query: " öneki ikinci değişken) H01 ebeveynli değil, ebeveyn-gövde kıyası olarak ayrı bir kart olur;
   H01 TUT aldığı için önceliği düştü.
5. **A9 seed-ensemble** — tablo kapatıcı; K4'te değil.

### 4d. Bütçe görüşü
Tur-1 GPU kullanımı: H01 18:13–19:31 (≈1.3 sa), H02 19:33–20:59 (≈1.45 sa), H03 koşuyor. Kart başına ≈1.3–1.5 sa (ön-kayıt 1.2 sa
tahmininin biraz üstü). Birleşim kartı aynı maliyette (≈1.3 sa; H01 gövdesi daha hızlı). Tur-2'de tek birleşim kartı + (H03 TUT ise)
H03'ün yeni ebeveyne taşınması önerilir; iki karttan fazlası MDE sınırındaki etkiler için bütçeyi verimsiz harcar.

---

## 5. Durma kuralı (konu.md tarihli ek 3a) — bilgi
- Tur-1 artışı = TUT alan varyantın ebeveynine göre Δ_ana. TUT alan iki kart: H01 +3.80, H02 +4.08 (H03 henüz yok). Tur artışı
  (en iyi TUT) = **+4.08 puan** (H01 alınırsa +3.80) — her iki okumada **≥ 1.0** → durma sayacı **0**; durma koşulu tetiklenmedi.
- Not: eşik 1.0, ana metrik MDE'sinin altında (tarihli ek 3a sınırlılığı). Tur-2'de birleşim kartının beklenen artışı (+1…+2.5)
  bu eşiğin üstünde ama MDE sınırında; tur-2'de TUT çıkmazsa artış 0 sayılır (sayaç 1).

---

## 6. Açık riskler
1. **Tur-2 ebeveyni gürültüyle seçiliyor** (H02−H01 +0.27, p=0.57). Kural uygulanmalı ama makalede "H01 ve H02 eşdeğer" yazılmalı.
2. **H02 bant aşımı** (+4.08 vs ≤ +3): arıza işareti yok ama literatür çıpasıyla (Pecher ve ark.) çelişiyor; K5 ablasyonları
   (havuz/gömme/küme-içi rastgele) olmadan mekanizma iddiası yapılmamalı. TTC doğrulaması (K5) bu kazancın OffE/TSAT'a özgü olup
   olmadığını gösterecek.
3. **Kazancın yarısından fazlası çöküş/kötü seed onarımı** (ebeveyn en kötü çeyreği): ana metrikteki iyileşme "ortalama kayma" değil
   "taban yükseltme"; makalede std ve en kötü seed raporlanmalı.
4. **H01 kalibrasyon ödünleşimi** (ECE +5.1) ve Z2 öngörüsünün tutmaması — makalede yazılmalı.
5. **H02 OffE k=8** olumsuz hücresi ve k=32 std artışı (×1.63) — tek hücreler, hücre başına karar yok; ama k-eğrisi figüründe görünür.
6. İkincil p'ler çoklu karşılaştırma düzeltmesiz; "anlamlı" kelimesi makalede yalnız kart kuralına (ana metrik) ayrılmalı.
7. Seçenek A'da seçim dosyaları mmpnet'e bağlı → TTC (K5) için de mmpnet gömme önbelleği gerekir (TTC train, yalnız train; val'e dokunmaz).

---

## 7. H03 — platform meta-belirteci silme (URL / @USER / check-in), train + çıkarım

*Eklendi 2026-10-01, H03 ızgarası (50/50) bittikten sonra; deney-tahlilci mod 2. Karar şefindir (`scripts/k4_karar.py` sha c9088d96…,
kart eşikleri +0.05 / +0.10): **ÖLDÜR** (`sonuclar/karar-H03.md`) — burada yeniden verilmez.
Kaynak: `scripts/analiz_tur1.py --varyant H01=H01_setfit_emrecan --varyant H02=H02_setfit_mmpnet_kmeans --varyant H03=H03_setfit_mmpnet_metasil`
(H01/H02/EB satırları önceki çıktılarla satır sırası dışında birebir aynı; yalnız H03 satırları eklendi) ve H03'e özgü ek ölçümler için
`scripts/analiz_tur1_h03.py` (CPU, torch import etmez; alt gruplar özgün metinden, önişleme varyantın kendi `onisle.metasil`'i) →
`sonuclar/tur1_h03_ek.json`, `sonuclar/tur1_h03_altgrup.csv`. Koşum seçimi aynı kilitlerle (tam eşleşme `H03_setfit_mmpnet_metasil_<set>_k<k>`,
`.done rc=0`, aşama 2–3) → 50/50, çift yok. Dışlananlar: `duman_H03_…_tsat_k2_s0`, `kontrol_H03_onislemeyok_offe_k8_s0`. TTC ve test okunmadı.*

### 7a. Ölçüm okuması (S)
- Δ_ana **−0.35** (0.5290 → 0.5255), 24/50, p = 0.73 (tek yönlü, kart). OffE −0.73 (11/14, iki yönlü p = 0.28), TSAT +0.03 (13/12, p = 0.96).
  Hücre Δ −3.5 (TSAT k=2, 2/5) … +2.7 (TSAT k=32, 3/5); 5/10 hücrede Δ ≤ 0. Ön-kayıtlı bant (−1…+2, merkez +0.5) **içinde**.
- **Duyarlılık — ön-kayıtlı MDE iddiası doğrulandı:** hücre-içi varyant–ebeveyn seed korelasyonu ρ = **0.83** (kart ≈ 0.8; H01 0.08, H02 −0.12)
  → sd(d) = 3.6 puan, tek yönlü MDE ≈ **1.3 puan**; Δ_ana %95 GA ≈ **[−1.4, +0.7]** puan (normal yaklaşım, se 0.51). Bu düşük güçten doğan
  "belirsiz" bir sonuç değil: ana metrikte ≳ +1 puanlık bir etki büyük olasılıkla dışlanıyor; ön-kayıtlı merkez (+0.5) GA içinde kalıyor.
- Sağlamlık: leave-one-cell-out Δ −0.69 … 0.00, p ≥ 0.51 (hiçbir hücre çıkarılınca sonuç değişmiyor). Ebeveynin en kötü çeyreği (13 üçlü)
  Δ −0.55, kalan 37 −0.28 → H01/H02'deki "taban onarımı" yok: çöküşler aynı (OffE k2 s3, s4; 2/50 → 2/50), k≤8 std oranı ortanca 1.05.
- Doğrudan (iki yönlü, aynı 50 üçlü): H03 − H01 −4.16 (p = 1e-4), H03 − H02 −4.43 (p = 2e-4).

### 7b. Mekanik denetim (D — önişleme gerçekten devrede mi?)

| Denetim | Sonuç |
|---|---|
| **Silinen belirteç sayısı, val** (kart: 0 ise teşhis) | **OffE 2,335** (tamamı @USER; 1,521/3,174 metin değişti) · **TSAT 241** (URL 141, check-in 55, @USER 45; 161/593 metin) — 50/50 koşumda sabit (val metni koşumdan bağımsız) |
| Silinen belirteç, val_fewshot | OffE 155 (98/200 metin) · TSAT 149 (94/300 metin) |
| Bağımsız yeniden hesap (veri + `onisle.metasil`) | değişen metin OffE 1,521 / TSAT 161 — `metrics.json` ile aynı. (TSAT'ta @USER'li 55 metin ama 45 @USER silindi: 10'u check-in parantezi içinde, "w/ @USER", check-in kuralıyla gidiyor — kod sırası, beklenen) |
| Boş kalan metin | OffE 0 · TSAT val 1/593 (%0.17; eşik ≤ %2), valfs 1 → özgün metin kullanıldı |
| Train tarafı | k-shot metinlerinde silinen belirteç OffE 1–62, TSAT 0–57 / koşum (değişen metin 0–37) |
| k-shot id'leri ebeveynle | **50/50 birebir aynı** (`kshot_ayni_ebeveyn` = 1; `analiz_tur1` bağımsız denetimi de 50) |
| Ebeveynle bit-bit aynı valfs | 0/50 (değişiklik devrede) |
| `--onisleme yok` kontrol satırı | `kontrol_H03_onislemeyok_offe_k8_s0` val makro-F1 0.5186040334594672 = ebeveyn (bit-bit) |
| **Doğal deney:** eğitimde hiç silme olmayan tek koşum (TSAT k=2 s2) | belirteçsiz 432 val metninde tahmin değişimi **0/432**, belirteçli 161 metinde **14/161** → hat deterministik; fark yalnız önişlemeden geliyor, çıkarım-tarafı silme tek başına da tahmin değiştiriyor |
| `param_sayisi` / `n_adim` / `n_cift` | ebeveynle aynı |
| Beklenti kapıları | aşama 1, 2, 3 (p01, p02) GEÇTİ (`sonuclar/beklenti-k4-t1-H03-p0*-asama*.md`) |

### 7c. Kart "Yan etkiler / izlenecek ikincil metrikler" — madde madde (tam val; alt gruplar özgün metinden; aynı 25 üçlü; p iki yönlü, düzeltmesiz)

| Ön-kayıtlı öngörü / ikincil metrik | Ebeveyn | H03 | Δ (puan) | +/− | p | Hüküm |
|---|---|---|---|---|---|---|
| **(1a)** TSAT URL'li positive-olmayan yanlış-positive → **≤ 0.40** | 0.612 | **0.351** | −26.0 | 2/23 | 2e-5 | **TUTTU** (hücre: k2 **0.426**, k4 0.391, k8 0.368, k16 0.336, k32 0.235 — yalnız k=2 hücresi sınırın üstünde) |
| **(1b)** URL'li − URL'siz FP farkı → **≤ 0.20** | 0.394 | **0.153** | −24.1 | 2/23 | 5e-6 | **TUTTU** (5/5 hücre ≤ 0.191); URL'siz FP 0.217→0.198 (p=0.35, değişmedi) |
| **(2)** check-in alt-grubu tahmin-positive → **≤ 0.65** | 0.818 (hücre 0.79–0.84) | **0.392** (hücre 0.375–0.415) | −42.6 | 1/24 | 3e-5 | **TUTTU — hedefin ötesinde:** gerçek positive payı 0.473'ün **altına** indi; check-in makro-F1 0.279→0.398 (+12.0, p=1e-5) |
| **(3)** OffE @USER'li − @USER'siz tahmin-OFF farkı, SetFit k=32 → **≤ 0.12** | 0.234 | **0.056** | −17.8 | — | (hücre, n=5) | **TUTTU** (k16 0.237→0.032; tüm k ortalaması 0.100→0.030, −7.1, p=0.059) |
| tam-val makro-F1 (`val_macro_f1`) | 0.4884 | 0.4885 | +0.003 | 28/22 | 0.69 | değişmedi (OffE −0.12, TSAT +0.13); OffE'de valfs ile ters hareket riski gerçekleşmedi (ikisi de ≈ 0) |
| **URL'li positive'lerde recall** (kaybedilen gerçek sinyal) | 0.765 | **0.544** | **−22.1** | 0/24 | 2e-5 | **önceden yazılan risk gerçekleşti.** URL'siz positive recall 0.475→0.466 (değişmedi); check-in positive recall 0.863→0.471 (−39.2, p=3e-5) |
| TSAT notr F1 — val / valfs | 0.311 / 0.376 | 0.338 / 0.407 | +2.7 / +3.1 | 22/3, 21/4 | 1e-4 / 6e-4 | notr kazandı (Z2'nin URL/check-in'li kısmı) |
| TSAT notr→positive · positive→notr | 0.388 · 0.245 | 0.303 · 0.303 | −8.5 · **+5.8** | 2/21 · 19/6 | 1e-4 · 0.001 | kaçış simetrikleşti: notr'un positive'e kaçışı azaldı, positive'in notr'a kaçışı arttı |
| TSAT positive F1 — val / valfs | 0.501 / 0.539 | 0.462 / 0.494 | **−3.9 / −4.6** | 7/18 | 0.007 / 0.005 | ana metrikteki kazancı silen bedel (§7d) |
| k-shot positive URL oranı ↔ FP farkı Spearman (n=25) | ρ = 0.60 (p=0.001) | **ρ = −0.03 (p=0.88)** | — | — | — | beklenen "≈ 0" **tuttu**: kısayolun nedensellik izi kayboldu |
| Boş kalan metin sayısı | — | OffE 0 · TSAT 1 (val), 1 (valfs) | — | — | — | ≤ %2 |
| ECE (15 kutu) — val / valfs | 0.200 / 0.191 | **0.178 / 0.171** | −2.2 / −2.0 | 16/34, 15/35 | 0.003 / 0.001 | kalibrasyon hafif iyileşti (ort. güven 0.717→0.698) |
| `egitim_sure_sn` | 71.7 s | 70.4 s | −1.3 s | 20/28 | 0.24 | bedel yok (OffE −3.2 s, p=0.04: @USER silinince dizi kısalıyor) |

Ek (kartta yok, bilgi): "??" (emoji kaybı) alt-grup makro-F1 0.390→0.423 (+3.4, p=0.003), "??"−diğer farkı −7.1→−3.2 (p=2e-4) — "??"
tweet'lerinin URL/check-in ile örtüşmesi olası, ayrıca test edilmedi. OffE uzunluk kısayolu değişmedi (Q4−Q1 0.321→0.331, p=0.43);
OFF tahmin oranı 0.485→0.481 (gerçek 0.193), OFF kesinliği 0.277→0.280.

**Ön-kayıtlı alt-grup öngörülerinin sonucu: 4/4 TUTTU** ((1a) yalnız k=2 hücresinde 0.40 sınırının üstünde, 0.426). Kart notu ve M9 gereği
bu, "başarısız denemeler / dayanıklılık bulgusu" olarak raporlanır; ana metrik kararını değiştirmez, H03 ebeveyn olmaz.

### 7d. Neden ana metrikte etki yok? (I — ölçülmüş ayrıştırma)
Doğru sayısındaki değişim, girdisi değişen (meta-belirteçli) ve değişmeyen (belirteçsiz) örnekler diye ayrıldı (koşum başına ortalama,
25 üçlü/set; `tur1_h03_ek.json` → `ornek_duzeyi_ayristirma`):

| Set / bölme | Belirteçli: n · net doğru (sınıf kırılımı) | Belirteçsiz: n · net doğru | Toplam net doğru |
|---|---|---|---|
| **TSAT valfs** (ana metrik) | 94 · **−2.5** (positive **−10.3**, notr +6.3, negative +1.5) | 206 · +2.5 | ≈ 0 → valfs Δ +0.03 |
| TSAT val | 161 · −2.1 (positive −16.5, notr +9.4, negative +5.0) | 432 · +4.2 | +2.1 |
| **OffE valfs** (ana metrik) | 98 · +0.0 (NOT +1.4, OFF −1.3) | 102 · −1.1 (NOT −1.5, OFF +0.4) | −1.0 → valfs Δ −0.73 |
| OffE val | 1,521 · +39.5 (NOT +51.3, OFF −11.8) | 1,653 · −36.2 (NOT −42.3, OFF +6.0) | +3.2 |

1. **TSAT: kısayol söküldü, ama taşıdığı gerçek sinyal de gitti → kazanç ve kayıp birbirini sıfırladı.** URL/check-in TSAT'ta yalnız kısayol
   değil, gerçek bir sınıf önselidir — ve bu **dengeli valfs'te de** geçerli: URL'li tweet'lerin positive payı val'de 0.485 (URL'siz 0.194),
   valfs'te **0.506** (URL'siz 0.267); check-in'li valfs'te positive 0.543, negative 0.029. Belirteç silinince model URL'li tweet'lere
   URL'siz tweet'ler gibi davranıyor: FP 0.351 vs 0.198, positive recall 0.544 vs 0.466 — iki oran da URL'siz düzeye yaklaştı. Non-positive
   belirteçli tweet'lerde kazanılan doğrular (valfs notr +6.3, negative +1.5) positive belirteçli tweet'lerde kaybedilenlere (−10.3) eşit;
   sınıf F1'leri positive −4.6, notr +3.1, negative +1.6 → makro ortalama ≈ 0. Kartın "Önceden yazılan risk" satırı aynı büyüklükte gerçekleşti.
2. **"Kısayol başka ipuçlarıyla sürüyor" — kısmen, ama ana metriğin sıfır kalma nedeni bu değil.** URL'li − URL'siz FP farkı 0.394 → 0.153:
   %61'i kalktı, %39'u kaldı (yalnız-URL, check-in eki olmayan non-positive'lerde FP 0.491→0.373; check-in'li non-positive'lerde 0.778→0.321).
   Kalan fark artık bir *belirteç* kısayolu olamaz (girdide URL/check-in yok); içerik dağılımı farkı mı yoksa başka bir yüzey ipucu mu
   olduğu bu veriyle ayrıştırılamaz. Bu kalan kütle yalnız FP tarafındadır; ana metriğin sıfırda kalmasını madde 1'deki positive kaybı açıklar.
3. **OffE: URL yok; @USER kısayolu kapandı, ama OFF aşırı tahmini @USER kaynaklı değil.** OffE val/valfs'te URL ve check-in 0 (0/3,174);
   değişen tek belirteç @USER (val metinlerinin %48'i, valfs %49). @USER'li tweet'lerde tahmin-OFF 0.538→0.496 (−4.2, p=0.08), @USER'sizlerde
   0.437→0.467 (+2.9, p=0.13) → öngörü (3) tuttu, ama genel tahmin-OFF oranı yerinde (0.485→0.481). Valfs'te @USER neredeyse bilgisiz
   (OFF payı 0.52 vs 0.48), dolayısıyla farkın kapanması valfs'te sınıflandırma kazancı üretmez. Tam val'de @USER'li tweet'lerde +39.5 net
   doğru (NOT'ların OFF'a itilmesi azaldı), @USER'sizlerde −36.2 (girdisi bit-bit aynı bu tweet'lerde karar sınırı OFF yönüne kaydı — eğitim
   metni değiştiği için) → net +3, makro-F1 −0.12. OffE'nin asıl hatası (OFF aşırı tahmini, uzunluk kısayolu Q4−Q1 0.32→0.33) H03'ün
   hedefinde değildi (hata-analizi §4/§5 ile tutarlı).
4. **Belirteçsiz örneklerdeki kayma = eğitim-tarafı etkisi, gürültü düzeyinde.** Girdisi değişmeyen val metinlerinde tahmin değişim payı
   TSAT %20, OffE %12; bu kayma valfs'te TSAT +2.5, OffE −1.1 net doğru — setler arasında zıt işaretli, ikisi de seed gürültüsü içinde.
   Doğal deney (TSAT k2 s2, eğitimde silme yok → belirteçsiz metinlerde 0/432 değişim) bunun bağlanmamış seed / GPU rastgeleliği değil,
   gerçekten eğitim metni farkı olduğunu gösteriyor.

**Hüküm (I).** H03 ön-kayıtlı mekanizmayı (belirteç kısayolunun sökülmesi) eksiksiz gerçekleştirdi; ana metrikte etkisiz kalmasının nedeni,
kartta önceden yazılan riskin (URL/check-in = gerçek positive önseli; OffE'de @USER valfs'te bilgisiz) aynı büyüklükte gerçekleşmesidir.
Arıza işareti yok: önişleme devrede ve sayılar bağımsız hesapla tutarlı, kontrol satırı bit-bit ebeveyn, beklenti kapıları geçti.

### 7e. Kırmızı bayrak taraması

| Bayrak | Sonuç |
|---|---|
| Δ > "görülmemiş" eşiği (+5.0; İNCELE +0.05) | Hayır (−0.35) |
| Ebeveynle bit-bit aynı | Hayır (0/50); kontrol satırı ve doğal deney değişikliğin devrede olduğunu ayrıca gösteriyor |
| n < 3 | Hayır (5 seed × 10 hücre) |
| SOTA / hücre tavanı | OK (hücre en büyük +0.027 ≤ +0.10) |
| Silinen belirteç val = 0 | Hayır (OffE 2,335; TSAT 241) |
| Beklentinin tersi | Hayır: Δ ön-kayıtlı bandın içinde; tek olumsuz sapma TSAT k=2 (−3.5, 2/5) — tek hücre, hücre kararı yok |
| İkincil bedel | URL'li positive recall −22.1, check-in positive recall −39.2, positive F1 −4.6 (valfs) — önceden yazılı risk, makalede yazılmalı; ECE ve süre iyi yönde |
| Seed gürültüsü içinde Δ | Evet: MDE 1.3, %95 GA [−1.4, +0.7] → "ayrım yok" → ÖLDÜR (etkisiz) şefin kararıyla tutarlı |

Kırmızı bayrak (TUT'u engelleyen / İNCELE gerektiren): **0**.

**Öğrenilen (başarısız denemeler tablosu için cümle taslağı):** "TSATweets'te SetFit'in URL/check-in belirteçlerine dayanan positive
kısayolu, belirteçler girdiden silinerek ölçülebilir biçimde söküldü (URL'li positive-olmayan tweet'lerde yanlış-positive 0.61 → 0.35,
check-in alt-grubunda tahmin-positive 0.82 → 0.39; k-shot bileşimi–hata ilişkisi ρ 0.60 → −0.03); ancak bu belirteçler dengeli doğrulama
kümesinde de gerçek bir sınıf önseli taşıdığından (URL'li tweet'lerin %51'i positive) kazanılan doğrular kaybedilen positive'lerle
dengelendi ve ana metrik değişmedi (Δ −0.35 puan, p = 0.73, MDE ≈ 1.3). OffensEval'de @USER silmek @USER→OFF kaymasını kapattı, ama
OFF aşırı tahmini @USER kaynaklı değildi."

**K5 / makale notu (kart değil):** H03 ana metrikte ebeveynle eşdeğer, ama platform belirtecine daha az bağımlı ve biraz daha iyi kalibre
(ECE −2.2) bir sistem verdi → "kısayol bağımlılığı" dayanıklılık tablosuna bir satır. Kartın ablasyonları (a–d) TUT şartına bağlıydı →
açılmaz; doğal deney (n=1 koşum) çıkarım-tarafı silmenin tek başına da tahmin değiştirdiğini gösteriyor (14/161), ama bu bir ölçüm değil, örnek.

---

## 8. Tur-1 özeti (üç kart) ve tur-2 bağlantısı

*Bu bölüm §4c-1, §4d ve §5'teki "H03 koşuyor / henüz yok" ifadelerini kapatır (o bölümler değiştirilmedi).*

| Kart | Karar (şef) | Δ_ana vs kök (puan) | p (tek yönlü) | d>0 | tam-val Δ | Ön-kayıtlı ikincil öngörüler | Ödünleşim / not |
|---|---|---|---|---|---|---|---|
| H01 gövde → emrecan | **TUT** | +3.80 | 3.2e-4 | 38/50 | +2.80 | Z2 (notr) tutmadı; Z1 güçlü düştü | ECE +5.1 |
| H02 k-means seçim | **TUT** | +4.08 | 1.7e-4 | 35/50 | +4.44 | k≤8 std oranı ≤ 0.8 tuttu (0.52); çökme ≤ ebeveyn tuttu | bant üstü; OffE k=8 −1.8 |
| H03 meta-belirteç silme | **ÖLDÜR** | −0.35 | 0.73 | 24/50 | +0.003 | alt-grup 4/4 tuttu ((1a) k=2 hücresi hariç); ρ → ≈ 0 tuttu | URL'li positive recall −22 |

- **Durma kuralı (konu.md tarihli ek 3a):** tur-1 artışı = TUT almış en iyi varyantın Δ_ana'sı = **+4.08** (H02; H01 alınırsa +3.80) ≥ 1.0
  → durma sayacı **0**, durma tetiklenmedi. H03'ün ÖLDÜR'ü bu sayıyı değiştirmez (ek 3a: TUT almamış farklar sayaca girmez).
- **Tur-2 ebeveyni:** H02 (değişmedi). H03 ebeveyn adayı değil (M9).
- **H04 H03'ten etkilenmiyor:** `hipotezler/H04.md` H03 sonucu görülmeden ön-kayıt edildi ("H03'ün hiçbir sonucuna bakılmadı, bu kart ona
  dayanmaz"); ebeveyni H02, değişkeni H01'in gövdesi, karar eşikleri (+0.07 / hücre +0.14) ve beklentisi H03'e referans vermiyor. Tek temas
  noktası öldürme satırındaki "H03 sonucu ayrıca sayılır" notu → H03 ÖLDÜR olduğundan durma sayacına katkısı 0; tur-2 artışı yalnız H04'ten
  gelir. `runs/`'ta henüz H04 koşumu yok → kartın M1 (mtime < ilk koşum) denetimi etkilenmez.
- **`SIRALAMA.md` koşullu notu ("H03'ün yeni ebeveyne taşınması") — öneri: KAPANMALI.** Not yalnız "H03 TUT alırsa" açılacaktı; koşul
  tetiklenmedi. Ölçülen mekanizma da taşıma kartı lehine kanıt vermiyor: H02 üzerinde kalan Z1 kütlesi (URL'li FP 0.450, H01'de 0.404)
  H03'ün kök ebeveynde söktüğü kütleden küçük, ve aynı gerçek-sinyal kaybı (URL'li positive recall) beklenir → valfs'te beklenen net
  etki ≈ 0, MDE altında. Hipotez-tasarımcısının "Kapanmış / öldürülmüş kartlar" altına eklemesi için önerilen satır (SIRALAMA.md'ye bu
  belge yazmadı): *"H03 (A3, meta-belirteç silme) — ÖLDÜR (`sonuclar/karar-H03.md`: Δ_ana −0.35 puan, p = 0.73, 24/50). Kapandı çünkü
  belirteç kısayolu söküldü ama taşıdığı gerçek positive önseli de kayboldu (tahlil-tur1 §7d); taşıma kartı açılmaz. Ön-kayıtlı alt-grup
  öngörüleri (4/4 tuttu) K5/makalede dayanıklılık bulgusu olarak raporlanır (M9)."*
- **Bütçe:** H03 ızgarası 21:03–22:30 (≈ 1.45 sa, duman + kontrol dahil). Tur-1 toplamı ≈ 4.2 sa (H01 1.3 + H02 1.45 + H03 1.45). K4 payı
  ≈ 9.6 sa → kalan ≈ 5.4 sa (SIRALAMA tur-2 hesabıyla aynı); H04 sonrası ≈ 3.9–4.1 sa. Şef günlük sayacından doğrulamalı.
- **Açık riskler listesine (§6) ek:** (8) H03'ün ÖLDÜR'ü "kısayol yok" demek değildir — kısayol kök ebeveynde ve (azalmış olarak) H01/H02'de
  sürüyor; makalede Z1 bir sınırlılık olarak kalır ve H03 bunun gerçek-sinyal payını ölçen tek kanıttır.
