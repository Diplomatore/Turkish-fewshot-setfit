# Rakip Kurulumu (K3) — SetFit (resmî) + BERTurk standart ince ayar

*Hazırlayan: rakip-kurucu · 2026-10-01 · Makine: LAPTOP (Windows 11, GTX 1650 4 GB, sürücü 555.97) · WS kökünden komutlar*

## 1. Pinler (R1)

| Bileşen | Kaynak | Pin |
|---|---|---|
| SetFit (rakip 1) | https://github.com/huggingface/setfit | tag `v1.2.0`, commit **`6cb5556359ca558c6321e34986cf0b37320042af`** (2026-09-04 "Release v1.2.0"), klon `rakip/setfit/` |
| setfit pip paketi | PyPI `setfit==1.2.0` | `rakip/setfit/src/setfit/` ile **birebir aynı** (`diff -rq`; tek fark `__init__.py` satır sonu CRLF/LF) |
| SetFit FineTune baseline betikleri | `rakip/setfit/scripts/transformers/run_fewshot.py`, `run_full.py` | aynı commit |
| Makale sonuç arşivi (tanı için) | `rakip/setfit/final_results/setfit/*.tar.gz`, `final_results/transformers/roberta-large.tar.gz` | aynı commit |
| BERTurk FT (rakip 2) | `transformers.AutoModelForSequenceClassification` + `Trainer` (kendi köprümüz, sabit, belgeli) | transformers 4.57.6 |
| Kapı B tarif kaynağı | https://github.com/alisafaya/mukayese `text-classification/src/main.py` | commit `b3074fa180fb18025893ad831114f55fb2a87083` (yalnız okundu, kopyalanmadı) |
| Modeller (HF, gated değil, API ile doğrulandı 2026-10-01) | `sentence-transformers/paraphrase-mpnet-base-v2` | sha `6cc9279c672dc57f94445ef259b28a1b736fec8f` |
| | `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` | sha `4328cf26390c98c5e3c738b4460a05b95f4911f5` |
| | `dbmdz/bert-base-turkish-cased` | sha `b6e1de16c983e0f2c70664591ea3f22810072608` |
| Yığın | `env/requirements.lock` (58 paket) | torch 2.5.1+cu121 · transformers 4.57.6 · sentence-transformers 5.7.0 · datasets 4.8.5 · huggingface-hub 0.36.2 · scikit-learn 1.9.1 · bitsandbytes 0.49.2 (K3'te eklendi; 8-bit AdamW denendi, tek başına yetmedi → varsayılan kullanılmıyor, `--optim` ile erişilebilir) · hf-xet 1.6.0 (K3'te eklendi, indirme) |

Rakip koduna dokunulmadı → `rakip/YAMALAR.md` yok (yama gerekmedi). Modeller yalnız `.safetensors` (+ tokenizer/config)
indirildi; torch 2.5.1 `.bin` yükleyemediği için (transformers ≥4.50 torch<2.6'da `torch.load`'u reddeder) bu önemlidir.

## 2. Kurulum komutları (kopyala-çalıştır, WS kökü)

```bash
PY=python   # orkestra
VPY=env/.venv/Scripts/python.exe                                                         # deney
UV=uv
export PYTHONIOENCODING=utf-8 HF_HOME="$PWD/data/hf_cache"

# rakip kodu (tam klon ağ yavaşlığında index-pack hatası verdi → commit'i sığ çek)
mkdir -p rakip/setfit && cd rakip/setfit && git init -q && git remote add origin https://github.com/huggingface/setfit.git \
  && git fetch -q --depth 1 origin 6cb5556359ca558c6321e34986cf0b37320042af && git checkout -q FETCH_HEAD && cd ../..
# ek paketler (K3)
$UV pip install --python $VPY "bitsandbytes>=0.45,<0.50" hf_xet
$UV pip freeze --python $VPY > env/requirements.lock
# modeller (pinli sha, yalnız safetensors)
$VPY -c "from huggingface_hub import snapshot_download as d
for m,s in [('sentence-transformers/paraphrase-mpnet-base-v2','6cc9279c672dc57f94445ef259b28a1b736fec8f'),
            ('sentence-transformers/paraphrase-multilingual-mpnet-base-v2','4328cf26390c98c5e3c738b4460a05b95f4911f5'),
            ('dbmdz/bert-base-turkish-cased','b6e1de16c983e0f2c70664591ea3f22810072608')]:
    print(d(m, revision=s, allow_patterns=['*.json','*.txt','*.model','*.safetensors']))"
# kuyruklar + ön-kayıtlı beklentiler (koşumdan ÖNCE)
$PY scripts/k3_beklenti_yaz.py
$PY scripts/k3_kuyruk_olustur.py
```

