# Veri Manifesti — TTC-3600 · TSATweets · OffensEval-TR 2020 (+ kapı A: SetFit/sst5, SetFit/SentEval-CR) — konu 1.8 (nlp-8)

**İndirme + hazırlama komutu (WS kökünden):**
```bash
uv venv env/.venv-veri -p 3.11
uv pip install --python env/.venv-veri/Scripts/python.exe pandas pyarrow requests rarfile py7zr "huggingface_hub<1"
PYTHONIOENCODING=utf-8 HF_HOME="$PWD/data/hf_cache" env/.venv-veri/Scripts/python.exe scripts/veri_hazirla.py
```
Tarih: 2026-09-30 · Hedef makine: yerel (<makine>, Windows 11, Git Bash) · Ortam: `env/.venv-veri`
(uv, CPython 3.11.16; numpy 2.4.6, huggingface_hub 0.36.2) — `env/.venv`'e (torch+setfit kurulumu sürüyor)
dokunulmadı. RAR açıcı: Windows yerleşik `C:\Windows\System32\tar.exe` (bsdtar 3.8.8 / libarchive); yedek `rarfile`.

- Betik idempotenttir: ham dosya varsa indirmez, sha256'yı `data/raw/raw_lock.json` ile karşılaştırır (uyuşmazlık = hata);
  split dosyası varsa yeniden üretmez, okur. İki ardışık koşumda ve `--yeniden-split` ile sıfırdan üretimde tüm
  split dosyaları ve jsonl'lerin sha256'ları **birebir aynı** çıktı (bu oturumda doğrulandı).
- Sayısal ayrıntılar (uzunluk, sızıntı, çatışma örnekleri): `data/data_manifest.json`; otomatik tablolar: `data/_tablolar.md`.
- `data/` WS `.gitignore`'da (`data/`); `env/.venv*/` satırı eklendi.
- **Hiçbir HF gated / hesap onayı / lisans kabulü gerekmedi** (API: SetFit/sst5, SetFit/SentEval-CR,
  coltekin/offenseval2020_tr → `gated: false`, `private: false`).

Ortak biçim: `data/<set>/{train,val,test,val_fewshot}.jsonl`, satır başına `{"id","text","label"(int),"label_text"}`,
id'ye göre sıralı. Seed = **42** (numpy `default_rng(42)`), tüm bölmeler sınıf bazlı (stratified).

## Kaynaklar ve bütünlük (V1, V2)

