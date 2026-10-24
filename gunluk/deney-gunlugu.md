# Deney Günlüğü — 1.8 · Türkçe az-örnekli SetFit

Bu günlük makalenin iki bölümünü doğrudan besler: **"Deney kaydı / orkestrasyon günlüğü"**
(kaç varyant, hangi komutlarla) ve **"Başarısız denemelerin analizi"** (yz5 raporu §9 — notlandırma
maddesi 5). Her tur bir satırdır; silinmez, üstü çizilmez.

## Tur tablosu

| Tur | Tarih | Hipotez | Ebeveyn → Varyant | Koşum id'leri | Ana metrik (ort±std, n) | Δ vs ebeveyn | Karar | Öğrenilen |
|---|---|---|---|---|---|---|---|---|
| 0 | 2026-10-01 | — (replikasyon) | — → kapı A: SetFit SST-5 k=8 · kapı B: BERTurk FT OffE tam | `sonuclar/replikasyon-kapiA.md`, `replikasyon-kapiB.md` | A: 0.4289±0.0194 (n=5) · B: 0.8084±0.0046 (n=3) | — | YEŞİL / YEŞİL | Türkçe ana metrik kökü: SetFit-mmpnet 0.529, BERTurk FT 0.505 |
| 1 | 2026-10-01 | H01 | `baseline_setfit_mmpnet` → `H01_setfit_emrecan` | `sonuclar/karar-H01.md` (50 üçlü) | 0.5670 (10 hücre × 5 seed) | **+3.80**, p=3.2e-4, 38/50 | **TUT** | Türkçe NLI-STS gövdesi Z1 kısayolunu söktü; ECE +5.1 ödünleşim |
| 1 | 2026-10-01 | H02 | `baseline_setfit_mmpnet` → `H02_setfit_mmpnet_kmeans` | `sonuclar/karar-H02.md` (50 üçlü) | 0.5697 (10 × 5) | **+4.08**, p=1.7e-4, 35/50 | **TUT** | k-means seçimi kötü seed'leri onarıyor (std oranı ort. 0.52); notr +5.6 |
| 1 | 2026-10-01 | H03 | `baseline_setfit_mmpnet` → `H03_setfit_mmpnet_metasil` | `sonuclar/karar-H03.md` (50 üçlü) | 0.5255 (10 × 5) | **−0.35**, p=0.73, 24/50 | **ÖLDÜR** | Belirteç kısayolu söküldü ama taşıdığı gerçek positive önseli de kayboldu; alt-grup öngörüleri 4/4 tuttu |
| 2 | 2026-10-02 | H04 | `H02_setfit_mmpnet_kmeans` → `H04_setfit_emrecan_h02sec` | `sonuclar/karar-H04.md` (50 üçlü) | 0.5887 (10 × 5) | **+1.89**, p=1.7e-3, 37/50 | **TUT** | Birleşim kazanıyor ama alt-toplamsal (H01 +3.80 / H02 +4.08 → +1.89 üstüne); OffE k≤4'te kayıp (k=2 −0.111) |
| 3 | 2026-10-02 | H05a | `H04_setfit_emrecan_h02sec` → `H05a_setfit_e5_h02sec` | `sonuclar/karar-H05a.md` (50 üçlü) | 0.5282 (10 × 5) | **−6.05**, p=1, 4/50 | **ÖLDÜR** | e5 anizotropik uzayı (ort. kosinüs 0.83) az adımlı SetFit ince ayarında açılmıyor; Normalize×LR payı ≈1 puan; kurulum hatası yok (teşhis) |
| 3 | 2026-10-02 | H06a | `H04_setfit_emrecan_h02sec` → `H06a_setfit_emrecan_emsec` | `sonuclar/karar-H06a.md` (50 üçlü) | 0.6061 (10 × 5) | **+1.74**, p=0.039, 31/50 | **İNCELE** (5-seed hücre tavanı OffE k=2 +0.114 > +0.10) | teşhis turu açık; çözüm kullanıcı kararı |
| K5 | 2026-10-02/03 | H04 (nihai; TTC val doğrulaması + test) | `baseline_setfit_mmpnet_ttc` → `H04_setfit_emrecan_h02sec_ttc` (TTC val); test: kök SetFit-mmpnet / FT-BERTurk / H04 | `sonuclar/karar-K5-ttc.md` (sha 1df39c6f…; 25 çift) · `sonuclar/karar.md` (sha 935bcd4c…; 225 test koşumu, `leaderboard_test.md`) | TTC val 0.8999 ± 0.0072 (5 k × 5 seed) · test 5k: OffE 0.572 / TSAT 0.497 / TTC 0.904 (her set n = 25) | TTC val **+2.82** vs kök, p = 7.3e-4, 20/5 · test vs kök (3 set) **+4.30** (GA +2.48…+6.00, p_Holm 1.7e-6); vs FT +9.50 | **GENELLEŞTİ** (ön-kayıt madde 3) · K5 çıkışı **A — GEÇTİ** (kullanıcı, 2026-10-03 23:13) | Kazanç seçimden bağımsız sette ve testte korundu, sıralama val → test 3/3 aynı. Sarı: TSAT seçim iyimserliği, TTC yakın kopya duyarlılığı (+1.63), OffE k ≤ 4'te kazanç yok, TSAT ECE bedeli |

*Not (2026-10-01 23:50, şef): bu tabloda ilk iki satır şablon yer tutucusuydu (veri değil); gerçek kayıtlarla değiştirildi. Satırların kaynağı karar dosyaları ve bu günlüğün tarihli bölümleridir.*

## Başarısız denemeler tablosu (makalenin "Başarısız denemelerin analizi" bölümü buradan çıkar)