Tek koşum (köprü): `$VPY scripts/rakip_kos.py --yontem setfit --model sentence-transformers/paraphrase-mpnet-base-v2 --set sst5 --k 8 --seed 0 --makale-birebir --out <RUN_DIR>/metrics.json`

## 3. Protokol eşleme (R3)

### 3.1 SetFit — makale protokolü
| Ayar | Makale / resmî kod | Bizde | Not |
|---|---|---|---|
| Kayıp | CosineSimilarityLoss | aynı | |
| Çift sayısı | R=20 → 2·R·\|D\| çift (arşiv `train_script.py`: `sentence_pairs_generation` ×20) | `num_iterations=20` (1.x'te aynı semantik, sampler.py) | 1.x varsayılanı `oversampling` DEĞİL |
| Epoch / batch | 1 / 16 | 1 / 16 | |
| max_seq_length | 256 | 256 (tüm gövdeler, otonom karar) | mmpnet kart varsayılanı 128 → 256'ya yükseltildi |
| Gövde lr | makale metni "1e-3"; **arşivlenmiş gerçek betik** `model.fit(...)`'e `optimizer_params` vermiyor → sentence-transformers varsayılanı **2e-5** (AdamW, wd 0.01, %10 warmup, WarmupLinear); `--lr 0.001` o yolda hiç kullanılmıyor | **2e-5** | **lr kararı**, aşağıda |
| Başlık | LogisticRegression() (sklearn varsayılanı) | aynı (`SetFitModel` varsayılanı) | |
| k-shot örnekleyici | `create_fewshot_splits` → `create_samples(df, k, seed)`, seed = bölme no (0–9) | `setfit.data.create_samples(df, k, seed)`, seed 0–4 | görev notundaki `sample_dataset` DEĞİL: makale sonuçlarını üreten resmî betik `create_samples` kullanıyor; SST-5 satır sırası HF kaynağıyla birebir (doğrulandı) → **bizim seed i = makale bölmesi `train-8-i`** |
| Eğitim seed'i | arşiv betiğinde yok (tohumlanmamış) | `seed` hem örneklemi hem eğitimi bağlar | R5 |
| Değerlendirme | resmî test, accuracy | kapı A: resmî test `rep_accuracy` | |

**lr kararı (literatur-cipa §9.1 belirsizliği):** 2e-5. Kanıt: `rakip/setfit/final_results/setfit/paraphrase-mpnet-base-v2-epochs_20.tar.gz`
içindeki `train_script.py` makale Tablo 2 sayılarını üreten koşumun kopyasıdır ("#python run_fewshot.py --model=paraphrase-mpnet-base-v2 --is_test_set=true");
bu betikte gövde `SentenceTransformer.fit(train_objectives, epochs=1, steps_per_epoch, warmup_steps)` ile eğitilir, `optimizer_params` verilmez →
sentence-transformers varsayılanı `{'lr': 2e-5}`; `--lr 0.001` argümanı tanımlı ama bu yolda kullanılmıyor. Güncel `scripts/setfit/run_fewshot.py`
de `SetFitTrainer(learning_rate=2e-5 varsayılan)` çağırır (lr'yi yalnız PyTorch başlığının 2. aşamasında kullanır). Makale metnindeki 1e-3 bu
nedenle koşumla tutarsızdır; kod davranışı izlenir. Aynı arşivdeki bölme sonuçları (SST-5 k=8 bölme 0–4: 44.03, 44.62, 44.39, 43.12, 42.53;
10 bölme ort. 43.58 = Tablo 2'deki 43.6) kapı A'da bölme bölme karşılaştırma için kullanılır.

### 3.2 BERTurk FT — k-shot (SetFit makalesinin FineTune baseline'ı)
Kaynak: `rakip/setfit/scripts/transformers/run_fewshot.py` (makale Ek: RoBERTa-large, lr 2e-5, batch 4, epoch [25,75] doğrulama ile).
| Ayar | Resmî betik | Bizde | Not |
|---|---|---|---|
| lr / batch / wd | 2e-5 / 4 / 0.01 | aynı | |
| Çizelge | HF Trainer varsayılanı: doğrusal, warmup 0, grad clip 1.0, AdamW | aynı | |
| fp16 | True | **fp32** | GTX 1650'de AMP 3.6× yavaş (§5); fp32 bellek yeterli (tepe 2.4 GB) |
| Epoch | Optuna 10 deneme, [25,75], k-shot kümesinin %20'si iç doğrulama | **sabit 50**, iç bölme yok (k-shot kümesinin %100'ü eğitimde) | arama yok (kullanıcı/şef kararı: adil karşılaştırma, hiperparametre araması yapılmaz); 50 = arama aralığının orta noktası (alt uç 25 seçilmedi: rakibi zayıflatabilir) |
| max_length | 512 | 256 | tüm gövdelerde eşit (otonom karar) |
| Model | RoBERTa-large | BERTurk (dbmdz/bert-base-turkish-cased) | konu kararı (Türkçe rakip) |
| Son model | aramadan sonra yeniden eğitilen son epoch | son epoch | |

### 3.3 Kapı B — BERTurk tam veri, OffensEval-TR
Literatür değeri (0.823, Mukayese Tab.8) için yayımlanmış hiperparametre yok (makale vermiyor); tarif Mukayese deposunun kodundan alındı.
| Ayar | Mukayese `main.py` (b3074fa) | Bizde | Not |
|---|---|---|---|
| lr | 3e-5 (BERT için atanan değer) | 3e-5 | Kodda `lr` BERT eğitiminden SONRA atanıyor (global 1e-3 okunuyor gibi görünen hata); niyet edilen 3e-5 izlendi |
| batch / epoch | 32 / 15, her epoch dev makro-F1 ile en iyi checkpoint | 32 / en çok 15, en iyi epoch val makro-F1 (`load_best_model_at_end`) | + **erken durdurma sabrı 3** (SetFit reposu `run_full.py` ile aynı); en iyi epoch'tan sonra 3 epoch iyileşme yoksa durur — hesaplama tasarrufu, seçilen checkpoint'i yalnız ≥4 epoch sonra gelen geç iyileşmede değiştirebilir |
| Çizelge | AdamW (wd 0), doğrusal warmup 0, grad clip 1.0 | aynı (HF Trainer) | |
| max_length | 128 | 256 | tweet'lerde p99 ≤ 43 kelime; dinamik dolgu → fark yok denecek kadar az, eşitlik kuralı için 256 |
| Küçük harf | `t.lower()` (cased modele Python lower — Türkçe İ/I hatalı) | **uygulanmadı** (cased model cased girdi) | Mukayese koduna özgü, standart dışı; sapma olarak kayıtlı |
| Hassasiyet | fp32 | fp32 | aynı |
| Batch belleği | 32 | 2×16 gradyan biriktirme (etkin 32) | fp32 batch 32 VRAM'i taşırıyor (4162 MB); matematik aynı |
| Veri | train 28.000 / val 3.277 / test 3.515 (Mukayese kendi bölmesi) | train **28.568** / val **3.174** (resmî train − 14 satır − %10 stratified val, seed 42) / test **3.528 (resmî, değiştirilmedi)** | 14 satır: 11 tekrar + 3 test çakışması (K2, data_manifest.md); literatürün 31.756'sından %10 az eğitim verisi |

## 4. Test kilidi ve istisnalar (M4)
- **Türkçe setler (ttc3600, tsatweets, offenseval_tr k-shot):** `test.jsonl` hiç okunmaz; `metrics.json`'da `test_` anahtarı yok
  (köprü `assert` ile reddeder). `--rep-test` ttc/tsat/k-shot'ta hata verir.
- **Kapı A (sst5, sentevalcr — İngilizce):** literatür değeri resmî TEST'te bildirildiği için metrik resmî test üzerinden `rep_accuracy`
  (+`rep_macro_f1`) anahtarıyla yazılır; tahminler `preds_rep.jsonl`. Bu setler makalenin Türkçe deneylerinde kullanılmaz → Türkçe test
  kilidinden bağımsızdır. SST-5 dev → `val_*`.
- **TEST KİLİDİNE İSTİSNA — Kapı B (offenseval_tr, k=full, ft, `--rep-test`):** literatür resmî test makro-F1 bildirir; replikasyon
  ancak aynı testte ölçülebilir. Gerekçe: tam-veri rakibin replikasyonudur, **hiçbir seçim/ayar bu değere bakılarak yapılmaz** (tarif
  sabit, epoch seçimi val ile). Kapsam: yalnız `k3-kapiB` aşama 3'ün 3 koşumu; aşama 1–2 testi okumaz; test tahminleri diske yazılmaz,
  yalnız `rep_macro_f1`/`rep_accuracy` sayıları `metrics.json`'a girer. OffensEval testi k-shot deneylerin de testidir; k-shot koşumlarında
  (K3 matrisi, K4) testte hiçbir şey okunmaz. Makalede "OffensEval resmî testi kapı B replikasyonunda (tam-veri BERTurk, 3 seed) bir kez
  görüldü; k-shot sonuçları K5'e kadar kilitliydi" beyanı gerekir (D1).

## 5. Bellek/hassasiyet politikası (4 GB GTX 1650) — protokol farkı
Windows WDDM'de VRAM dolunca OOM hatası YOK: sürücü sessizce paylaşımlı sistem belleğine taşar ve adım ~7–10× yavaşlar
(ölçüldü). Köprü her optimizer adımında `max_memory_reserved`'ı fiziksel belleğe karşı denetler, taşarsa RuntimeError ile
koşumu düşürür; `gpu_tasma` metriği beklenti dosyalarında `ikincil_aralik [0,0]` kuralıyla da denetlenir.

| Karar | Neden (ölçüm) | Etki / doğrulama |
|---|---|---|
| **fp32** (AMP kapalı) — görev notundaki "fp16/AMP kullan" talimatından sapma | BERTurk 4×256 adımı fp32 **0.387 s**, AMP **1.405 s** (TU117'de tensör çekirdeği yok); ayrıca setfit 1.2.0'da `use_amp` etkisiz (ST Trainer'ın Accelerator'ı bayraktan önce kuruluyor: AMP açık/kapalı SetFit koşumları 16 haneye kadar aynı metrik) | SetFit'te makaleyle aynı hassasiyet (arşiv betiği fp32); FT'de resmî betik fp16 → küçük sapma |
| SetFit gövdelerinde **giriş sözcük gömme matrisi dondurulur** (`--dondur-gomme`, SetFit'te varsayılan açık; konum/tip gömmeleri, LayerNorm ve tüm katmanlar eğitilir) | paraphrase-multilingual-mpnet (XLM-R, 278M parametre, 192M'si 250k sözcüklük gömme) TTC k=32'de: 32-bit AdamW tepe 5340 MB (29 s/adım, taşma), 8-bit AdamW 4546 MB (18 s/adım, taşma); dondurunca 2502 MB ayrılmış / 3258 MB rezerv, 4.2–4.4 s/adım | eğitilen parametre 278M → 86M. Aynı politika kapı A'da `kapiA_setfit_sst5_k8_trcfg` koluyla (paraphrase-mpnet, gömme dondurulmuş) makale-birebir kola karşı ölçülür (aşama 2'de \|fark\| ≤ 0.03 kuralı). Duman: SST-5 seed 0 makale 0.4122 vs dondurulmuş 0.4163 |
| Gradient checkpointing (SetFit, destekleyen gövdede; FT'de kapalı) | TTC 32 dizi × 256 token aktivasyonu; ckpt'siz ve 2×8 biriktirmeyle bile taşma (4706 MB) | matematik aynı (yalnız yeniden hesaplama, ~%33 ek süre). MPNet desteklemez → kapı A'da kapalı (SST-5 kısa, 2.6 GB) |
| Kapı B: 2×16 gradyan biriktirme | fp32 batch 32 → 4162 MB taşma | etkin batch 32, matematik aynı |
| Kapı A birincil kolu `--makale-birebir` | fp32 + 32-bit AdamW + gömme eğitilir (110M sığar, tepe 2.6–2.7 GB) | makaleyle birebir |
| bitsandbytes 8-bit AdamW | denendi, tek başına yetmedi | kullanılmıyor (kurulu kalır) |

## 6. Metrik köprüsü — `scripts/rakip_kos.py`
- Çıktı `{RUN_DIR}/metrics.json` (düz; iç içe yalnız `alt_grup`): `val_accuracy, val_macro_f1, valfs_accuracy, valfs_macro_f1`
  (sst5: yalnız val_*; CR: yok), kapı A/B: `rep_accuracy, rep_macro_f1`; `egitim_sure_sn, toplam_sure_sn, n_train, k, set, yontem,
  model, model_sha, seed, max_len, n_adim, param_sayisi, gpu_bellek_tepe_mb, cihaz, amp, optim, grad_ckpt, kisaltilmis` + yönteme
  özgü hiperparametreler; `alt_grup` = sınıf bazlı F1 (`val_f1_<etiket>`, `valfs_f1_<etiket>`).
- Ek dosyalar: `preds_val.jsonl` (val + val_fewshot; id, y, tahmin, olasılıklar, karakter uzunluğu — K3.5 hata analizi),
  `karisiklik.json` (karışıklık matrisleri), `kshot_ids.json` (seçilen eğitim örnekleri), `progress.json` (canlı erken durdurma),
  kapı A'da `preds_rep.jsonl`.
- Cihaz: CUDA yoksa rc=97 ile çıkar (sessiz CPU düşüşü yok). HF çevrimdışı önbellekten okur (`--cevrimici` ile ağ); pinli sha'nın
  yerel anlık görüntü yolu verilir (setfit `revision`'ı gövdeye iletmiyor).
- Eğitimden sonra optimizer durumu ve grad'lar GPU'dan atılır (aksi hâlde OffensEval val kodlamasında 4212 MB → taşma; ölçüldü).
  Aynı seed → bit-bit aynı metrik (OffensEval SetFit k=8 seed 0 üç koşumda 0.5186040334594672); seed'ler arası farklılık
  `farkli_seedler_farkli` kuralıyla denetlenir.
- TTC'de val_fewshot = val (K2 kararı) → tahmin bir kez yapılır, `valfs_*` = `val_*`.
- `replikasyon_kapisi.py` metrik anahtarını `--metrik` ile birebir okur ve `--baseline` varyantını (aşama ayırt etmeden) toplar →
  kapı varyant adları aşama 1–2 adlarından farklıdır (`kapiA_setfit_sst5_k8`, `kapiB_ft_berturk_offe_full`).

## 7. Ölçülen süreler (duman, GTX 1650 4 GB, 2026-10-01; kayıtlar `sonuclar/k3_duman/*/metrics.json` + `.log`)
Köprü doğrudan (kuyruk dışı) koşuldu; `runs/`'a damgalı koşum bırakılmadı (kosum.py yol testi `sonuclar/k3_duman/kosum_yol_testi_kapiB_duman`'a taşındı).

| Koşum (seed 0) | ayar | adım | eğitim s | wall s | tepe rezerv MB | sonuç |
|---|---|---|---|---|---|---|
| SetFit SST-5 k=8 (kapı A) | makale-birebir, tam | 100 | 56.3 | 82 | 2568 | rep_accuracy **0.4122** (makale arşivi bölme 0: 0.4403), dev acc 0.3996 |
| SetFit SST-5 k=8, seed 1 | makale-birebir, tam | 100 | 59.2 | 85 | 2748 | rep_accuracy **0.4516** (arşiv bölme 1: 0.4462) |
| SetFit SST-5 k=8 | TR ayarı (gömme dondurulmuş) | 100 | 55.5 | 86 | 2408 | rep_accuracy 0.4163 |
| SetFit mmpnet TTC k=2 | tam protokol | 30 | 133.5 | 171 | 3306 | val makro-F1 **0.583** |
| SetFit mmpnet TTC k=32 | 20 adım (hız) | 20 | 95.2 | 111 | 2874 | **4.4 s/adım** |
| SetFit mmpnet TSAT k=32 | 40 adım (hız) | 40 | 27.7 | 41 | 2602 | ~0.55 s/adım |
| SetFit mmpnet OffE k=8 | tam protokol | 40 | 45.4 | 77 | 2596 | val makro-F1 **0.519**, valfs 0.606 |
| BERTurk FT TTC k=2 | tam (50 epoch) | 150 | 63.5 | 87 | 2388 | val makro-F1 **0.377** |
| BERTurk FT TTC k=32 | 60 adım (hız) | 60 | 27.1 | 42 | 2368 | **0.40 s/adım** (100 adımda val makro-F1 0.90) |
| BERTurk FT TSAT k=32 | 300 adım (hız) | 300 | 42.1 | 56 | 2400 | 0.14 s/adım |
| BERTurk FT OffE k=8 | tam (50 epoch) | 200 | 34.6 | 80 | 2432 | val makro-F1 **0.414**, valfs 0.440 |
| Kapı B FT, 9.600 tweet, 1 epoch | 2×16 biriktirme | 300 | 271 (32 s val dahil) | ~290 | — | **0.80 s/adım** → tam epoch (893 adım) ≈ 12.0 dk + 0.5 dk val; val makro-F1 0.791 |
| Kapı B duman (kosum.py yolu) | 2.000 tweet, 1 epoch | 63 | 58.1 | 71 | — | val makro-F1 0.448 (çoğunluk çöküşü, 63 adımda beklenen) |

Koşum başına sabit yük: Python başlangıcı ~10 s + model yükleme 5–8 s + değerlendirme (TTC 340 belge ~13–15 s, OffE 3.374 tweet
~22–35 s, TSAT ~5–8 s). Toplam duman/ölçüm GPU süresi bu fazda ≈1 sa (taşma teşhisi dahil).

## 8. Kuyruklar ve tahmini süre (şef başlatır; `kos --kademeli --paralel 1`, **venv Python'u ile**)

| Kuyruk | Koşum (a1/a2/a3) | Tahmini süre | İçerik |
|---|---|---|---|
| `k3-kapiA` | 22 (1/6/15) | **≈25 dk** | a2: R=5 × seed 0-1 × {SST-5 makale, SST-5 TR ayarı, CR}; a3: 5 seed × {`kapiA_setfit_sst5_k8` (KAPI), `kapiA_setfit_sst5_k8_trcfg`, `kapiA2_setfit_cr_k8` (yedek)} |
| `k3-kapiB` | 6 (1/2/3) | a1 ≈2 dk · a2 ≈27 dk · **a3 ≈3.5 sa tipik** (en iyi epoch ~2–3 + sabır 3 → 5–6 epoch × 12.6 dk + son değerlendirme ~1.5 dk; en kötü 15 epoch → ≈9.5 sa) | a3: `kapiB_ft_berturk_offe_full` × 3 seed, `--rep-test` |
| `k3-baseline` (OffensEval + TSATweets) | 102 (2/16/84) | **≈2.4 sa** (seed başına ≈29 dk) | 2 yöntem × 2 set × k{2,4,8,16,32} × 5 seed = 100 + 2 duman; a2 = k{2,8} × seed 0-1 tam protokol (a3'ün parçası) |
| `k3-baseline-ttc` (TTC-3600) | 52 (2/8/42) | **≈8.7 sa** (seed başına ≈104 dk: SetFit ≈71 dk, FT ≈33 dk) | 2 yöntem × k{2..32} × 5 seed = 50 + 2 duman |
| **Toplam** | 182 | **≈15.2 sa tipik** (kapı B en kötü durumda ≈21 sa) | 20 saatlik proje bütçesinin **≈%76'sı** → K4 için ≈5 sa kalır |

Maliyetin %57'si TTC (256 token × SetFit'in 2·R·|D| çifti; TTC k=32 SetFit tek koşum ≈36 dk). **Şef kararı gerekir** (rakip-kurucu
protokolü kısaltmadı): (a) TTC'de tüm gövdeler için max_len 128 (ölçülmedi; kabaca TTC maliyeti ≈yarıya, −≈4.5 sa; ama mmpnet
tokenizer'ıyla TTC train belgelerinin %60.4'ü 256'yı, %87.2'si 128'i aşıyor), (b) TTC k-ızgarasından 32'yi çıkarmak (−≈4.5 sa),
(c) kapı B'yi tek seed'e indirmek/ertelemek (literatür çıpası "isteğe bağlı" der; −≈2.4 sa), (d) sıra: kapiA → baseline → kapiB →
baseline-ttc (K4 hipotezleri tweet setlerinde başlayabilir). Satır başına zaman sınırı ölçülen sürenin ~3 katı (en az 15 dk).

Başlatma (yalnız şef; K2 çift kanal). **Kanal 1 venv Python'u ile** — kuyruk, kosum.py'yi kendi `sys.executable`'ı ile koşar ve
`--gpu-zorunlu` `import torch` yapar; orkestra Python'unda torch yok → her satır rc=97 olur (scratch kökte doğrulandı):
```bash
VPY=WS/env/.venv/Scripts/python.exe
$VPY SK/kuyruk.py --kok WS kos k3-kapiA --kademeli --paralel 1        # Bash(run_in_background)
$PY  SK/kuyruk.py --kok WS izle k3-kapiA --aralik 5 --asili-sn 600    # Monitor (izle torch gerektirmez)
```

Token uzunluğu (mmpnet tokenizer'ı, kesmesiz, train): TTC medyan 331 / p95 1207 token, %60.4'ü >256; TSATweets medyan 18 / en çok 62;
OffensEval medyan 26 / en çok 175 → tweet setlerinde 256 kesmesi hiçbir örneği kesmez.

## 9. Protokol farkları (özet)

| # | Fark | Rakip/makale | Bizde | Gerekçe / etki |
|---|---|---|---|---|
| 1 | max_seq_length | SetFit 256; FineTune betiği 512; Mukayese 128; mmpnet kartı 128 | **256** tüm gövdeler | otonom karar (eşitlik); TTC'de belgelerin %60'ı kesilir |
| 2 | SetFit gövde lr | makale metni 1e-3 | **2e-5** | arşivlenmiş gerçek betik ST varsayılanı 2e-5 kullanıyor (§3.1) — sapma değil, düzeltme |
| 3 | k-shot örnekleyici | `create_samples` (resmî betik) | aynı | görev notundaki `sample_dataset` yerine makaleyi üreten fonksiyon; seed i = arşiv bölmesi i |
| 4 | Seed | 10 bölme (0–9), eğitim tohumlanmamış | 5 (0–4), seed örneklem + eğitimi bağlar | kullanıcı bütçesi; R5 |
| 5 | FT epoch | [25,75] Optuna araması, k-shot'ın %20'si iç doğrulama | sabit 50, k-shot'ın tamamı eğitimde | arama yok (adil karşılaştırma kararı); orta nokta |
| 6 | FT gövdesi | RoBERTa-large | BERTurk base | konu gereği Türkçe rakip |
| 7 | Hassasiyet | SetFit fp32, FineTune fp16 | fp32 (hepsi) | GTX 1650'de AMP 3.6× yavaş |
| 8 | SetFit Türkçe gövde | tüm parametreler | sözcük gömme matrisi dondurulmuş + grad ckpt | 4 GB; kapı A `_trcfg` kolu ile etkisi ölçülür |
| 9 | Kapı B verisi | resmî train 31.756 (Mukayese kendi 28.000/3.277/3.515 bölmesi) | train 28.568 / val 3.174 / resmî test 3.528 | 14 satır tekrar+test çakışması çıkarıldı, %10 val (K2) |
| 10 | Kapı B tarifi | Mukayese: 15 epoch, en iyi dev epoch, küçük harf, lr (kodda hatalı atama) | 15 epoch üst sınır + sabır 3, en iyi val epoch, küçük harf YOK, lr 3e-5, 2×16 biriktirme | tarif yayımlanmamış; kod okundu (§3.3) |
| 11 | Test kilidi istisnası | — | kapı A (İngilizce test) ve kapı B (OffensEval resmî test, yalnız a3, 3 koşum) `rep_*` | literatür değerleri testte; §4 |
| 12 | SetFit uygulaması | 0.x `SentenceTransformer.fit` + rastgele `sentence_pairs_generation` | 1.2.0 `Trainer` (`num_iterations=20`, deterministik çift karıştırma, HF Trainer) | aynı çift sayısı/kayıp/lr/warmup; kapı A bunu doğrular |

Ön-kayıtlı tavan riski notu: TTC tavanı 0.92 (Yıldırım 2024 BERTurk 92.2 F1; bölme ve F1 türü belirtilmemiş, tekrarlı 3.600 belge)
BERTurk FT'nin dumanda 100 adımda ulaştığı 0.90'a çok yakın; TTC k≥16'da tavan "ihlali" büyük olasılıkla zayıf bir literatür
tavanını gösterir (K2 sızıntı denetimi 0) — yine de İNCELE olarak ele alınmalı, eşik sonradan gevşetilmez.

## 10. Replikasyon kapısı argümanları (şef koşturur; `replikasyon_kapisi.py` `--metrik` anahtarını birebir, `--baseline` varyantını aşama ayırt etmeden okur ve her çağrıda `sonuclar/replikasyon.md`'nin ÜZERİNE yazar → her kapıdan sonra kopyalanmalı)

```bash
# Kapı A (birincil)
$PY SK/replikasyon_kapisi.py --kok WS --metrik rep_accuracy --yon max --baseline kapiA_setfit_sst5_k8 \
  --lit 0.436 --lit-ust 0.444 --tolerans 0.03 \
  --kaynak "Tunstall et al. 2022 arXiv:2209.11055 Tab.2 (SST-5,N=8,43.6±3.0,10 split) + Helmeczi et al. 2023 arXiv:2306.08058 Tab.10 (44.4±0.8,3 split)"
# Kapı A, TR SetFit ayarı (bilgi: aynı aralıkta mı)
$PY SK/replikasyon_kapisi.py --kok WS --metrik rep_accuracy --yon max --baseline kapiA_setfit_sst5_k8_trcfg --lit 0.436 --lit-ust 0.444 --tolerans 0.03 --kaynak "aynı"
# Kapı A2 (yedek, CR)
$PY SK/replikasyon_kapisi.py --kok WS --metrik rep_accuracy --yon max --baseline kapiA2_setfit_cr_k8 \
  --lit 0.885 --tolerans 0.02 --kaynak "Tunstall et al. 2022 arXiv:2209.11055 Tab.2 (CR,N=8,88.5±1.9,10 split)"
# Kapı B
$PY SK/replikasyon_kapisi.py --kok WS --metrik rep_macro_f1 --yon max --baseline kapiB_ft_berturk_offe_full \
  --lit 0.814 --lit-ust 0.823 --tolerans 0.01 \
  --kaynak "Safaya et al. 2022 Mukayese Tab.8 (BERTurk 0.823) + Zampieri et al. 2020 OffensEval Tab.11 (KUISAIL BERTurk-CNN 0.8141; top-4 0.8101–0.8258)"
```
Ek tanı (kapı A): bizim seed i ↔ makale arşivi bölme i (SST-5 k=8 bölme 0–4: 44.03, 44.62, 44.39, 43.12, 42.53; ort. 43.74).

## 11. Leaderboard notu
`leaderboard.py` yalnız varyant adına göre gruplar (set×k gruplaması yok) → varyant adına set ve k gömüldü:
`baseline_<setfit_mmpnet|ft_berturk>_<ttc|tsat|offe>_k<2|4|8|16|32>` (30 varyant × 5 seed). K4 varyantları aynı kalıbı izlemeli
(`H01_<...>_<set>_k<k>`); hücre bazlı Δ ve eşleştirilmiş test için `leaderboard.py --baseline baseline_<y>_<set>_k<k>` hücre başına çağrılır.