| set | kaynak URL (sabit sürüm) | sürüm | ham dosya | bayt | sha256 (ölçülen) |
|---|---|---|---|---:|---|
| TTC-3600 | `https://raw.githubusercontent.com/denopas/TTC-3600/<commit>/TTC-3600_Orj.rar` | commit `e72a02dc79403a754b2964f81ca1ab43bfbd36e6` (2018-05-06) | TTC-3600_Orj.rar → 3.600 .txt (6 klasör × 600) | 4.050.353 (açılmış 7.799.926) | `378dfe445aea9697fabcbeb0892f9eb49407fb27d6df38929d6bf1f00f458994` |
| TSATweets | `https://raw.githubusercontent.com/sercankulcu/sentiment-analysis-of-tweets-in-Turkish/<commit>/training%20data/{positive,notr,negative}.txt` | commit `9647a08a9f0f6ac117d6f79a65578315b27682d9` (2022-10-24) | positive.txt | 124.912 | `67c938b1da2345bc8ef40f607330f434b642bf3f9176642261e025458029f28d` |
| | | | notr.txt | 110.869 | `a8f0c1da85df82eeedb289896b3c147f858dd704efdbc82e86334f9e9eba78e6` |
| | | | negative.txt | 214.634 | `d8e8680470fde6d5d83397e7a4d1bd92f81be62b9df12307c96dd6c16a67ede2` |
| OffensEval-TR 2020 | `https://coltekin.github.io/offensive-turkish/offenseval2020-turkish.zip` | Last-Modified 2020-05-26 (sabit commit URL'si yok; sha256 kilitli) | zip → 6 dosya (train tsv, test tsv, test etiket tsv, 3 readme) | 2.048.258 (açılmış 4.589.757) | `7977e96255dbc9b8d14893f1b14cbe3dec53c70358503c062c5a59720ec9c2f2` |
| SetFit/sst5 (kapı A) | HF `hf_hub_download(repo_type="dataset", revision=sha)` | sha `e51bdcd8cd3a30da231967c1a249ba59361279a3` | train.jsonl | 1.323.698 | `46bde4fb5abc93ffbadfa9a9f67de17c08a2f535cfb5756c59188d070434f433` |
| | | | dev.jsonl | 171.422 | `4369df4d4229e736fa734af49b342c7d6002c4d8514d9c206a5aa26edc620b79` |
| | | | test.jsonl | 342.783 | `1384216112a34f3d70b6fa210762f3399bb080410c0456ac6e54a5cb413f04b2` |
| SetFit/SentEval-CR (yedek A2) | aynı yöntem | sha `c9ccf96a8fea3c88f5573b8a11228e0122a3c7cc` (varlık doğrulandı, indirildi) | train.jsonl | 427.067 | `b68583b287b40f1a267c8284c2b3e8e6e43d55939ab449efe31a3934410d298e` |
| | | | test.jsonl | 109.117 | `d0741326fedcaf98e3ef615202292c4d4b46b8056a1c256339dc5281ac7bf94a` |

Resmî hash: hiçbir kaynak resmî sha256/MD5 yayımlamıyor → ölçülen değerler kilit dosyasına yazıldı (ilk indirme 2026-09-30).
HF coltekin/offenseval2020_tr deposu yalnız yükleme betiği içerir (sha `f5929ce78946319ba26935319f0738b62bb4d79c`,
lisans etiketi `cc-by-2.0`); betiğin indirdiği zip doğrudan kullanıldı (datasets≥4 betik çalıştırmaz).
Toplam `data/` 51 MB (hf_cache hariç 3.641 dosya; `raw/` 30 MB).

**Önişleme (tüm bölmelere aynı, split öncesi; artırma yok):**
- TTC-3600: UTF-8 (2.346 dosyada BOM, sökuldü; tüm dosyalar geçerli UTF-8), NFC, tüm boşluk/sekme/satır sonu tek boşluğa; boş belge 0.
- TSATweets: satır başına bir tweet; NFC, boşluk daraltma; boş satır 0; **`@kullanıcı → @USER` (650 mention) ve
  `http(s)/www` URL → `URL` (1.423 URL)** — anonimleştirme (V6) ve OffensEval'in resmî önişlemesiyle tutarlılık için
  (otonom karar; gerekçe: kişisel veri + iki tweet setinde aynı girdi biçimi).
- OffensEval-TR: README gereği satır satır, tab'dan bölündü (quoting yok); metin değiştirilmedi (yalnız `strip`).
  Kaynakta @USER/URL maskeli. 3 satır U+FFFD (bozuk kodlama) içeriyor — kaynaktaki hâliyle bırakıldı.
- SST-5 / CR: resmî jsonl aynen; SST-5 `dev` → `val.jsonl`. Dokunulmadı.

## Split (V3, V4)

| set | bölüm | örnek | sınıf dağılımı | kaynak |
|---|---|---:|---|---|
| **TTC-3600** | train | 2.727 | ekonomi 468 · kultursanat 404 · saglik 452 · siyaset 472 · spor 470 · teknoloji 461 | seed=42, stratified %80/10/10 (tekilleştirilmiş 3.407 belgeden) |
| | val | 340 | 58 · 50 · 56 · 59 · 59 · 58 | seed=42 |
| | test | 340 | 58 · 50 · 56 · 59 · 59 · 58 | seed=42 (kilitli) |
| | val_fewshot | 340 | = val (her sınıfta <100 → hepsi) | seed=42, ≤100/sınıf |
| **TSATweets** | train | 4.744 | negative 2.363 · notr 1.145 · positive 1.236 | seed=42, stratified %80/10/10 (tekilleştirilmiş 5.930 tweetten) |
| | val | 593 | 296 · 143 · 154 | seed=42 |
| | test | 593 | 296 · 143 · 154 | seed=42 (kilitli) |
| | val_fewshot | 300 | 100 · 100 · 100 | seed=42, 100/sınıf |
| **OffensEval-TR** | train | 28.568 | NOT 23.050 · OFF 5.518 | resmî train − 14 (tekrar/test çakışması) − val |
| | val | 3.174 | NOT 2.561 · OFF 613 | seed=42, temizlenmiş resmî train'den stratified %10 |
| | test | 3.528 | NOT 2.812 · OFF 716 | **resmî test, değiştirilmedi** |
| | val_fewshot | 200 | NOT 100 · OFF 100 | seed=42, 100/sınıf |
| **SetFit/sst5** | train / val(dev) / test | 8.544 / 1.101 / 2.210 | test: very neg 279 · neg 633 · neutral 389 · pos 510 · very pos 399 | resmî (HF pinli) |
| **SetFit/SentEval-CR** | train / test | 3.012 / 753 | test: neg 286 · pos 467 | resmî (HF pinli); val yok |

Etiket eşlemeleri: TTC-3600 `0=ekonomi, 1=kultursanat, 2=saglik, 3=siyaset, 4=spor, 5=teknoloji` (klasör adı, alfabetik) ·
TSATweets `0=negative, 1=notr, 2=positive` (sıralı) · OffensEval `0=NOT, 1=OFF` · SST-5 `0=very negative … 4=very positive`
(kaynak) · CR `0=negative, 1=positive` (kaynak).

Split dosyaları (id listeleri + seed + oran + yöntem; sha256):
`data/splits/ttc3600_seed42.json` `cb6c65a270fe67ee9c4aa5d4667f3ecd8a85afbb350f694ec1fece164d581c08` ·
`data/splits/tsatweets_seed42.json` `8d4fb9c1e20923f6bc70d8f8ac853c9e6f0bb8fb91f74500d5c274c949a86f1e` ·
`data/splits/offenseval_tr_seed42.json` `1dfd94c760f31697f28056ef67662bb02ff4e54e5bd81d824f2f92da3bb3ab3f`.
Çıktı jsonl sha256'ları `data/data_manifest.json` → `setler.<set>.bolmeler.<bölüm>.sha256`. Yöntem: her sınıfta id'ler sıralanır,
`default_rng(42).permutation`; ilk round(0,1·n) test, sonraki round(0,1·n) val, kalan train (OffensEval: yalnız val %10).
val_fewshot: val'den sınıf başına `rng.choice(100, replace=False)` (seed 42). **val_fewshot yalnız hipotez TUT/ÖLDÜR içindir,
hiperparametre araması yok; bu ayar "true few-shot" değildir** (Perez ve ark. 2021 — makalede beyan edilecek).
k-shot eğitim örnekleri yalnız `train.jsonl`'den çekilmeli.

Kapı A (SST-5) protokol notu: SetFit makalesi geleneğine uygun olarak resmî `test.jsonl` (2.210) tamamı raporlanır;
dev (1.101) seçim için kullanılabilir ama kapıda hiperparametre seçimi yapılmaz (makale ayarları sabit).

## Dağılım

| set | sınıf sayısı | çoğunluk/azınlık oranı (temiz, tüm bölmeler) | not |
|---|---:|---|---|
| TTC-3600 | 6 | siyaset 590 / kultursanat 504 = **1,17** | ham 6×600 dengeli; tekilleştirme kultursanat'ı 96 azalttı |
| TSATweets | 3 | negative 2.955 / notr 1.431 = **2,07** | ham 3.001 / 1.448 / 1.552 |
| OffensEval-TR | 2 | train 23.050/5.518 = **4,18**; test 2.812/716 = **3,93** (%20,3 OFF) | makro-F1 zorunlu |
| SST-5 (test) | 5 | 633/279 = 2,27 | |
| CR (test) | 2 | 467/286 = 1,63 | |

**Uzunluk istatistikleri** (karakter; kelime = boşlukla bölme, tokenizer DEĞİL — subword token sayısı Türkçede kelimeden
belirgin fazladır; tokenizer ile ölçüm K3'te `.venv` hazır olunca yapılmalı):

| set / bölüm | kar. ort | kar. medyan | kar. p95 | kar. max | kel. ort | kel. medyan | kel. p95 | kel. p99 | kel. max | >128 kel. | >256 kel. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| TTC-3600 train | 1900,6 | 1373 | 5021 | 22742 | 247,0 | 177 | 654 | 1005 | 2939 | 64,87% | 34,03% |
| TTC-3600 test | 1878,3 | 1271 | 5271 | 20048 | 244,4 | 164 | 681 | 1555 | 2690 | 63,53% | 29,12% |
| TSATweets train | 63,9 | 59 | 126 | 145 | 9,5 | 9 | 18 | 21 | 26 | 0% | 0% |
| TSATweets test | 66,1 | 62 | 127 | 140 | 9,9 | 9 | 18 | 21 | 23 | 0% | 0% |
| OffensEval train | 108,4 | 85 | 268 | 401 | 15,4 | 12 | 36 | 42 | 60 | 0% | 0% |
| OffensEval test | 110,7 | 89 | 271 | 366 | 15,8 | 13 | 36 | 42 | 58 | 0% | 0% |
| SST-5 test | 102,7 | 99 | 192 | 256 | 19,2 | 18 | 35 | 42 | 56 | 0% | 0% |
| CR test | 98,9 | 87 | 212 | 500 | 20,7 | 19 | 43 | 61 | 99 | 0% | 0% |

(val ve val_fewshot satırları `data/_tablolar.md`'de.) **max_seq_length girdisi:** tweet setlerinde en uzun örnek 82 kelime
(OffensEval val), p99 ≤ 43 kelime → 128 token kesmesi pratikte örneklerin neredeyse tamamını kapsar (token/kelime oranı
ölçülmedi). TTC-3600'da train belgelerinin %64,9'u 128 **kelimeyi**, %34,0'ü 256 kelimeyi aşıyor → 128 veya 256 token'la
haber metinlerinin çoğu kesilir (yalnız giriş paragrafları görülür). Kesme uzunluğu tüm gövdelerde eşitlenip raporlanmalı;
TTC için 256 vs 128 farkı bir tasarım kararı / olası manipülasyondur (şef kararı).

## Tekilleştirme (split öncesi; TTC-3600 ve TSATweets havuzunda, OffensEval'de yalnız resmî train'de)

Kural: önce **tam metin**, sonra **normalize anahtar** (NFC, URL→`URL`, `@x`→`@USER`, Türkçe küçük harf İ→i/I→ı, boşluk
daraltma). Aynı etiketli tekrarlarda id sırasına göre ilk kopya tutulur; **farklı etiketli (sınıflar arası çatışan)
grupların tüm kopyaları çıkarılır**.

| set | ham | tam: fazla kopya düşüldü | tam: çatışan grup / satır | normalize: fazla kopya | normalize: çatışan grup / satır | toplam düşülen | kalan |
|---|---:|---:|---:|---:|---:|---:|---:|
| TTC-3600 | 3.600 | 192 | 0 / 0 | 1 | 0 / 0 | **193** (%5,4) | 3.407 |
| TSATweets | 6.001 | 49 | 8 / 20 | 0 | 1 / 2 | **71** (%1,2) | 5.930 |
| OffensEval train | 31.756 | 9 | 0 / 0 | 2 | 0 / 0 | 11 (+3 test çakışması = **14**) | 31.742 |

- TTC-3600: 167 tekrar grubu (145×2, 20×3, 1×4, 1×5 kopya); 181 fazla kopya **bayt-özdeş dosya**, 11'i yalnız
  boşluk farkı. Sınıf bazlı düşülen: kultursanat 96, saglik 36, teknoloji 23, ekonomi 16, spor 12, siyaset 10.
  Sınıflar arası çatışma 0.
- TSATweets: 9 çatışan grubun **hepsi negative / notr** arası (22 satır çıkarıldı). Örnek (tam liste JSON'da):
  [tweet metni çıkarıldı] → 2× negative + 2× notr. Sınıf bazlı düşülen: negative 46, notr 17, positive 8.
- OffensEval: çatışan grup 0.

## Sızıntı denetimi (V5)

| set | train∩test (tam / norm.) | train∩val (tam / norm.) | val∩test (tam / norm.) | bölme içi fazla kopya |
|---|---|---|---|---|
| TTC-3600 | **0 / 0** | 0 / 0 | 0 / 0 | 0 |
| TSATweets | **0 / 0** | 0 / 0 | 0 / 0 | 0 |
| OffensEval-TR (temiz train/val ↔ resmî test) | **0 / 0** | 0 / 0 | 0 / 0 | 0 |
| OffensEval-TR **ham resmî** train ↔ test | **1 / 3** satır (her iki tarafta) | — | — | train 9 (tam) / 11 (norm.), test 0 |
| SetFit/sst5 (resmî, değiştirilmedi) | train 3 ↔ test 2 satır (tam = norm.) | train 1 ↔ val 2 | 0 / 0 | train 10, val 1, test 0 |
| SetFit/SentEval-CR (resmî) | 0 / 0 | — | — | 0 |

- OffensEval: resmî train↔test normalize çakışan 3 train satırı (`offtr-16201`, `offtr-37454`, `offtr-42351`; 1'i tam eşleşme)
  **train tarafından çıkarıldı**; resmî test (3.528) aynen korundu. Bu, kapı B'nin "tam resmî train" protokolünden
  14 satırlık (%0,04) + %10 val'lik sapmadır — `replikasyon.md`'ye yazılmalı. Ham resmî train `data/raw/offenseval_tr/`'de duruyor.
- SST-5: resmî bölmelerdeki 2 test satırının train'de birebir kopyası var (2.210 test içinde %0,09; 1 örnek ≈ 0,045 puan) —
  resmî protokol gereği **değiştirilmedi**, yalnız raporlanıyor. Kapı toleransı (0,03) yanında ihmal edilebilir.
- Bölme türü: TTC/TSATweets rastgele stratified (zaman/kaynak bazlı değil; TTC'de haber kaynağı, TSATweets'te kullanıcı
  bilgisi yok → kaynak/kullanıcı bazlı bölme yapılamadı). OffensEval: resmî bölme.
- **Kısayol (shortcut) riski — TSATweets:** URL içeren tweet oranı sınıfa göre çok farklı (train: positive 573/1.236 = %46,4,
  notr 264/1.145 = %23,1, negative 235/2.363 = %9,9). `URL` belirteci etiketle korele bir yüzey ipucudur; maskeleme varlığı
  korur. Hata analizinde (K3.5) kontrol edilmeli; kaldırma bir önişleme manipülasyonu olarak ele alınabilir.
- TSATweets ham metninde emoji'ler büyük olasılıkla `?` olarak kaybolmuş ("??" içeren 780 ham satır) — kaynak özelliği.
- Test kümesi yalnız istatistik için okundu (sayım, uzunluk, çakışma). Kalite kontrolü sırasında TTC'de <100 karakterlik
  4 belge (2 train, 2 test; ör. [kısa yönlendirme metinleri çıkarıldı]) görüldü; test'e dokunulmaması için
  **filtrelenmedi**, kaynak gürültüsü olarak not edildi.

## Lisans ve etik (V6)

| set | lisans | ticari kullanım | atıf gereği |
|---|---|---|---|
| TTC-3600 | **CC BY 4.0** (UCI sayfası, erişim 2026-09-30: "Creative Commons Attribution 4.0 International (CC BY 4.0)"); GitHub deposunda lisans dosyası yok (API `license: null`) — ham metin UCI'deki setin kaynağı olarak yazarın deposundan | izinli (atıfla) | Kılınç ve ark. 2017, JIS 43(2):174–185, DOI 10.1177/0165551515620551; UCI DOI 10.24432/C5P32W |
| TSATweets | **Lisans belirtilmemiş, araştırma amaçlı kullanım** (GitHub API `license: null`; kullanıcı kararı 2026-09-30). Veri yeniden dağıtılmayacak | belirsiz → yapılmaz | depo: github.com/sercankulcu/sentiment-analysis-of-tweets-in-Turkish (commit 9647a08); TurkishBERTweet (arXiv:2311.18063) bu seti kullanır |
| OffensEval-TR 2020 | **CC-BY** (zip README ve sayfa: "Creative Commons Attribution License (CC-BY)"; HF kartı `cc-by-2.0`) | izinli (atıfla) | Çöltekin 2020, LREC s. 6174–6184; Zampieri ve ark. 2020, SemEval Task 12 |
| SetFit/sst5 | HF kartında lisans belirtilmemiş (SST kaynağı: Socher ve ark. 2013) | — | Socher ve ark. 2013; Tunstall ve ark. 2022 |
| SetFit/SentEval-CR | HF kartında lisans belirtilmemiş (CR: Hu & Liu 2004) | — | Hu & Liu 2004 |

Kişisel veri: tweet setleri gerçek kullanıcı içeriğidir. OffensEval kaynakta @USER/URL maskelidir; TSATweets'te bu çalışmada
@kullanıcı ve URL maskelendi (ham dosyada kullanıcı adları durur, `data/raw/` paylaşılmaz). OffensEval saldırgan içerik
barındırır — makalede örnek alıntılarında uyarı gerekir. Tıbbi veri yok.

## Literatürle uyum

| iddia (konu.md / literatur-cipa.md) | ölçülen | uyum |
|---|---|---|
| TTC-3600: 3.600 belge, 6 sınıf × 600 | ham 3.600 dosya, 6 × 600 | ✔ ham; **tekilleştirme sonrası 3.407** (193 tekrar) — literatür (Kılınç 2017 %91,03 acc, CV; Yıldırım 2024 BERTurk 92,2 F1) tekrarlı 3.600 üzerinde çalışmış olabilir; tam-veri değerleri bizim split'le doğrudan karşılaştırılamaz |
| TSATweets ~6.000; 1.552 / 1.448 / 3.000 (TurkishBERTweet: 6.001, 1.552/1.448/3.001) | ham 1.552 / 1.448 / 3.001 = 6.001 | ✔ (TurkishBERTweet ile birebir; orkestratör notundaki "3.000" = 3.001). Tekilleştirme sonrası 5.930. TurkishBERTweet 5-kat CV + ağırlıklı F1 kullanır → bizim sabit split / makro-F1 ile doğrudan karşılaştırılamaz |
| OffensEval-TR resmî train 31.756 / test 3.528 | 31.756 / 3.528 (test etiket dosyası 3.528 satır) | ✔ |
| train OFF 6.131 / NOT 25.625; test OFF 716 / NOT 2.812 (Zampieri 2020 Tab.1) | train OFF 6.131 / NOT 25.625; test OFF 716 / NOT 2.812 | ✔ birebir |
| SetFit/sst5 sha e51bdcd8…, train/dev/test.jsonl | sha e51bdcd8cd3a30da231967c1a249ba59361279a3; 8.544 / 1.101 / 2.210 | ✔ (SST-5 standart boyutları) |
| SetFit/SentEval-CR varlığı/sha'sı (§9.2 açık) | var; sha c9ccf96a8fea3c88f5573b8a11228e0122a3c7cc; train 3.012 / test 753 (dev yok) | ✔ doğrulandı |

## Belirsizlikler

1. **TTC-3600 tekrarları (%5,4):** kaldırmak doğru (sızıntıyı önler) ama tam-veri literatür sayılarıyla karşılaştırmayı bozar;
   makalede "tekilleştirilmiş 3.407 belge" diye beyan edilmeli. Ham TTC'deki kaynak gürültüsü ("…İÇİN TIKLAYIN" gibi birkaç
   kısa belge, `\x92` gibi cp1252 artıkları) filtrelenmedi.
2. **Kapı B protokol sapması:** OffensEval train'den %10 val + 14 satır çıkarıldı (28.568 eğitim satırı vs literatürün 31.756'sı).
   Etkisinin küçük olması beklenir ama ölçülmedi; `replikasyon.md`'de belirtilmeli.
3. **TSATweets:** lisans yok (kullanıcı araştırma amaçlı kabul etti); emoji kaybı; URL-sınıf korelasyonu (kısayol riski);
   notr/negative etiket tutarsızlığı (9 çatışan grup) etiket gürültüsüne işaret eder. Kullanıcı/kaynak bazlı bölme imkânsız.
4. **TSATweets maskeleme** (@USER/URL) orkestratör talimatında yoktu; V6 anonimleştirme + OffensEval tutarlılığı gerekçesiyle
   otonom uygulandı. Maskelenmemiş sürüm istenirse `oku_tsat` içindeki iki satır kaldırılıp split yeniden üretilebilir
   (tekilleştirme zaten normalize anahtarda maskeliydi; son küme ve split id'leri maskelemeden bağımsız çıktı).
5. **Uzunluk:** kelime sayısı kaba vekildir; paraphrase-multilingual-mpnet tokenizer'ı ile token dağılımı K3'te ölçülmeli
   (özellikle TTC'de 128 vs 256 kesme kararı için).
6. TTC val_fewshot = val (her sınıfta 50–59 örnek, 100'ün altında) — küçük val; TUT/ÖLDÜR kararlarında gürültü yüksek
   (1 örnek ≈ 0,29 puan accuracy).
7. OffensEval zip'i için sabit commit URL'si yok (github.io); bütünlük yalnız kilitli sha256 ile güvence altında.