| Tur | Kart | Ne denendi (tek değişken) | Ön-kayıtlı beklenti | Ölçülen | Karar | Neden başarısız (mekanizma) | Kanıt |
|---|---|---|---|---|---|---|---|
| 1 | H03 | Eğitim + çıkarım metinlerinden URL/@USER/check-in belirteçlerini silme (ebeveyn kök SetFit-mmpnet) | Δ −1…+2; alt-grup: URL'li yanlış-positive 0.61 → ≤0.40 | Δ_ana −0.35 puan, p=0.73, 24/50; URL'li FP 0.61 → 0.35, check-in tahmin-positive 0.82 → 0.39, ρ 0.60 → −0.03 (alt-grup öngörüleri 4/4 tuttu) | ÖLDÜR | Kısayol söküldü, ama belirteçler dengeli doğrulama kümesinde de gerçek bir sınıf önseli taşıyor (URL'li tweet'lerin %51'i positive); kazanılan doğrular kaybedilen positive'lerle dengelendi. OffE'de @USER silmek @USER→OFF kaymasını kapattı, ama OFF aşırı tahmini @USER kaynaklı değildi | `sonuclar/karar-H03.md`, `tahlil-tur1.md` §7, `tur1_h03_altgrup.csv` |
| 2 | H04 (alt bulgu, karar TUT) | H02'nin mmpnet uzayında seçilmiş örnekleriyle gövdeyi emrecan'a değiştirmek | Δ +1.5 (−0.5…+3.0); OffE k≤4 ≈ 0; çökme 0; etkileşim < 0 | Δ +1.89 (TUT) ama OffE set düzeyinde −0.20; OffE k=2 −11.1 puan, OFF-çöküşü 0/50 → 2/50; 2×2 etkileşim −1.91 (p=0.91), çöküşsüz 47 üçlüde −0.06 | TUT (ödünleşimli) | Bir gövdenin uzayında tipik seçilen örnekler diğer gövdenin uzayında tipik değil; k=2'de OFF merkezini kaydırıyor (eğitim-öncesi geometri vekili ↔ tahmin-OFF ρ=0.82). Ortak taban onarımı ikinci kez kazanılamıyor | `sonuclar/tahlil-tur2.md` §3–§4, §7 |
| 3 | H05a | SetFit gövdesini emrecan (Türkçe NLI-STS BERT) → multilingual-e5-base (XLM-R, Normalize, "query: " öneki) ile değiştirmek; H02'nin k-means örnekleri aynen | Δ −2.5…+2.0 (merkez 0); kazanç TSAT-notr ve OffE k=4–8'de; çökme 0 | Δ **−6.05** (4/50, p=1; GA95 −7.6…−4.4); kötü-5 hariç −7.2; OffE −6.0, TSAT −6.1; notr F1 −3.0; çökme 0 (H04: 2); OffE k=32 −10.2 (beklenti kapısı İHLAL → teşhis: kurulum hatası yok); e5 ≈ kök baseline (−0.1) | ÖLDÜR | e5 uzayı dar bir koni (ort. kosinüs 0.83; düşük sıcaklıklı InfoNCE'nin belgelenmiş sonucu). Sınıf sinyali donmuş halde zayıf (emrecan'a göre −2.4 puan). 0/1 hedefli CosineSimilarityLoss az adımda bu uzayı açamıyor (k=2 son kayıp 0.25 vs 0.07) ve ince ayar kazancı küçük (+1.6 vs +5.2). Normalize + LR(C=1) başlığı aşırı düzenlileştiriyor ama payı ≈1 puan. TR-MTEB'deki nitel E5 üstünlüğü bu iki görevin az-örnekli SetFit protokolüne taşınmadı | `sonuclar/karar-H05a.md`; `sonuclar/tahlil-tur3-H05a.md` §1–§5; `tur3_h05a_*.csv`, `tur3_h05a_sonda.csv` |
| 3 | H06a (TUT verilmedi; İNCELE) | k-means k-shot seçimini mmpnet yerine sınıflandıran gövdenin (emrecan) ön-eğitimli uzayında yapmak; tek-model sistem (ebeveyn H04) | Δ −2.0…+1.5 (merkez −0.25); std oranı ≤ 1.0; çöküş 0; Z1 \|Δ\| ≤ 5 | Δ **+1.74** (p=0.039, 31/50), kötü-5 hariç +0.76 (p=0.15); OffE +3.66, TSAT −0.19; çöküş 2→0; std oranı 1.02; Z1 +6.55; TSAT k=16 −4.6 (0/5); hücre tavanı OffE k=2 +0.114 > +0.10 → İNCELE → teşhis: hata yok | İNCELE (protokol gereği TUT değil) | Seçim ve gövde aynı uzayda olunca k=2'de OFF'a yatkın başlangıç kalkıyor (vekil ön-kaydı K1/K2 tuttu, ρ = 0.85). Genel düzey kazancı yok. Emrecan-uzayı positive temsilcileri URL'li tweetlere kayıyor → TSAT orta k'da URL'li FP artışı | `karar-H06a.md`; `tahlil-tur3-H06a.md`; `tur3_h06a_*.csv/json` |
| 3 | H05b, H06b | (Dal-Ö kartları) | — | koşulmadı | KAPANDI — dal seçilmedi | H04 TUT aldığı için ön-kayıtlı dal kuralı gereği açılmadı (yöntem başarısızlığı değil) | `hipotezler/SIRALAMA.md` tur-3 dal eki |
| — | H02-p01 (koşum) | — (şef hatası: aşama kapısı okunmadan başlatıldı) | — | duman rc=96, durduruldu | geçersiz | Yöntem başarısızlığı değil, operasyon hatası; aynı kuyruk p01b olarak koşuldu | günlük 19:31 |


## Arıza / beklenti ihlali kayıtları
| Tarih | Belirti | Hipotez | Teşhis yöntemi | Kök neden | Düzeltme | Etkilenen koşumlar (geçersiz sayılan) |
|---|---|---|---|---|---|---|
| 2026-10-01 | K3 duman: SetFit+paraphrase-multilingual-mpnet TTC k=32 adımı 18–30 s (beklenen ~4 s) | VRAM taşması (Windows WDDM paylaşımlı belleğe sessiz düşüş, OOM yok) | `torch.cuda.max_memory_reserved`: 32-bit AdamW 5340 MB, 8-bit AdamW 4546 MB, ckpt'siz 4700+ MB > 4096 MB | XLM-R 278M parametrenin 192M'si 250k sözcüklük gömme; ağırlık+grad+Adam durumu 4 GB'ı aşıyor | SetFit gövdelerinde sözcük gömme matrisi donduruldu + gradient checkpointing (tepe 2502/3258 MB, 4.2–4.4 s/adım); köprüye taşma bekçisi eklendi (rezerv ≥ fiziksel → RuntimeError, `gpu_tasma` metriği); kapı A'ya aynı ayarla `_trcfg` kolu | yalnız duman ölçümleri (sonuclar/k3_duman), kuyrukta koşum yok |
| 2026-10-01 | K3 duman: BERTurk FT adımı AMP ile 1.41 s, fp32 0.39 s | GTX 1650 (TU117, tensör çekirdeği yok) fp16 yolu yavaş | 4×256 mikro-kıyas (13 adım, ısınma 3) | donanım | AMP varsayılanı KAPALI (görev notundaki "fp16/AMP" talimatından sapma, ölçümle gerekçeli); ayrıca setfit 1.2.0'da `use_amp` bayrağı etkisiz (Accelerator bayraktan önce kuruluyor: AMP açık/kapalı SetFit koşumları 16 hane aynı metrik) | yok |
| 2026-10-01 | K3 duman: SetFitModel.from_pretrained(revision=sha) çevrimdışı önbellekte "dosya yok" | setfit revision'ı SentenceTransformer gövdesine iletmiyor → `main` ref aranıyor | traceback (setfit/modeling.py:751) | kütüphane davranışı | köprü pinli sha'nın yerel anlık görüntü yolunu (`snapshot_download(..., local_files_only=True)`) verir | yok |
| 2026-10-01 | Kapı B full FT batch 32 fp32 VRAM taşması (4162 MB) | aktivasyon belleği | taşma bekçisi | batch 32 × ≤175 token fp32 | gradyan biriktirme 2×16 (etkin batch 32, matematik aynı; `--grad-birikim 2`) | yok |
| 2026-10-23 | e3-H07-test-v2 ilk koşum rc=0xC000013A, 0/103 | oturum kapanışı | süreç/log incelemesi | Claude Code oturumu yeniden başlatıldı; ayrık süreçler oturum kapanışından kurtulmuyor | aynı 103 satır e3-H07-test-v3 olarak yeniden; kuyruk koşarken oturum kapatılmaz | 20261023-182235_test_H07R_…_tsat_k32_s1 (rc=96) |
| 2026-10-24 | e3-H07-test-v3 aşama 3: 6 İHLAL (H01 hücre ort ≠ val referans ort) | kısmi-seed artefaktı (bölünmüş kuyruk, kart M8) | koşum bazında `==`: 162/162 eşit | kuyruk bölünmesi | yok (eşik değişmedi); sonuclar/teshis-e3-H07-test-v3-asama3.md | yok |
| 2026-10-24 | e3-H07-val-v2 aşama-3 kapı raporu yoktu; yeniden değerlendirme 1 İHLAL (H07 offe k32 yön/teşhis 0.568 < 0.588) | seçim/etiket eşleme hatası | OFF kesinliği 0.48–0.78 (ters eşlemede < önsel 0.20); bileşim | doğal önsel × dengeli valfs çöküşü (13/23 koşum) | yok, eşik değişmedi; tahlil-e3-H07.md §9-D1 | yok |
| 2026-10-24 | İNCELE: TTC H07−R +9.91 > +7 (K2 eşiği) | R kolu tesisatı/sızıntı/YK/test artefaktı | tahlil-e3-H07.md §9-D2 (hepsi reddedildi) | R kontrol kolu köke −15.8 (temel çizgi patolojisi) | karar etkisi yok; makalede tek başına yazılmaz | yok |

## Bütçe sayacı
- Toplam GPU/CPU saati: 
- Tur sayısı / üst sınır: 
- Kalan bütçe:

## Protokol notları (K2)
- TSATweets: URL oranı sınıfla güçlü korele (train positive %46,4 / notr %23,1 / negative %9,9) → kısayol riski, K3.5'te kırılım zorunlu. Emojiler ham veride "?" olarak kaybolmuş (780 satır "??").
- TTC-3600: 193 sınıf içi tekrar düşüldü → tam-veri literatür değerleriyle doğrudan kıyas yapılmaz.
- OffensEval: train'den 14 satır çıkarıldı (11 tekrar + 3 test çakışması) ve %10 val ayrıldı → kapı B protokol farkı, replikasyon.md'ye yazılacak.
- SST-5 resmî bölmelerinde 2 test satırı train'de kopya (%0,09) — resmî protokol, dokunulmadı.
- QC sırasında TTC testinden 2 kısa belge okundu (seçime etkisi yok).
- 2026-10-01 (şef notu): rakip-kurucu yanlış yola kaydettiği test modelleri için oluşan `C:\c` klasörünü içeriğini kontrol etmeden sildi (kendi beyanı). Kullanıcıya bildirilecek.

## Tur 0 — replikasyon (2026-10-01)
| 0 | 2026-10-01 | — (replikasyon A) | — → kapiA_setfit_sst5_k8 | 20261001-0202..0220 (5 seed) | rep_accuracy 0.4289±0.0194 (n=5) | lit 0.436–0.444 | YEŞİL | SetFit makale protokolü tekrarlandı; TR ayarı (donuk gömme) eşdeğer; CR yedek YEŞİL |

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

## Arıza (2026-10-01 04:22)
| 2026-10-01 | k3-baseline kuyruk süreci ÖLDÜ (KUYRUK-SÜRECİ-ÖLDÜ), damga yok | — | kosum.py durum, harness bildirimi | Claude Code arka plan Bash 2 sa üst sınırı (7.200.000 ms) süreci öldürdü | Kuyruklar ≤~75 dk parçalara bölündü (scripts/kuyruk_bol.py); yetim rc=96 | 20261001-041953_baseline_setfit_mmpnet_tsat_k16_s3 (geçersiz, yeniden koşulacak) |
| 2026-10-01 05:33 | k3-kapiB-p01 aşama 2 İHLAL: s0 rc=1 "GPU belleği taştı 4504 MB" | — (kapı B) | stdout.log, metrics (s1 tepe 3910 MB), CPU token uzunluk ölçümü (maks 166, >128: 11) | dinamik dolgu + uzun örnek içeren mikro-batch; fp32 mikro-batch 16'da ~120 MB pay | Kullanıcı kararı bekleniyor (A: mikro-batch 8×4) — sonuclar/teshis-k3-kapiB.md | 20261001-051732_kapiB_onucus_1ep_s0 (geçersiz) |

## 2026-10-01 sabah — kullanıcı kararları
- KARAR 1: kapı B düzeltmesi **A** — mikro-batch 8 × 4 birikim (`--grad-birikim 4`, etkin batch 32 aynı; kod değişikliği yok, mevcut bayrak). Yeni kuyruklar `k3-kapiB-v2-*`, dumandan; beklenti dosyası içeriği değişmedi.
- KARAR 2: tur-1 kartları **H01, H02, H03 onaylandı** (sıra H01→H02→H03).
- KARAR 3a: durma kuralı = yalnız TUT alan varyantın artışı (konu.md tarihli ek). 3b: tam val yalnız ikincil; önsel/eşik kart sınıfı K4'te kapalı.

## Arıza (2026-10-01 ~14:49) — eşzamanlı GPU kullanımı (kısa)
| zaman | belirti | etkilenen | kanıt | kök neden | düzeltme | geçersiz koşum |
|---|---|---|---|---|---|---|
| 2026-10-01 ~14:49 | H01 CPU kontrolünün 2 adımlık mini eğitimi ≈10 sn GPU'da koştu (kapı B s0 koşarken) | 20261001-143204_kapiB_ft_berturk_offe_full_s0 (yalnız olası anlık yavaşlama) | ajan raporu; kapı B kalp atışı taze, adım 1070→1080 ilerledi; gpu_tasma süreç başına ölçülür | Windows'ta `os.environ["CUDA_VISIBLE_DEVICES"]=""` değişkeni siliyor → GPU görünür kaldı | CPU betiklerinde torch.cuda.is_available/device_count sabit False; mini eğitim açık CPU döngüsü | yok (sonuç metrikleri etkilenmez; süre metriği hafif şişmiş olabilir — not düşüldü) |

## 2026-10-01 15:00 — kullanıcı kararları
- GPU sırası: kapı B (3 seed) → K4 tur-1 (H01→H02→H03) → TTC baseline. Eşzamanlı GPU koşumu yok.
- Kapı B satırı 2 sa sınırında kesilirse koşturucuya kod eklemeden önce kullanıcıya sorulur.
- Ayrık kuyruk süreci istisnası onaylandı (p03'ten itibaren; `scripts/ayrik_baslat.py`).

## Arıza / teşhis (2026-10-01 19:31) — k4-t1-H01-p02 aşama 3 beklenti İHLAL
| zaman | belirti | etkilenen | kanıt | kök neden | düzeltme | geçersiz koşum |
|---|---|---|---|---|---|---|
| 2026-10-01 19:31 | aşama 3 `aralik` (ebeveyn-göreli tavan) İHLAL: OffE k=2, s3–s4 ort 0.592 vs ebeveyn 0.387 (+0.206 > +0.20) | H01 kart kararı | per-seed valfs (ebeveyn s3 0.353 NOT-F1 0.039, s4 0.420 NOT-F1 0.174; H01 s3 0.579, s4 0.605); kshot_ids birebir aynı | **Gerçek ihlal değil:** kart tavanı 5 seed'lik hücre ortalaması üzerinden tanımlı; kuyruk bölmesi parçayı 2 seed'e indirdi; ebeveyn k=2'de 2 seed'de OFF'a çöktü (Z3). 5 seed: +0.088 | `scripts/k4_karar.py`'ye kartın tavan + SOTA kuralları 5 seed üzerinden eklendi; parça kapılarındaki tavan İHLAL'leri bu betikle 5 seed üzerinde yeniden değerlendirilir | yok |
| 2026-10-01 19:31 | **Şef süreç hatası:** H02-p01, H01-p02 kapı çıktısı okunmadan aynı komutta başlatıldı | k4-t1-H02-p01 | — | kapı + başlatma aynı Bash çağrısında | ~1 dk sonra `taskkill /T` ile durduruldu; duman koşumu `20261001-193133_duman_H02_setfit_mmpnet_kmeans_tsat_k2_s0` rc=96; H02 yeni adla (`k4-t1-H02-p01b`, satırlar birebir) yeniden başlatılır. Ders: kapı ve başlatma ayrı çağrılarda. | 20261001-193133_duman_H02_… (rc=96) |

## K4 tur 1 — H01 kararı (2026-10-01 19:40)
- H01 (Türkçe NLI-STS BERTurk gövdesi): Δ_ana **+3.80 puan**, p=3.2e-4, 38/50 → **TUT**. `sonuclar/karar-H01.md`.
| 2026-10-01 20:26 | k4-t1-H02-p01b aşama 3 İHLAL: TSAT k=2 tavanı (ebeveyn-göreli +0.14) — parçada yalnız s2 (H02 0.435 vs ebeveyn 0.265) | H02 kart kararı | per-seed: ebeveyn s2 negative-F1 0.10 (kısmi çöküş), diğer seed'ler 0.37–0.50; H02 s0–s2 0.39–0.44; H02 örnekleri train'de | H01'deki ile aynı artefakt: parça kapısı kartın 5 seed'lik hücre tavanını 1 seed'le sınadı | Kart kararı `k4_karar.py` ile 5 seed üzerinden; p02 (ızgaranın kalanı) başlatıldı | yok |
| 2026-10-01 21:00 | k4-t1-H02-p02 aşama 3 İHLAL: OffE k=2 tavanı (+0.14) s3–s4 üzerinden | H02 kart kararı | 5 seed hücre farkı +0.118 ≤ 0.14 | aynı parça-seed artefaktı | 5 seed kararı k4_karar.py | yok |
| 2026-10-01 21:00 | **Şef bulgusu:** k4_karar.py ilk sürümde H01'in eşiklerini (İNCELE 0.10, tavan 0.20) sabit kodluyordu; H02 kartı 0.07/0.14 | karar betiği | H02 kartı "Öldürme kuralı" | karta özgü eşik | `--incele`/`--tavan` zorunlu argüman; H01 (0.10/0.20) ve H02 (0.07/0.14) yeniden hesaplandı — iki karar da değişmedi | yok |

## K4 tur 1 — H02 kararı (2026-10-01 21:00)
- H02 (k-means k-shot seçimi): Δ_ana **+4.08 puan**, p=1.7e-4, 35/50 → **TUT** (beklenen bandın üstünde, İNCELE altında). Varyans öngörüsü destekleniyor (std oranı ortancası 0.52). `sonuclar/karar-H02.md`.

## TARİHLİ NOT — 2026-10-01 ~21:45: karar betiği `scripts/k4_karar.py` sürüm kaydı
- **Güncel sha256:** `c9088d96a1ada7e5af0bb66b3303b153ed511e6c097421383d968a106f9cd40f` (bu sürümle H01 ve H02 kararları yeniden üretildi; bundan sonraki her karar bu sha ile, değişirse yeni tarihli notla).
- **Önceki sürümlerin sha256'sı kaydedilmedi** (şef eksikliği; geriye dönük üretilemez). Sürüm geçmişi:
  1. ~19:00 ilk sürüm: kart öldürme kuralı (50 üçlü, Wilcoxon greater/wilcox, İNCELE Δ_ana > 0.100 sabit), yalnız aşama 3.
  2. ~19:05 aşama filtresi {2,3} (ön-uçuş satırları da 50'lik ızgaranın parçası; duman/kontrol hariç). Karar verilmeden önce, kısmi veriyle deneme sırasında.
  3. ~19:38 H01 kartının tavan (5 seed hücre farkı ≤ +0.20) ve SOTA (OffE <0.80 / TSAT <0.70) kuralları eklendi — parça kapılarının 1–2 seed'lik tavan İHLAL'leri kartın 5 seed tanımına göre burada değerlendirilsin diye.
  4. ~21:00 **eşikler karta özgü zorunlu argüman** (`--incele`, `--tavan`): 3. sürüm H01'in eşiklerini (0.10/0.20) tüm kartlara uyguluyordu; H02 kartı 0.07/0.14 tanımlar. Gerekçe: her kart kendi ön-kayıtlı eşiğiyle değerlendirilmeli.
- **Kararlar değişmedi:** H01 (0.10/0.20) TUT — Δ_ana +3.80, p=3.2e-4, en büyük hücre +0.088; H02 (0.07/0.14) TUT — Δ_ana +4.08, p=1.7e-4, en büyük hücre +0.118. Hiçbir sürümde Δ/p hesabı (ana metrik, eşleştirme, test) değişmedi; yalnız İNCELE kontrolleri eklendi/parametrelendi.

## Ön-kayıt damgası — H04 (2026-10-01 21:42:44, şef)
- `hipotezler/H04.md` sha256 `11947af910e17f3ab99f17eee83a1c67b3decd4b337c35fb85353cf5d8bd74bc` (mtime 21:40:40); `hipotezler/SIRALAMA.md` sha256 `c51481bce5483a0903ea082175dc5cc8c6ab97c659af7fe9d0b5a55011f025a5`. Damga anında `runs/` altında **0** H04 koşumu. Kart şef denetiminden geçti (tek değişken = gövde; ebeveyn H02; seçim dosyaları birebir; İNCELE +0.07, hücre tavanı +0.14, SOTA tavanı; kod/koşum yok).

## Bütçe sayacı (2026-10-01 21:45) — 32 sa toplam
| kalem | sa |
|---|---|
| Kuyruk damgalarından (k3-kapiA, k3-baseline-r-p01, kapiB p01/v2-p01..p04, H01 p01–p02, H02 p01b–p02) | 8.44 |
| k3-baseline (ölen kuyruk, 02:22–04:22) | ≈2.0 |
| K1 duman/ölçüm + kurulum koşumları | ≈1.0 |
| H02-p01 (durdurulan) + yetimler | ≈0.1 |
| **Harcanan (H03 hariç)** | **≈11.5** |
| H03 (koşuyor, tahmini) | ≈1.4 |
| **Kalan (H03 sonrası)** | **≈19.1** |
| Planlı: TTC baseline ≈8.7 + K5 TTC doğrulaması ≈6 | ≈14.7 |
| **K4'e kalan (H03 sonrası)** | **≈4.4** → H04 (≈1.5) + ≈2 kart daha |
Tur sayacı: tur 1 = H01, H02, H03 (3 kart); tur 2 = H04 sırada. Üst sınır 8 tur.

## K4 tur 1 — H03 kararı (2026-10-01 22:35)
- H03 (URL/@USER/check-in silme): Δ_ana **−0.35 puan** (0.5255 vs 0.5290), p=0.73, 24/50 → **ÖLDÜR** (k4_karar.py sha c9088d96…, kart eşikleri İNCELE 0.05 / tavan 0.10; tavan en büyük +0.027, SOTA OK). Parça kapıları p01/p02 GEÇTİ. Alt-grup öngörüsü deney-tahlilci'de (kart: ÖLDÜR'de de raporlanır, ebeveyn olmaz). `sonuclar/karar-H03.md`.
- **Tur-1 kapanış:** H01 TUT (+3.80), H02 TUT (+4.08), H03 ÖLDÜR (−0.35). Durma sayacı (3a): tur-1 artışı +4.08 ≥ 1.0 → sayaç 0.
- 2026-10-01 22:50: H03 alt-grup öngörüleri 4/4 tuttu (tahlil-tur1 §7). H03 kartı Sonuç dolduruldu. SIRALAMA.md'ye kapanış eki (ön-kayıtlı metin değişmedi) → yeni sha256 `a7f2c6d901836fce0f2059c83cac4befb3247a81e0673d348bd980441be77f20` (önceki c51481bc…; fark yalnız sondaki ek). H04.md sha değişmedi (11947af9…).

## Ön-kayıt damgası — tur-3 TASLAK kartları (2026-10-01 23:46, şef; H04 koşuyor, H04 sonucu kartlara girmedi)
- `hipotezler/H05a.md` sha256 `3b8e4678bfdeec89a98afde67d1b928ca1af6e1593dd4c6122832db8fffd4613`
- `hipotezler/H05b.md` sha256 `0c8cbbcb144484548c0b1e071d108f9e97e2070609249e681483ee3ac71dafb4`
- `hipotezler/H06a.md` sha256 `5a1f6f0e98fb3f957a526dd0fb468c6984d5ee80d0f4bb4f1b12d5d534af9d9e`
- `hipotezler/H06b.md` sha256 `75a6bab7890cf34160c6e89b8a92085577fd1caaf22453eae651a1156fe2b1ab`
- `hipotezler/SIRALAMA.md` sha256 `ceb96b2bb20634d81bf4746d461de08763f1f1e740139455621a780805326b70`
- Damga anında runs/ altında 0 H05/H06 koşumu. SIRALAMA.md ajan tarafından yeniden yazıldı; **önceki içerik birebir korundu** (şef doğrulaması: '# Tur 3' öncesi bayt dizisi + tek '\n' = 22:50 sha a7f2c6d9…).
- Şef kararı (kartların açık riski 1): e5 `"query: "` öneki checkpoint sözleşmesinin parçası sayılır (model kartı zorunlu kılıyor; öneksiz kullanım yanlış kullanım olurdu); ayrı etkisi Ablasyon (a). H01'deki "ikinci değişken" notu bilinerek verildi.
- Dal seçimi H04 kararından sonra; seçilmeyen dal "KAPANDI — dal seçilmedi".

## Tur-3 hazırlığı (2026-10-02 ~00:40, şef denetimi)
- deney-yurutucu: Dal-Ö kuyrukları `k4-t3-H05b` / `k4-t3-H06b` (52'şer satır, ≈84 dk) + beklentiler yazıldı; Dal-T (H05a/H06a) üreticisi hazır, H04 kararı olmadan yazmayı reddediyor (ebeveyn-göreli sınırlar H04 ölçümünden gelir). e5 (MIT, gated değil, d1287505) indirildi. CPU kontrolleri GEÇTİ; 0 H05/H06 koşumu.
- Şef eki: Dal-Ö beklentilerine aşama 2/3 plasebo yakalayıcı (`plasebo_metrik_ayni_H02` ∈ [0,0]) eklendi — tur-2'deki `metrik_ayni_H02` [0,0] ile aynı arıza dedektörü; kart karar kuralı değil; koşumdan önce.
- **Ölçüm notu:** ≈23:59–00:35 arasında H04 GPU'da koşarken CPU'da seçim gömmesi (4 thread) ve kontroller çalıştı → bu aralıktaki H04 `egitim_sure_sn` değerleri şişmiş olabilir; süre makalede raporlanırsa bu not düşülür. Doğruluk metriklerini etkilemez (determinizm GPU tarafında).

## Tur-3 hazırlığı (2026-10-02 ~00:40, şef denetimi)
- deney-yurutucu: Dal-Ö kuyrukları `k4-t3-H05b` / `k4-t3-H06b` (52'şer satır, ≈84 dk) + beklentiler yazıldı; Dal-T (H05a/H06a) üreticisi hazır, H04 kararı olmadan yazmayı reddediyor (ebeveyn-göreli sınırlar H04 ölçümünden gelir). e5 (MIT, gated değil, d1287505) indirildi. CPU kontrolleri GEÇTİ; 0 H05/H06 koşumu.
- Şef eki: Dal-Ö beklentilerine aşama 2/3 plasebo yakalayıcı (`plasebo_metrik_ayni_H02` ∈ [0,0]) eklendi — tur-2'deki `metrik_ayni_H02` [0,0] ile aynı arıza dedektörü; kart karar kuralı değil; koşumdan önce. Dal-T yazılırken aynısı (`plasebo_metrik_ayni_H04`) eklenecek.
- **Ölçüm notu:** ≈23:59–00:35 arasında H04 GPU'da koşarken CPU'da seçim gömmesi (4 thread) ve kontroller çalıştı → bu aralıktaki H04 `egitim_sure_sn` değerleri şişmiş olabilir; süre makalede raporlanırsa bu not düşülür. Doğruluk metriklerini etkilemez.

## K4 tur 2 — H04 kararı (2026-10-02 00:50)
- Kuyruk `k4-t2-H04` 52/52 rc=0 (78 dk); aşama 1/2 kapıları otomatik GEÇTİ, aşama 3 (elle) GEÇTİ (`sonuclar/beklenti-k4-t2-H04-asama3.md`).
- `k4_karar.py` (sha c9088d96…, kart eşikleri 0.07/0.14): Δ_ana **+1.89 puan** (0.5887 vs 0.5697), p=0.0017, 37/50 → **TUT**. En büyük hücre +0.079 (tavan OK), SOTA OK. Tam-val +1.84 (ikincil).
- Mekanik ön koşul (şef sayımı): 50/50 `kshot_ayni_H02`=1, `secim_sha_H02_ayni`=1, `metrik_ayni_H02`=0 (plasebo yok).
- Dikkat: OffE k=2 −0.111 (1/5), k=4 −0.043 — emrecan gövdesi H02'nin en güçlü bandında kaybettiriyor; tahlil deney-tahlilci'de.
- **Durma sayacı (ek 3a):** tur-2 artışı +1.89 ≥ 1.0 → sayaç 0.
- **Dal seçimi:** Dal-T (ebeveyn H04) → H05a, H06a AÇIK; **H05b, H06b "KAPANDI — dal seçilmedi"** (id'ler yeniden kullanılmaz; kuyruk dosyaları başlatılmadan arşivde kalır). Kart dosyaları değiştirilmedi (sha'lar 23:46 damgasıyla aynı).
- Dal-T kuyrukları üretildi: `k4-t3-H05a` 52 satır ≈83 dk, `k4-t3-H06a` 52 satır ≈74 dk; beklentilere aşama 2/3 plasebo yakalayıcı (`plasebo_metrik_ayni_H04` ∈ [0,0]) eklendi (koşumdan önce). Sıra SIRALAMA Dal-T: H05a → H06a.
- Bütçe: harcanan ≈12.9 + H04 1.3 = **≈14.2 sa / 32**; tur-3 ≈2.6 sa → ≈16.8; TTC 8.7 + K5 ≈6 → ≈31.5.
- 2026-10-02 01:10: H04 tahlili (deney-tahlilci, `sonuclar/tahlil-tur2.md`): kırmızı bayrak 0; S temiz (200/200 metrik yeniden hesap farkı 0; kontrol satırı H01'i bit-bit üretti). Kazanç TSAT'tan (+3.99), OffE −0.20; OffE k=2 kaybı gerçek (3 seed OFF çöküşü). Ölçülen MDE ≈2.1. Başarısız denemeler tablosuna "H04 alt bulgu" satırı eklendi. Açık ucuz test: tur-3 sonrası `H04 offe k2 s3` tek koşum bit-bit (determinizm + CPU-yükü sorusu).

## Analiz ön-kaydı — tur-3 geometri vekili (2026-10-02 01:10, deney-tahlilci; şef doğruladı)
- `sonuclar/onkayit-vekil-tur3.md` sha256 `cbbf3708848184022607c78cc884f73a0a4cd934276b1bbd48d12ebc9b95ac0e`; `.csv` `ddb19e7c…`; `scripts/vekil_tur3.py` `db5cf2bf…`. H05a/H06a koşumları okunmadan, yalnız train metni + ön-eğitimli gömme (CPU).
- Kurallar: K1 OffE k=2 vekil > 0.68 → çöküş riski; K2 |Δvekil| ≥ 0.05 → tahmin-OFF işareti (H04'e göre) Δvekil ile aynı, ≥%75 seed. Öngörü: H05a çöküş 0–1 (yalnız s2), H06a 0–1 (yalnız s3); tahmin-OFF iki kartta da H04'ten düşük. Eşik 0.68 tur-2'den post-hoc (n=20) → burada ilk bağımsız sınama. **Kart karar kuralı DEĞİL.**
- Tur-3 tahlilinde Δ, H04'ün 5 kötü üçlüsü dahil ve hariç birlikte raporlanacak.
- CPU yükü notu: 00:55–01:10 arası H05a GPU'da koşarken e5 gömmesi CPU'da (2 thread) → H05a erken koşumlarının `egitim_sure_sn` değerleri şişmiş olabilir.
- 2026-10-02 01:55: determinizm testi kuyruğu `k4-t2-H04-tekrar` (1 satır, aşama 1, karar dışı) + beklenti (valfs = 0.38367658276125094 bit-bit) koşumdan önce yazıldı; H05a → tekrar (≈1 dk) → H06a sırasıyla koşacak.

## K4 tur 3 — H05a (2026-10-02 02:00)
- Kuyruk `k4-t3-H05a` 52/52 rc=0 (86 dk). Aşama-3 beklenti kapısı **İHLAL** (rc=2): OffE k=32 0.6419 < 0.6438 (YÖN/TEŞHİS: varyant − H04 ≥ −0.10; kart: İHLAL = teşhis, ÖLDÜR değil).
- `k4_karar.py` (sha c9088d96…, 0.05/0.10): Δ_ana **−6.05 puan** (0.5282 vs 0.5887), 4/50, p=1 → betik **ÖLDÜR**; hücrelerin 9/10'u negatif (yalnız OffE k=2 +0.038).
- Şef teşhisi (mekanik): 50/50 onek_uygulandi=1, onek_cift=0, govde_normalize=1, sözlük 250002, param 278,043,648, kshot/sha H02 ile aynı, plasebo 0; kontrol satırı (emrecan, öneksiz) H04'ü bit-bit üretti (metrik_ayni_H04=1) → **kurulum hatası bulunmadı**; ortak t3 kod yolu doğrulandı → H06a (e5 kullanmıyor) bloke edilmedi.
- Açık teşhis (deney-tahlilci, CPU): Normalize (L2) × LogisticRegression C=1 aşırı düzenlileştirme hipotezi / e5 anizotropisi / önek — donmuş-gömme sondası. Kart kararı bu teşhisle değişmez; sonuç kartın Sonuç bölümüne ve makalede yoruma.
- 2026-10-02 02:04: **Determinizm testi GEÇTİ** — `tekrar_H04 offe k2 s3` valfs 0.38367658276125094, val 0.23736205808508684 ve preds_val birebir aynı → H04'ün OffE k=2 çöküşleri CPU yükü artefaktı DEĞİL; tahlil-tur2 §1b açık testi kapandı. GPU koşumları deterministik.
- 2026-10-02 02:05: H06a (seçim gömmesi mmpnet → emrecan, ebeveyn H04) ayrık başlatıldı, ≈74 dk.
- 2026-10-02 02:10 (şef kararı, teknik): TTC baseline, 2 sa sınırı için bölünmüş p01..p10 parçaları yerine **bölünmemiş özgün kuyruk** `k3-baseline-ttc` (52 satır; `_bolunmus/`'tan birebir kopya, sha aynı) olarak ayrık başlatılacak. Gerekçe: ayrık süreç 2 sa sınırından bağımsız (15:00 istisnası), tek kuyrukta aşama 1/2 kapıları otomatik çalışır; beklenti `k3-baseline-ttc.beklenti.json` parçalarınkiyle aynı sha (1c95de05…), koşumdan önce yazılmıştı. p01..p10 BAŞLATILMADI → İPTAL (yerine geçti). Satırlar/protokol değişmedi.
| 2026-10-02 02:25 | k4-t3-H06a aşama 2 İHLAL: OffE k=2 TAVAN (H06a s0–s1 ort 0.6105 vs H04 5-seed 0.4763, +0.134 > +0.10) → KUYRUK-DURDU | H06a | seed-eşleşik fark (H06a vs H04 aynı seed): +0.093 / −0.011, ort +0.041; mekanik 8/8 (secim_gomme_emrecan, kshot_gecerli, plasebo 0); kontrol satırı metrik_ayni_H04=1 | Kısmi-seed artefaktı: H04 5-seed referansı çöken s2/s3'ü içeriyor (tur-1 emsalleri) | Kod değişmedi; kalan 42 aşama-3 satırı `k4-t3-H06a-a3` (beklenti = özgün aşama-3 kuralları); kartın 5-seed tavanı k4_karar.py'de | yok |
- Not: kuyruk günlüğünde gate alt sürecinin çıktısını okurken `UnicodeDecodeError (cp1254)` izleri var (kuyruk.py okuyucu iş parçacığı; kapı raporu yazıldı ve rc doğru döndü) → kozmetik, orkestra dosyasına dokunulmadı; kullanıcıya bildirilecek.
- 2026-10-02 02:45: **H05a ÖLDÜR kesinleşti** (deney-tahlilci teşhisi `sonuclar/tahlil-tur3-H05a.md`): kurulum hatası yok (8 hipotez reddedildi; kontrol satırı 3.374 tahmini bit-bit); donmuş sonda e5 − emrecan −2.4 puan (p=0.004); Normalize×LR(C=1) etkisi ≈+1 puan (baskın değil); anizotropi destekli. Aşama-3 İHLAL'i (k=32 −0.102 vs −0.10) kartın ters riski (3) olarak önceden yazılıydı; eşik gevşetilmedi. Kırmızı bayrak açık 0. Vekil K1 tuttu, K2 k=2 tuttu (sınırda), K2 k=4 tutmadı.
- Şef kararı: e5 için K5 ablasyonu YOK (bütçe; ÖLDÜR'ü çevirmek için ≥+6 puanlık baş etkisi gerekir, sondada en büyük +2). Makalede "SetFit varsayılan protokolünde e5 ≈ kök baseline" diye yazılır; "e5 Türkçe için kötü" yazılmaz.
- Durma sayacı: tur-3'te H05a TUT değil; H06a bekleniyor (H06a TUT ve Δ ≥ 1.0 değilse sayaç 1).

## K4 tur 3 — H06a (2026-10-02 03:40)
- `k4-t3-H06a` (a1+a2, 10 koşum) + `k4-t3-H06a-a3` (42) = 52 koşum rc=0. Aşama-3 kapısı İHLAL: OffE k=2 TAVAN (s2–s4 kısmi).
- `k4_karar.py` (sha c9088d96…, 0.05/0.10): Δ_ana **+1.74 puan** (0.6061 vs 0.5887), 31/50, p=0.039 → TUT koşulları sağlanıyor ANCAK 5-seed hücre tavanı İHLAL (OffE k=2 +0.114 > +0.10) → **İNCELE**. Sözleşme M6: İNCELE'de TUT verilmez → teşhis turu (deney-tahlilci) açıldı.
- Şef notu (karar değil): H06a OffE k=2 hücresi 0.590 ≈ H02 0.588 → tavan, ebeveyn H04'ün bu hücredeki çöküşlerinden (0.476) kaynaklanıyor olabilir; teşhis bunu sınayacak. **İNCELE'nin TUT'a çevrilmesi protokol yorumudur → KULLANICI KARARI (sabah).**
- **K4 kapanışı:** tur-3'te TUT yok → durma sayacı 1; K4 bütçe payı tükendi (tur-3 ≈2.75 sa) → K5'e geçilir (bütçe kuralı). Harcanan ≈17.0 sa / 32 (H04 1.3 + H05a 1.45 + tekrar 0.02 + H06a 1.3 eklendi).
- 03:42: TTC baseline (`k3-baseline-ttc`, 52 satır, ≈8.7 sa) ayrık başlatıldı — K3 rakip baseline'ı, kullanıcı sırası "en son"; TTC sonuçlarına K5'e kadar bakılmaz (ön-kayıt: TTC yalnız K5 doğrulaması).

| 2026-10-02 | k4-t3-H06a aşama-2 (02:25) ve a3 aşama-3 (03:35) kapıları İHLAL + `k4_karar.py` İNCELE: OffE k=2 5-seed hücre farkı H06a − H04 **+0.114 > +0.10** | sızıntı (k-shot ∩ val/valfs; metin yakın-kopya) · yanlış split · metrik hesabı · sınıf etiketi karışması · yinelenen id · yanlış önbellek · yanlış dosya · plasebo · sarmalayıcı · seed · ebeveyn hücresi artefaktı | id kesişimi (0/50) · normalize metin eşleşmesi (1/1,550, tam val, valfs değil) · bölme sayımı ve id/sıra = H04 (50/50) · 250 koşum metrik yeniden hesap (fark 0.0) · bağımsız havuz+KMeans yeniden seçimi (50/50 birebir) · 48 metnin CPU'da yeniden gömülmesi (kos ≥ 0.9999998) · sha üçlüsü 50/50 · kontrol satırı 3,374 tahmin bit-bit · determinizm testi (02:04) | **Arıza yok.** Aşım, ebeveyn H04'ün aynı hücredeki iki gerçek, deterministik OFF-çöküşünün (s2, s3; + s4 yarı-çöküş) H06a'da yinelenmemesinden. H06a hücresi 0.590 = H02 düzeyi (+0.003). Çöken seed'ler nötrlenince fark +0.03…+0.05. Onarım vekil ön-kaydında (cbbf3708…) öngörülmüştü | Yok. Eşik değişmez. Kart İNCELE'de kalır, TUT-eşdeğeri sayılıp sayılmayacağı **kullanıcı kararı** (tahlil-tur3-H06a §4) | yok |
- 2026-10-02 04:00: **H06a İNCELE teşhisi** (deney-tahlilci, `sonuclar/tahlil-tur3-H06a.md` sha fa0a2c64…): **hata bulunmadı** (14 hipotez reddedildi: sızıntı 0/50, split/değerlendirme kümesi aynı, 250 koşumda metrik yeniden hesap farkı 0, bağımsız yeniden seçim 50/50, kontrol satırı bit-bit). +0.114'ün %61'i H04'ün iki deterministik çöküşünün onarımı; H06a hücresi 0.590 ≈ H02 0.588. Kötü-5 hariç Δ +0.76 (p=0.154); set bazında OffE +3.66, TSAT −0.19 (TSAT k=16 5/5 negatif). Vekil K1/K2 k=2 tuttu (ρ=0.85). İNCELE çözümü (a/b) kullanıcıda; tahlilcinin zayıf tercihi (b) koşullu.
- **Bütçe açığı (tahlilci bulgusu, şef doğrulayacak):** test değerlendirmesi bütçe sayacında yok; koşumlar model kaydetmediğinden test = yeniden eğitim (tahmini ≈18 sa) → 32 sa aşılır. Protokol/bütçe kararı → kullanıcı.

## K5 hazırlığı (2026-10-02 05:15, deney-yurutucu; şef denetimi)
- İki aday için TTC val doğrulaması hazır, **BAŞLATILMADI**: `varyantlar/K5_H04_ttc/`, `varyantlar/K5_H06a_ttc/`; kuyruklar `k5-ttc-H04` / `k5-ttc-H06a` (27 satır, 25 ızgara, ≈6 sa); beklentiler yalnız mutlak kurallar (`_yazildi` 05:12); karar betiği `scripts/k5_ttc_karar.py` (ön-kayıt madde 3 birebir; sentetik 13/13). TTC baseline sonuçları ve TTC test okunmadı.
- Seçim dosyaları: iki bağımsız kod yoluyla 25/25 birebir; val/val_fewshot/test kesişimi 0; yalnız train (2720 belge); 1 ve 2 thread'de bayt-bayt aynı.
- **Tekrarlanabilirlik bulgusu (hata değil):** k-means "merkeze en yakın üye" seçiminde eşit uzaklıklı üyelerde dondurulmuş kod seçimi kayan nokta yuvarlamasıyla yapıyor (TTC'de H04 6, H06a 10 kümede belgelenen "eşitlikte ilk" kuralından farklı). Seçim deterministik; OffE/TSAT'ta da aynı kod koştu → sonuçları etkilemez; makalenin tekrarlanabilirlik notuna yazılır.
- Ertelenen ebeveyn-göreli tavan kuralı (T): şef kararı **T = 0.10** (K4 kartlarının hücre tavanıyla tutarlı); aday dondurulup TTC baseline bittikten sonra, K5 başlamadan `_ek_yazildi` damgasıyla eklenecek.
- CPU yükü notu: 03:59–04:45 arası TTC baseline GPU'da koşarken CPU'da gömme (2 thread) → bu aralıktaki TTC baseline `egitim_sure_sn` değerleri şişmiş olabilir (doğruluk etkilenmez; GPU deterministik).
- H06a seçilirse: tahlil-tur3-H06a §4b'nin "tarihli ek, K5 TTC seçim dosyaları üretilmeden önce" sıralama şartı artık sağlanamaz (dosyalar iki aday için simetrik, yalnız train'den üretildi; adaylar arası seçimi etkileyemez) → ek metninde beyan edilmeli.

## KULLANICI KARARI 1 — nihai aday DONDURULDU (2026-10-02 07:40)
- **Nihai aday: `H04_setfit_emrecan_h02sec`** (H02 k-means seçimi mmpnet uzayında + gövde emrecan@7e10e2fb; K4 sonunda dondurulan tam konfigürasyon). Karar anında TTC baseline KOŞUYOR (`k3-baseline-ttc.KUYRUK.done` yok); TTC sonuçlarına bakılmadı → ön-kayıt madde 3 ("TTC sonucu hiçbir seçimi etkilemez") korunuyor.
- **H06a:** İNCELE olarak kalır, TUT-eşdeğeri sayılmaz; makalenin **Sınırlılıklar** bölümüne İNCELE notuyla girer (Δ +1.74, p=0.039; OffE k=2 5-seed hücre tavanı +0.114 > +0.10; teşhiste hata yok; kazancın çoğu H04 çöküşlerinin onarımı; kötü-5 hariç Δ +0.76, p=0.154). Ayrıca H04'ün planlı ablasyonu (a) olarak bileşen tablosunda raporlanabilir.
- K5 TTC kuyruğu: yalnız `k5-ttc-H04` koşulacak (sha 30936af88ddaa230…, beklenti sha 4fdb1cb46570e9cd…). `k5-ttc-H06a` **KAPANDI — aday seçilmedi** (başlatılmadı; dosyalar arşivde).
- Durma sayacı: tur-3'te TUT yok → 1 (değişmedi).

## KULLANICI KARARI 2 — "A": tam test ızgarası, bütçe 51 sa (2026-10-02 ~07:45)
- konu.md'ye tarihli ek yazıldı (sha önce 88e16ba4…, sonra 3d4e35be…): bütçe 32 → 51 sa; test ızgarası daraltılmaz; test TTC val kararından SONRA tek seferde; her test koşumu karşılığı val koşumunu bit-bit üretmeli, üretemezse kuyruk durur + kullanıcıya bildirim.
- **K5 test kipi (rakip koşturucusu, kullanıcı onaylı):** diff `scratchpad/k5_test_kipi.diff` (65 satır) kullanıcıya gösterildi ve onaylandı. İçerik: `--k5-test`, `--val-referans`; eğitimden önce yalnız ret denetimleri (Türkçe k-shot, kısaltılmamış; `sonuclar/test-kilidi.json` acik=true; referans aynı (set,k,seed)); val tahminlerinden SONRA bit-bit denetim (val/valfs makro-F1 + doğruluk `==`), fark → `k5_test_RED.json` + rc=98, test değerlendirilmez; eşleşirse ayrı `metrics_test.json` + `preds_test.jsonl`; `metrics.json`'a test anahtarı yasağı aynen. Eğitim yolu değişmez.
- **Uygulama sırası (şef):** `scripts/rakip_kos.py` (sha e0cd0a69…) TTC baseline koşarken DEĞİŞTİRİLMEZ (her koşum dosyayı yeniden okur). TTC bitince önce **KURU DENEME** (kullanıcı tercihi) yalıtılmış sandıkta: gerçek test.jsonl kopyalanmaz/okunmaz, sahte test = val_fewshot kopyası (beklenen: test_macro_f1 == valfs_macro_f1); 8 madde (4 ret denetimi, kısaltılmış reddi, tam koşum bit-bit + sahte test, bozuk referans → rc=98, bayraksız koşum bit-bit). Geçerse gerçek dosyaya uygulanır, sha'lar günlüğe.
- `scripts/ayrik_baslat.py`'ye `--ilk-hatada-dur` iletimi eklendi (kuyruk.py'nin mevcut seçeneği; test kuyrukları ilk rc≠0'da durur). Orkestra dosyaları değişmedi.
- CPU'da ret denetimi denemesi: koşturucu GPU denetimini ret denetimlerinden önce yaptığı için CUDA gizliyken sınanamadı (beklenen); tümü GPU penceresine ertelendi (TTC koşarken GPU'ya ikinci süreç sokulmaz).

## K3 TTC baseline (2026-10-02 12:45)
- `k3-baseline-ttc` 52/52 rc=0 (9.2 sa; aşama 1/2 otomatik GEÇTİ). Aşama-3 kapısı **İHLAL** (rc=2): üst sınır 0.92 ("literatürde görülmemiş kadar iyi"; tam-veri BERTurk 92.2 F1, Yıldırım 2024) aşıldı — FT k=16 0.9242, SetFit k=32 0.9268, FT k=32 0.9522 (n=5). Diğer: SetFit k=2/4/8/16 = 0.798/0.869/0.897/0.905; FT k=2/4/8 = 0.528/0.769/0.893.
- Kural (ilke 11/14): K5'e geçilmez → teşhis (deney-tahlilci, CPU): train↔val yakın kopya sızıntısı, literatür çıpasının protokol uygunluğu, val küçüklüğü (340), metrik denetimi. Aday (H04) 07:40'ta dondurulduğu için TTC baseline sonuçlarının okunması ön-kayda aykırı değil.
- Paralelde GPU'da K5 test kipi KURU DENEMESİ (OffE, yalıtılmış sandık, sahte test) — TTC'den bağımsız.

## K5 test kipi — KURU DENEME GEÇTİ ve UYGULANDI (2026-10-02 ~12:55)
- Yalıtılmış sandık (gerçek test.jsonl kopyalanmadı/okunmadı; sahte test = OffE val_fewshot kopyası), referans `20261001-022457_baseline_setfit_mmpnet_offe_k8_s0`. 8/8 madde GEÇTİ (`sonuclar/k5_test_kipi_kuru_deneme.json`):
  1–5 ret denetimleri (kilit yok / kilit kapalı / referans yok / referans (set,k,seed) uyumsuz / kısaltılmış) → eğitimden önce red;
  6 tam koşum: val+valfs makro-F1 ve doğruluk referansla **bit-bit aynı**, sahte test_macro_f1 == valfs_macro_f1 ve test_accuracy == valfs_accuracy, metrics.json'da test anahtarı yok;
  7 bozuk referans (valfs +1e-12) → **rc=98**, `k5_test_RED.json` var, `metrics_test.json` YOK;
  8 bayraksız koşum → val bit-bit aynı, metrics_test yok (davranış değişmedi).
- `scripts/rakip_kos.py` sha256 **e0cd0a69e1a04276… → 0f7b5bee037b877f…** (diff 42 satır değişiklik = onaylı `sonuclar/k5_test_kipi.diff`, sandıkta sınanan dosyayla birebir). Önceki sürüm `rakip/_arsiv/rakip_kos.py.e0cd0a69.bak`. Uygulama TTC baseline BİTTİKTEN sonra (12:41); hiçbir koşum yeni sürümle koşmadı.
| 2026-10-02 12:45 | k3-baseline-ttc aşama 3 İHLAL: val makro-F1 > 0.92 (FT k16 0.9242, SetFit k32 0.9268, FT k32 0.9522) | — (K3 baseline) | yakın-kopya taraması (TF-IDF ≥0.8 / 5-shingle ≥0.5), yakın kopyalar çıkarılmış yeniden hesap, metrics↔preds 50/50, aynı-split TF-IDF+LinearSVC tam-veri referansı, bootstrap GA | **Sızıntı yok; çıpa uygunsuz.** Val'in %10.9'u train'de yakın kopyalı (ajans haberleri), k-shot havuzuna nadiren giriyor; çıkarılınca hücre etkisi ≤0.0003, tümü çıkarılsa düşüş 0.004–0.009 (iki hücre hâlâ >0.92). 92.2 çıpasının protokolü belirsiz; literatürde 94.0 F1 (Doğru ve ark. 2021) var; bu split'te TF-IDF+SVM tam veri 0.962 (GA 0.940–0.980) | K3 sonuçları geçerli; ek tablo: yakın kopyaları çıkarılmış 303 belgelik val (preds'ten, birincil metrik değişmez). K5 beklentisindeki aynı 0.92 kuralı → kullanıcı kararı | yok |
- 2026-10-02 13:05: TTC tavan teşhisi `sonuclar/teshis-k3-ttc-tavan.md` (+ .json, `scripts/teshis_k3_ttc_tavan.py`). 5 seed'le güncel: SetFit k2 0.758, FT k2 0.499, SetFit k8 0.900, FT k8 0.900. Spor sınıfı doygun; hata kütlesi ekonomi↔teknoloji, siyaset→ekonomi.

## K5 başlangıcı (2026-10-02 21:05–21:10)
- **KULLANICI KARARI (TTC tavanı):** "Tavanı güncelle". `kuyruk/k5-ttc-H04.beklenti.json` koşumdan ÖNCE tarihli ekle güncellendi (sha 4fdb1cb4… → e972a937…; özgün `kuyruk/_arsiv/k5-ttc-H04.beklenti.4fdb1cb4.json`): 7 kuralda mutlak üst 0.92 → 0.98 (teşhis atıflı); baseline-göreli tavan T=+0.10 eklendi (baseline_setfit_mmpnet_ttc 5-seed ort.: k2 0.7581, k4 0.8687, k8 0.9003, k16 0.9049, k32 0.9268). Karar kuralı (madde 3) değişmedi.
- 21:05 `k5-ttc-H04` (27 satır, ≈6 sa) ayrık başlatıldı (yeni koşturucu sha 0f7b5bee…, test kipi KULLANILMIYOR — bu kuyruk yalnız val doğrulaması).
- **KULLANICI TALİMATI (21:05):** (1) TTC val'deki %10.9 yakın kopya oranı makalede veri seti özelliği olarak raporlanır; (2) test kümelerinde train ile yakın kopya oranı YALNIZ METİNLE ölçülür (etiket/skor yok) → deney-tahlilci `scripts/yakin_kopya_olc.py`; (3) K5'te yakın kopyalar çıkarılmış hâliyle duyarlılık analizi ikincil sonuç → konu.md'ye tarihli ek (21:06; sha 3d4e35be… → 48dc36a6…), H04 TTC sonucu ve test sonucu görülmeden. Tanım teşhis betiğiyle birebir (YK0.8).

## Yakın kopya oranları — val ve TEST (yalnız metin) (2026-10-02 ~21:30, deney-tahlilci; şef denetimi)
- `scripts/yakin_kopya_olc.py` (sha 8f10c719…): tanım konu.md 21:06 ekiyle birebir; önce kapı — TTC val YK0.8 37/340 ve YK0.9 31 referans id kümesiyle birebir — geçtikten sonra test açıldı. Test dosyalarından yalnız id+text (etiket alanı değişkene alınmadı); model/skor yok; runs/ okunmadı. Not: keşifte OffE test ilk satırının yalnız ALAN ADLARI yazdırıldı (değer yok).
- **YK0.8 oranları:** TTC val 37/340 %10.9 · **TTC test 38/340 %11.2** (GA %8.3–15.0) · TTC train-içi %11.1 | OffE val %0.79 · val_fewshot 0/200 · **OffE test 24/3528 %0.68** · train-içi %0.80 | TSAT val %4.4 · val_fewshot 12/300 %4.0 · **TSAT test 16/593 %2.7** · train-içi %3.4. Tam eşit kopya her yerde 0 (K2). Oranlar val/test/train-içi GA'larda örtüşür → korpus özelliği, split/sızıntı hatası değil.
- Duyarlılık alt kümeleri (id listeleri `sonuclar/yakin_kopya_idleri.json`, sha 7e97b82e…): TTC val 303, TTC test 302, OffE test 3504, TSAT test 577 (+ OffE/TSAT val_fewshot alt kümeleri). Makale veri bölümü paragraf taslağı `sonuclar/yakin_kopya_oranlari.md` (son cümle duyarlılık sonucundan sonra).
- **KULLANICI TALİMATI (2026-10-02 ~21:45):** TTC kararı verilip karar dosyası hash'lenip günlüğe yazıldıktan SONRA test kilidi açılabilir ve test kuyrukları başlatılabilir. Kuyruklar bitene kadar hiçbir test skoru okunmaz/yorumlanmaz. rc=98 veya beklenti ihlali → DUR + kullanıcıya bildir. Test kuyrukları deney-yurutucu ile CPU'da hazırlanıyor (başlatılmadı; kilit dosyası yazılmadı).

## K5 test kuyrukları hazırlığı (2026-10-02 ~22:15, deney-yurutucu; şef denetimi) — BAŞLATILMADI, kilit yazılmadı
- `scripts/k5_test_kuyruk_olustur.py`; 4 kuyruk + beklenti (200 satır): `k5-test-offe-tsat-rakip` 100 (≈3.2 sa), `k5-test-offe-tsat-H04` 50 (≈1.4 sa), `k5-test-ttc-setfit` 25 (≈6.1 sa), `k5-test-ttc-ft` 25 (≈3.1 sa). Referans eşleme 200/200 (tsat k16 s3 yetim rc=96 elendi). Komutlar referansla bayt-bayt aynı + `--k5-test --val-referans`. Beklentiler: sonlu, kisaltilmis/gpu_tasma, val eşitliği; test metriği kuralı 0. CPU kontrolleri GEÇTİ.
- **ENGEL:** `varyantlar/K5_H04_ttc/varyant_kos.py` (sha faa8f684…) koşulsuz `test_kilidi_kur` → test kipinde test.jsonl okunurken koşum düşer (eğitim boşa). `k5-test-ttc-H04` üretilmedi. Önerilen ince sarmalayıcı (dondurulmuş dosyayı değiştirmeden yükler, yalnız --k5-test ile korumayı etkisizleştirir) `scratchpad/K5_H04_ttc_test_varyant_kos.py` → KULLANICI ONAYI bekleniyor (test kilidi koruması).
- Notlar: rc=98 hem test-kipi RED hem kosum.py zaman aşımı → ayrım `k5_test_RED.json` varlığıyla; leaderboard'da `test_` önekli koşumlar dışlanacak; FT bit-bit tekrar üretilebilirliği ilk kez sınanacak (her FT kuyruğunun aşama 1'inde FT satırı).

## KULLANICI KARARI — ince sarmalayıcı onaylı + üç ek (2026-10-02 ~22:40)
- **İnce sarmalayıcı** `varyantlar/K5_H04_ttc_test/varyant_kos.py` sha256 **f09d8f291efe818d669908ad94d15103aeafc6aa042c8094d22cfd4dde3bd0e5**. Dondurulmuş `varyantlar/K5_H04_ttc/varyant_kos.py` (sha faa8f6846747c2cb…, DEĞİŞMEDİ) modül olarak yüklenir; yalnız `--k5-test` ile çalışır (yoksa SystemExit); `test_kilidi_kur` etkisizleşir; eğitim/seçim/gövde/argümanlar aynı. Test kilidi koşturucuda korunur (kilit dosyası acik=true, --val-referans (set,k,seed), val bit-bit → aksi rc=98).
- **Komut farkı (TTC H04 test kuyruğu):** referans komut `[python, varyantlar/K5_H04_ttc/varyant_kos.py, <argümanlar>]` → test komutu `[python, varyantlar/K5_H04_ttc_test/varyant_kos.py, <aynı argümanlar>, --k5-test, --val-referans, <ref>/metrics.json]`. Tek fark betik yolu + 2 bayrak; diğer 4 kuyrukta yalnız 2 bayrak.
- **Ek (1):** üretici `scripts/k5_test_kuyruk_olustur.py` (sha 9011ddb3… → cda38416…) TTC H04 kuyruğunu ancak `sonuclar/karar-K5-ttc.md` VAR ve sha256'sı bu günlükte KAYITLI ise üretir (aksi RED; geçici kökte sınandı: dosya yok → RED, sha günlükte yok → RED, sha günlükte → geçti). Ayrıca k5-ttc-H04.KUYRUK.done şartı sürüyor.
- **Ek (2):** `k5-test-ttc-setfit` (25 satır, ≈6.1 sa; başlatılmamıştı, `kuyruk/_arsiv/k5-test-ttc-setfit.bolunmeden.*`) ikiye bölündü: `k5-test-ttc-setfit-p1` seed 0–2, 15 satır, ≈3.6 sa (beklenti sha 8217b76237e9df36…); `k5-test-ttc-setfit-p2` seed 3–4, 10 satır, ≈2.5 sa (beklenti sha b0f7633bc7ac5b26…). Beş hazır kuyruğun kontrolü rc=0, hata 0.
- **Ek (3):** FT'de (ya da herhangi bir koşumda) val bit-bit tutmazsa TOLERANS EKLENMEZ; kuyruk durur (--ilk-hatada-dur + rc=98), neden teşhis edilir, seçenekler kullanıcıya sunulur, DURULUR.
- Test kilidi (`sonuclar/test-kilidi.json`) yalnız TTC kararı kaydedildikten (karar dosyası + sha günlükte) sonra açılır.

## K5 — TTC VAL DOĞRULAMASI KARARI (2026-10-03 03:06)
- `k5-ttc-H04` 27/27 rc=0 (6.0 sa; aşama 1/2 otomatik, aşama 3 elle GEÇTİ — güncellenmiş tavanlarla).
- `scripts/k5_ttc_karar.py --aday H04` (sha fb7792faa76e503c…; ön-kayıt madde 3 birebir): aday 0.8999 vs baseline_setfit_mmpnet_ttc 0.8717 → **Δ_5k +2.82 puan**, 20/5/0, Wilcoxon tek yönlü W=276, **p=0.00072637** → **KARAR: GENELLEŞTİ (3. sette)**. Hücreler: k2 +0.024, k4 +0.005, k8 +0.032, k16 +0.049, k32 +0.031.
- **Karar dosyası `sonuclar/karar-K5-ttc.md` sha256: 1df39c6f2839d4ad98feee7b493caf6f19edcb8bc669ba7d937e363f6cd19b85**
- Sıra (kullanıcı talimatı): karar kaydedildi → test kilidi açılabilir → test kuyrukları (rc=98 / beklenti ihlali → DUR). Duyarlılık (303 belgelik val, ikincil) preds'ten hesaplanacak; kararı değiştirmez.

## TEST KİLİDİ AÇILDI ve test kuyrukları başladı (2026-10-03 03:06)
- `sonuclar/test-kilidi.json` (sha 73ee2fd61d466425…) acik=true; karar-K5-ttc.md sha 1df39c6f… atıflı. Açılış, karar dosyası hash'i günlüğe yazıldıktan SONRA.
- `k5-test-ttc-H04` üretildi (karar ön koşulu + KUYRUK.done GEÇTİ; 25 satır, ≈5.95 sa; komut farkı = betik yolu K5_H04_ttc → K5_H04_ttc_test + 2 bayrak); kontrol rc=0.
- Seri sıra (GPU'da asla eşzamanlı değil): k5-test-offe-tsat-rakip (100, ≈3.2 sa; aşama 1'de FT satırı → FT bit-bit ilk sınama) → k5-test-offe-tsat-H04 (50) → k5-test-ttc-ft (25) → k5-test-ttc-setfit-p1 (15) → p2 (10) → k5-test-ttc-H04 (25). Hepsi `--ilk-hatada-dur`; rc≠0 veya KUYRUK-DURDU → DUR + kullanıcıya bildirim; tolerans eklenmez.
- **Test skorları kuyruklar bitene kadar OKUNMAZ** (metrics_test.json / preds_test.jsonl açılmaz; izleme filtresi yalnız rc ve kuyruk olayları).
- 03:06 k5-test-offe-tsat-rakip ayrık başlatıldı (popen 19968 / kuyruk pid 2412).
- 2026-10-03 ~03:30 **Duyarlılık (i), ön-kayıtlı ikincil** (`sonuclar/k5-ttc-duyarlilik.md` sha f2a1972e…, betik `scripts/k5_ttc_duyarlilik.py` 0bde581e…): yakın kopyalar (yk0.8) çıkarılmış TTC val 303 belge → Δ_5k **+2.82** puan, 19/6/0, W=278, **p=5.77e-4** → ölçüt alt kümede de karşılanıyor (birincil +2.82, p=7.26e-4). Doğrulama: 50/50 tam-val yeniden hesap farkı 0. yk0.9 (309): +2.85, p=4.56e-4. Çıkarılan 37 belgede fark +2.3, kalan 303'te +2.8 → kazanç yakın kopyalardan gelmiyor. Birincil karar ve kazanan değişmez. Test bölmesine dokunulmadı.
- 2026-10-03 03:36: k5-test-offe-tsat-rakip aşama 1 (SetFit + **FT** satırı) ve aşama 2 kapıları otomatik GEÇTİ → **FT'de de val bit-bit tekrar üretildi** (rc=98 yok, k5_test_RED.json 0); aşama 3 (92) koşuyor. Test skorlarına bakılmadı.
- 2026-10-03 06:20: k5-test-offe-tsat-rakip 100/100 rc=0 (3.2 sa), aşama 1/2 otomatik + aşama 3 elle GEÇTİ, k5_test_RED 0, metrics_test.json 100 (AÇILMADI). → k5-test-offe-tsat-H04 (50, ≈1.4 sa) ayrık başlatıldı (--ilk-hatada-dur; popen 11412 / pid 19624; bekle bkfqx7jgg; monitor b1v7s1gej).
- 2026-10-03 07:43: k5-test-offe-tsat-H04 50/50 rc=0 (1.4 sa), a3 GEÇTİ, RED 0; metrics_test toplam 150 (AÇILMADI). → k5-test-ttc-ft (25, ≈3.1 sa) ayrık başlatıldı (--ilk-hatada-dur; popen 13024 / pid 12508; bekle b0n9jf8tn; monitor bboyghc7o).
- 2026-10-03 10:51: k5-test-ttc-ft 25/25 rc=0 (3.1 sa), a3 GEÇTİ, RED 0; metrics_test toplam 175 (AÇILMADI). → k5-test-ttc-setfit-p1 (15, ≈3.6 sa) ayrık başlatıldı (--ilk-hatada-dur; popen 24816 / pid 17620; bekle b8id60fxk; monitor b87zgeobl).
- 2026-10-03 14:24: k5-test-ttc-setfit-p1 15/15 rc=0 (3.5 sa), a3 GEÇTİ, RED 0; metrics_test toplam 190 (AÇILMADI). → k5-test-ttc-setfit-p2 (10, ≈2.5 sa) ayrık başlatıldı (--ilk-hatada-dur; popen 22768 / pid 12380; bekle b8tfdmvqi; monitor bwwc98eyb).
- 2026-10-03 16:49: k5-test-ttc-setfit-p2 10/10 rc=0 (2.4 sa), a3 GEÇTİ, RED 0; metrics_test toplam 200 (AÇILMADI). → SON KUYRUK k5-test-ttc-H04 (25, ≈6 sa) ayrık başlatıldı (ince sarmalayıcı sha f09d8f29…, dondurulmuş K5_H04_ttc faa8f684… değişmedi; --ilk-hatada-dur; popen 6820 / pid 14692; bekle b14mye43f; monitor b4acpntn5).
- 2026-10-03 17:20: k5-test-ttc-H04 aşama 1 ve 2 kapıları otomatik GEÇTİ → ince sarmalayıcı yolu uçtan uca çalışıyor (val bit-bit, RED 0); aşama 3 (22) koşuyor.
- 2026-10-03 22:55: k5-test-ttc-H04 25/25 rc=0 (6.1 sa), a3 GEÇTİ, RED 0.
## TEST KUYRUKLARI TAMAMLANDI (2026-10-03 22:55)
- 6 kuyruk, **225/225 rc=0**, tüm aşama kapıları GEÇTİ, `k5_test_RED.json` = 0 → her test koşumu karşılığı val koşumunun val/valfs makro-F1 + doğruluğunu **bit-bit** üretti (SetFit ve FT; ince sarmalayıcı dahil). metrics_test.json = 225.
- Kuyruklar bitene kadar hiçbir test skoru okunmadı/yorumlanmadı (yalnız dosya sayısı ve rc kontrol edildi). Test skorları ilk kez K5 karar taslağında (deney-tahlilci, mod 3) açılır; tek sefer; test sonucuna göre seçim/ayar/kapsam değişmez.

## K5 KARAR TASLAĞI (2026-10-03 ~23:30, deney-tahlilci mod 3; şef denetimi) — ÇIKIŞ KULLANICIDA
- `sonuclar/karar.md` sha 935bcd4c…; `scripts/k5_test_tablo.py` 874b4b5a…; `sonuclar/k5_test_ana_tablo.csv` 2722291e…; `k5_test_ozet.json` 6c1d3f16…; duyarlılık `k5_test_duyarlilik.csv` ab245d51…. Denetim: 225/225 val_bitbit=1 (FT 75/75), test makro-F1 preds'ten birebir. **Kırmızı bayrak 0.**
- **Test makro-F1, beş k ort. (SetFit-mmpnet / FT-BERTurk / H04):** OffE 52.1 / 48.7 / **57.2** · TSAT 44.1 / 40.8 / **49.7** · TTC 88.2 / 79.2 / **90.4** · üç set 61.5 / 56.3 / **65.8**. H04 15 hücrenin 13'ünde birinci (istisna OffE k=2, k=4).
- H04 − SetFit-mmpnet: üç set **+4.30** (GA +2.48…+6.00), 58/75, Holm p 1.7e-6; OffE +5.12, TSAT +5.64, TTC +2.14 (hepsi Holm p<0.01). H04 − FT-BERTurk: +9.50, Holm p 8.5e-10. (Tanımlayıcı; karar val'de.)
- Duyarlılık (ii): OffE/TSAT ≤0.1 puan değişim; TTC'de H04−SetFit +2.14 → **+1.63** (Holm p 0.033). Val duyarlılığında (i) değişmemişti → makalede ikisi birlikte.
- Val→test: sıralama üç sette korunuyor; sistematik test>val yok. Sarı: S1 TSAT seçim iyimserliği (≈−2.5 puan fazla düşüş), S2 TTC yakın kopya duyarlılığı, S3 OffE k≤4'te kazanç yok (k=2 −5.5, 2 çöküş), S4 TSAT ECE bedeli.
- Tahlilci önerisi: **(a) GEÇTİ**, dar tez cümlesiyle; B tanımı uyuşmuyor, C desteklenmiyor (kapılar YEŞİL). Eksik: `sonuclar/ablasyon.csv` (val koşumlarından derlenebilir).
- **Bütçe:** tahlilcinin günlük kalemlerinden türettiği harcama ≈51.9 sa → 51 sa bütçenin ≈0.9 sa üstü (şef doğrulaması: TTC baseline 9.2 + K5 TTC 6.0 + test 19.6 gerçekleşen, tahminlerin üstünde). Kullanıcıya bildirilecek.
- **KULLANICI KARARI — K5 ÇIKIŞI (2026-10-03 23:13): A — GEÇTİ** (iyileştirme makalesi, tahlilcinin dar tez cümlesiyle; sınırlılıklar: OffE k≤4, TSAT seçim iyimserliği, TTC yakın kopya duyarlılığı, H06a İNCELE, bütçe ≈0.9 sa aşımı). Karar taslağı `sonuclar/karar.md` sha 935bcd4c…. → K6 devir.

## Bütçe sayacı — K5 kapanışı (2026-10-03, deney-tahlilci; K6 devri)

*Üst bölümdeki boş "Bütçe sayacı" şablonu ile 2026-10-01 21:45 tarihli ara sayaç değiştirilmedi; bu bölüm kapanış sayımıdır.*

**Kaynak.** `scripts/k5_butce_sayaci.py` → `sonuclar/butce_sayaci.csv` (CPU; runs/ salt-okunur).
- Gerçekleşen süreler kuyruk damgalarından alındı: `runs/kuyruklar/*.KUYRUK.done` → `sure_sn`. Bu duvar saatidir ve aşama kapılarının CPU süresi de içindedir.
- Damgası olmayan kuyruklarda koşum damgalarının toplamı (`runs/*/.done`) ya da BILDIRIM.log başlangıç/bitiş zamanları kullanıldı.
- Damgalı kuyruklara ait koşumlar ikinci kez sayılmadı.
- CPU analiz süresi (tahliller, teşhisler, bu paket) GPU bütçesine sayılmadı.

| faz | kalem | koşum | sa | kaynak |
|---|---|---|---|---|
| K1/K2 | duman/ölçüm (`sonuclar/k3_duman`, runs/ dışı) + kurulum koşumları | — | ≈1.00 | **tahmin** (günlük 2026-10-01 21:45 sayacı) |
| K3 | `k3-kapiA` (kapı A + A2) | 22 | 0.371 | damga |
| K3 | `k3-baseline` (süreç 2 sa sınırında ÖLDÜ; damga yok) | 77 | 2.024 | BILDIRIM.log 02:21:13 → son koşum 04:22:41 (koşum toplamı 1.878) |
| K3 | `k3-baseline-r-p01` (kalan 26) | 26 | 0.873 | damga |
| K3 | `k3-kapiB-p01` (OOM, durdu) | 3 | 0.286 | damga |
| K3 | `k3-kapiB-v2-p01` … `p04` | 3+1+1+1 | 0.490 + 1.414 + 1.133 + 1.127 = 4.164 | damga |
| K3 | `k3-baseline-ttc` (TTC baseline, 52) | 52 | 9.176 | damga |
| **K3 ara toplam** | | | **16.894** | |
| K4 t1 | `k4-t1-H01-p01/p02` | 31+20 | 0.775 + 0.517 = 1.292 | damga |
| K4 t1 | `k4-t1-H02-p01` (şef hatası, durduruldu, rc=96) | 1 | ≈0.02 | **tahmin** (≈1 dk; koşum süresi damgasız) |
| K4 t1 | `k4-t1-H02-p01b/p02` | 32+20 | 0.860 + 0.595 = 1.455 | damga |
| K4 t1 | `k4-t1-H03-p01/p02` | 32+20 | 0.887 + 0.558 = 1.445 | damga |
| K4 t2 | `k4-t2-H04` | 52 | 1.301 | damga |
| K4 t2 | `k4-t2-H04-tekrar` (determinizm testi) | 1 | 0.012 | damga |
| K4 t3 | `k4-t3-H05a` | 52 | 1.434 | damga |
| K4 t3 | `k4-t3-H06a` + `k4-t3-H06a-a3` | 10+42 | 0.154 + 1.157 = 1.311 | damga |
| **K4 ara toplam** | | | **8.27** | |
| K5 | `k5-ttc-H04` (TTC val doğrulaması) | 27 | 5.999 | damga |
| K5 test | `k5-test-offe-tsat-rakip` | 100 | 3.224 | damga |
| K5 test | `k5-test-offe-tsat-H04` | 50 | 1.370 | damga |
| K5 test | `k5-test-ttc-ft` | 25 | 3.138 | damga |
| K5 test | `k5-test-ttc-setfit-p1` / `-p2` | 15+10 | 3.534 + 2.418 = 5.952 | damga |
| K5 test | `k5-test-ttc-H04` | 25 | 6.096 | damga |
| **K5 ara toplam** | | | **25.779** (TTC val 5.999 + test 19.780) | |
| **TOPLAM** | ölçülen 50.92 + tahmini 1.02 | 751 koşum dizini | **≈ 51.9 sa** | |

- **Bütçe:** 20 → 32 → **51 sa** (iki kullanıcı kararı: 2026-10-01 ve 2026-10-02 ~07:45). **Gerçekleşen ≈ 51.9 sa → AŞIM ≈ 0.9 sa (%1.8).**
  Yalnız ölçülen kalemler (50.92 sa) bütçenin içinde kalıyor; aşım, ölçülmemiş K1/kurulum tahmini (≈1.0 sa) eklenince oluşuyor.
  Aşım karar taslağında beyan edildi (`karar.md` §8.10, §9) ve kullanıcının K5 çıkış kararındaki sınırlılık listesinde yer alıyor (2026-10-03 23:13). Makalede Sınırlılıklar / Deney kaydı bölümünde yazılır.
- **Plan ↔ gerçekleşen:**
  - K3: plan ≈ 16, gerçekleşen 16.9 (TTC baseline 8.7 yerine 9.2).
  - K4: pay ≈ 9.6, gerçekleşen 8.3. Bu sürede 3 tur ve 6 kart koşuldu.
  - K5 TTC val: plan ≈ 6, gerçekleşen 6.0.
  - K5 test: 04:00 tahmini ≈ 18. 22:15'te kuyruk tahminlerinin toplamı 19.75 idi; gerçekleşen 19.8.
  - Aşımın kaynağı, test değerlendirmesinin yeniden eğitim gerektirmesi (koşumlar model kaydetmedi) ve TTC'nin uzun belgeleri.
- **Tur sayacı:** K4'te 8 tur sınırının 3'ü kullanıldı.
  - Koşulan kartlar (6): tur 1 H01 / H02 / H03, tur 2 H04, tur 3 H05a / H06a.
  - Kapanan kartlar (2): H05b, H06b, "dal seçilmedi".
  - Durma sayacı 1 (tur-3'te TUT yok). K4 durma kuralıyla değil, **bütçe kuralıyla** kapandı.
  - K5: TTC val bir kez; test kilidi bir kez açıldı (2026-10-03 03:06); 225/225 test koşumu rc=0 ve val bit-bit.
- **Kalan bütçe:** −0.9 sa. Yeni GPU koşumu planlanmıyor; K6 (makale yazımı) GPU gerektirmez.
- **Koşum durumu (2026-10-03 kapanış, `kosum.py --kok . durum`):** 751 koşum dizini, hepsi BİTTİ, KOŞUYOR/ASILI/ÖLDÜ yok.
  - rc ≠ 0 olan 3 koşum, hepsi damgalı ve günlükte kayıtlı: `20261001-041953_baseline_setfit_mmpnet_tsat_k16_s3` (rc=96, yetim, yeniden koşuldu), `20261001-051732_kapiB_onucus_1ep_s0` (rc=1, OOM), `20261001-193133_duman_H02_…` (rc=96, durdurulan kuyruk).
  - `runs/BILDIRIM.log` her koşum dizinini içeriyor (751/751).

## TARİHLİ NOT — bütçe aşımı (şef, 2026-10-03 23:35; kullanıcı talimatı)
- Gerçekleşen ≈51.9 sa / bütçe 51 sa → **≈0.9 sa (%1.8) aşım** (`sonuclar/butce_sayaci.csv`; ölçülen 50.92 sa + K1/kurulum ve durdurulan H02-p01 tahmini ≈1.02 sa).
- **Gerekçe:** (1) TTC baseline bölünmemiş tek kuyrukta 9.2 sa sürdü (plan 8.7; CPU'da eşzamanlı seçim gömmesi 03:59–04:45 ve TTC'nin uzun belgeleri); (2) K5 test kuyrukları 19.78 sa (plan ≈19; test değerlendirme ek süresi ve TTC SetFit k=32 satırları); (3) erken fazlarda ölen k3-baseline kuyruğunun 2.02 sa duvar saati (2 sa bg Bash sınırı; ayrık süreç istisnasından önce) ve kapı B ön-uçuş taşması nedeniyle tekrar. Aşım yalnız tahmini kalem eklenince oluşuyor; ölçülen toplam 50.92 sa < 51.
- Etki: hiçbir koşum bütçe için kısaltılmadı/atlanmadı; protokol değişmedi. Makalede "hesaplama bütçesi" satırında beyan edilir.

## Beyan notları (teslim-kontrol-listesi A; şef, 2026-10-03 23:35)
- `.KUYRUK.done` damgası olmayan iki kuyruk: `k3-baseline` (02:22–04:22; bg Bash 2 sa sınırında süreç öldü; 76/102 bitti, 1 yetim rc=96 damgalı, kalan 26 satır `k3-baseline-r-p01` ile koşuldu — günlük 04:22/04:25) ve `k4-t1-H02-p01` (19:31; şef hatasıyla kapı okunmadan başlatıldı, taskkill ile durduruldu, duman rc=96; yerine `k4-t1-H02-p01b`). Diğer tüm kuyruklar damgalı.
- Durdurulan kuyruk teşhisleri `tesis-*` değil şu adlarla: `sonuclar/teshis-k3-kapiB.md`, `teshis-k3-ttc-tavan.md`, `tahlil-tur3-H06a.md` (H06a aşama-2 kısmi-seed artefaktı da günlük 02:25 arıza satırında).
- Hata analizi dosya adları: listedeki `hata-kirilim.csv` / `scripts/hata_kirilim.py` karşılığı K3.5'te `sonuclar/hata_kirilim_*.csv` + `scripts/analiz_hata_kirilim.py`, kazanan için `sonuclar/hata-kirilim-kazanan.csv` + `scripts/hata_kirilim_kazanan.py` (içerik karşılanıyor; ad farkı kabul edildi).
- K5 seçilen çıkış ayrı dosyada: `sonuclar/karar-secim.md` (karar.md taslağı değişmez). Birleşik replikasyon tablosu: `sonuclar/replikasyon-ozet.md`.
- 2026-10-03: K6 devri — makale_workspace/setfit-turkce-govde-secim (brief sha b8d9428d…, taslak 1239fd74…). Kullanıcı yeniden başlatacak; /makale-uret Faz 1 sonra.

## K5 sonrası keşifsel ek deneyler (2026-10-22; konu.md TARİHLİ EK 2026-10-22)
| tarih | olay | not |
|---|---|---|
| 2026-10-22 | E1 çevrimdışı duman GEÇTİ | ağ denemesi 0; valfs bit-bit = 0.5192307692307692 (`sonuclar/e1_cevrimdisi/SONUC.md`) |
| 2026-10-22 | H06a-K5S kartı damgalandı | sha aa191464…; koşum 0 |
| 2026-10-22 | H07 kartı damgalandı | sha 167f9a5f…; koşum 0; şef: H01 test kipi onaylı (E3 kapsamı), yerel donanım |
| 2026-10-22 18:42 | ARIZA: k5s-test-H06a-offe-tsat 46/50'de durdu | offe k16 s4 rc=98 (900 sn, değerlendirme fazı); neden: eşzamanlı yabancı GPU işi (pid 20140, kullanıcı projesi); kod hatası değil; kalan 4 satır v2 kuyruğunda |
| 2026-10-23 02:20 | E2 H06a-K5S tahlili | Δ +0,97 (GA −0,61..+2,61; p₂ 0,62) ayırt edilemedi; OffE k=2 çöküş onarımı +16,1; kart 17/19 |
| 2026-10-23 02:15 | ARIZA: e3-H07-val aşama-2 kapısı | dejenere tek-sınıf koşumların valfs=1/3 eşitliği (kart muafiyeti); 2 kural → h07_muafiyet_kontrol.py; v2 kuyruğu |
| 2026-10-23 04:50 | H07 val kararı | K1 −11,03 ÖLDÜR; K2 (H07−R, eşit etiket bütçesi) +3,51 p=0,063 ÖLDÜR; test/TTC sürer |

## Arıza (2026-10-23 ~18:24) — e3-H07-test-v2 oturum kapanışında öldü
- Belirti: ilk koşum eğitimin %59'unda rc=0xC000013A; kosum sarmalayıcısı ve zincir süreci de öldü; 0/103 tamamlandı.
- Teşhis: Claude Code oturumu kuyruk başlatıldıktan ~2 dk sonra yeniden başlatıldı; ayrık (DETACHED) süreçler oturum kapanışından kurtulmuyor. Kod/veri hatası değil.
- Önlem: yarım koşum rc=96 damgalı (leaderboard dışı); aynı 103 satır `e3-H07-test-v3` olarak 18:26'da yeniden başlatıldı. Kuyruk koşarken oturum kapatılmayacak.

## TARİHLİ NOT — 2026-10-23 18:40: S5 test tablo betikleri filtresi
- `k5_test_tablo.py` 874b4b5a… → 1677e57b…; `k5_test_yk_kshot.py` c173a052… → 30c6324f…. Keşifsel E2/E3 test koşumları K5 ana tablosundan açıkça adla dışlanır. Önce/sonra: tüm sayısal çıktılar bit-bit aynı (yalnız betik sha alanı değişti). Arşiv: `sonuclar/_arsiv/s5-oncesi/`.
