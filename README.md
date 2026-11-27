# turkish-fewshot-setfit

## Summary (English)

Code and evidence for the (unpublished, 2026) paper *"SetFit for Turkish few-shot text classification: a
language-specific sentence encoder and clustering-based sample selection"*. On three Turkish tasks
(OffensEval-TR, TSATweets, TTC-3600) with k = 2…32 examples per class and 5 seeds, we replace SetFit's
multilingual encoder with a Turkish NLI/STS sentence encoder and pick the k-shot examples via within-class k-means
in the multilingual embedding space. All hypotheses were pre-registered before running; this repository holds the
code, pre-registration cards, frozen k-shot selections, split ID lists and per-run metrics — but **no dataset text**.
The rest of this README is in Turkish.

## Amaç

Bu depo, *"Türkçe Az-Örnekli Metin Sınıflandırmada SetFit: Dile Özel Cümle Kodlayıcı ve Kümeleme Tabanlı Örnek Seçimi"* makalesinin (yayımlanmamış, 2026) deney kodunu ve kanıt dosyalarını içerir. Soru şudur:
SetFit'in eğitim amacına dokunmadan yalnız iki adımı — **cümle kodlayıcı** (çok dilli `paraphrase-multilingual-mpnet`
→ Türkçe NLI-STS `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr`) ve **k-shot örnek seçimi** (rastgele →
sınıf başına 10k adaylık havuzdan, çok dilli kodlayıcının uzayında sınıf içi k-means'in merkeze en yakın üyesi) —
değiştirmek, Türkçe az-örnekli sınıflandırmada makro-F1'i ne kadar iyileştirir? Nihai yapılandırma **H04**'tür
(iki değişikliğin birleşimi); rakipler resmî kodla koşulan kök SetFit ve BERTurk standart ince ayarıdır (FT).

**Gerçek hayat senaryosu (kısaca):** Bir kurum yeni bir Türkçe sınıflandırma ihtiyacı için (ör. müşteri
mesajlarında hakaret tespiti, haber kategorisi) yalnız sınıf başına birkaç düzine örnek etiketleyebiliyor ve tek
bir tüketici GPU'su (4 GB) ile çalışıyor. Bu kod, böyle bir ekibin hangi kodlayıcıyla başlaması ve etiketlenmiş küçük
bir havuzdan hangi örnekleri eğitime alması gerektiğini, aynı tohumlarla eşleştirilmiş ve ön-kayıtlı bir
karşılaştırmayla gösterir.

Deney süreci ön-kayıtlıdır: her hipotez kartı (`hipotezler/`) koşumdan önce beklenen etki ve öldürme kuralıyla
yazıldı; test kümesi seçim döngüsü bitene kadar kilitli tutuldu (`sonuclar/test-kilidi.json`, `konu.md` ÖN-KAYIT
ve tarihli ekler).

## Kurulum

Gereksinim: **Python 3.11** (deneyler 3.11.16 ile koşuldu), NVIDIA GPU + CUDA 12.1 sürücüsü (CPU'da analiz
betikleri çalışır, eğitim koşumları `--gpu-zorunlu` ile reddedilir).

```bash
python -m venv .venv          # veya: uv venv .venv -p 3.11
source .venv/Scripts/activate # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

`requirements.txt`, `env/requirements.lock`'taki 58 paketin birebir sürümüdür (torch 2.5.1+cu121, setfit 1.2.0,
transformers 4.57.6, sentence-transformers 5.7.0, scikit-learn 1.9.1). Not: kod ve kuyruk kayıtları Windows'ta
`env/.venv/Scripts/python.exe` yolunu varsayılan sanal ortam olarak kullanır (yalnız kuyruk üreticileri ve
`scripts/ayrik_baslat.py`); sanal ortamı bu yolda kurmak ya da komutları etkin ortamdaki `python` ile çalıştırmak
yeterlidir.

**Rakip (SetFit) kodu bu depoya kopyalanmadı.** Kullanılan sürüm PyPI `setfit==1.2.0`'dır ve resmî depodaki
`v1.2.0` etiketi, commit `6cb5556359ca558c6321e34986cf0b37320042af` ile birebir aynıdır (`rakip/KURULUM.md`). Kapı A beklentilerini üreten
`scripts/k3_beklenti_yaz.py` SetFit yazarlarının arşivlenmiş sonuçlarını okuduğundan, yalnız o adım için resmî
depoyu pinli commit'e klonlayın:

```bash
mkdir -p rakip/setfit && cd rakip/setfit && git init -q \
  && git remote add origin https://github.com/huggingface/setfit.git \
  && git fetch -q --depth 1 origin 6cb5556359ca558c6321e34986cf0b37320042af && git checkout -q FETCH_HEAD && cd ../..
```

Modeller (Hugging Face, revizyonu sabit; koşumlar varsayılan olarak **çevrimdışı** kipte çalışır, bu yüzden
önce indirin):

| Model | Revizyon | Rol |
|---|---|---|
| `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` | `4328cf26390c` | kök SetFit kodlayıcısı + k-means seçim uzayı |
| `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr` | `7e10e2fbd762` | önerilen Türkçe kodlayıcı (H01/H04) |
| `dbmdz/bert-base-turkish-cased` | `b6e1de16c983` | BERTurk ince ayar rakibi (FT) |
| `intfloat/multilingual-e5-base` | `d12875059715` | H05a/H05b (öldürülen kartlar) |
| `sentence-transformers/paraphrase-mpnet-base-v2` | `6cc9279c672d` | kapı A (İngilizce replikasyon) |

```bash
export HF_HOME="$PWD/data/hf_cache" PYTHONIOENCODING=utf-8
python -c "from huggingface_hub import snapshot_download as d
for m, s in [
    ('sentence-transformers/paraphrase-multilingual-mpnet-base-v2', '4328cf26390c98c5e3c738b4460a05b95f4911f5'),
    ('emrecan/bert-base-turkish-cased-mean-nli-stsb-tr', '7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe'),
    ('dbmdz/bert-base-turkish-cased', 'b6e1de16c983e0f2c70664591ea3f22810072608'),
    ('intfloat/multilingual-e5-base', 'd128750597153bb5987e10b1c3493a34e5a4502a'),
    ('sentence-transformers/paraphrase-mpnet-base-v2', '6cc9279c672dc57f94445ef259b28a1b736fec8f')]:
    print(d(m, revision=s, allow_patterns=['*.json', '*.txt', '*.model', '*.safetensors']))"
```

## Veri

Veri yeniden dağıtılmaz (TSATweets lisanssızdır ve tweetler kişisel veri içerir). Yalnız bölme **kimlik
listeleri**, ham dosya sha256 kilidi ve indirme/bölme kodu vardır. Ayrıntı: [`data/README.md`](data/README.md).

```bash
python scripts/veri_hazirla.py     # indirir, sha256 doğrular, data/splits/*.json kimliklerinden bölmeleri kurar
```

## Bir koşumu yeniden üretmek

Örnek: H04 (Türkçe kodlayıcı + dondurulmuş k-means seçimi), TSATweets, k = 8, tohum 0, validation:

```bash
python orkestra/kosum.py --kok . --varyant H04_setfit_emrecan_h02sec_tsat_k8 --seed 0 --gpu-zorunlu -- \
  python varyantlar/H04_emrecan_h02sec/varyant_kos.py --secim kmeans --yontem setfit \
    --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set tsatweets --k 8 --max-len 256 \
    --seed 0 --out {RUN_DIR}/metrics.json
```

Kök SetFit rakibi aynı hücrede:

```bash
python orkestra/kosum.py --kok . --varyant baseline_setfit_mmpnet_tsat_k8 --seed 0 --gpu-zorunlu -- \
  python scripts/rakip_kos.py --yontem setfit --model sentence-transformers/paraphrase-multilingual-mpnet-base-v2 \
    --set tsatweets --k 8 --max-len 256 --seed 0 --out {RUN_DIR}/metrics.json
```

Çıktı `runs/<zaman>_<varyant>_s<tohum>/` altına yazılır (`metrics.json`, `.done` damgası, `kshot_ids.json`,
`preds_val.jsonl`). Aynı ortamda aynı tohum **bit-bit aynı** validation metriğini verir; karşılaştırma için depodaki
`runs/*_H04_setfit_emrecan_h02sec_tsat_k8_s0/metrics.json` kaydına bakın. Sarmalayıcılar ebeveyn koşumları
`runs/` altındaki `config.json` + `.done` kayıtlarından bulur ve H02 seçim dosyasının sha256'sını eğitimden önce
denetler; bu yüzden depodaki `runs/` kayıtlarını silmeyin. Test kipi (`--k5-test --val-referans <val metrics.json>`)
ilgili validation koşumunu bit-bit yeniden üretmeden testi değerlendirmez.

Tam ızgara (3 set × 5 k × 5 tohum × yöntem) kuyruklarla koşuldu: `kuyruk/*.jsonl` (her satır bir koşum; komutlar
depo köküne göre, `python` etkin sanal ortamdır) + `kuyruk/*.beklenti.json` (koşumdan önce yazılmış beklentiler).
Kuyruk çalıştırma: `python orkestra/kuyruk.py --kok <çalışma-kökü> kos <kuyruk-adı>`; beklenti denetimi:
`python orkestra/beklenti_kontrol.py --kok <kök> --kuyruk <ad> --asama <1|2|3>`. Kuyruk üreticileri
(`scripts/k3_*`, `scripts/k4_t*_kuyruk_olustur.py`, `scripts/k5_*_kuyruk_olustur.py`) önceki aşamanın kuyruk
damgalarını (`runs/kuyruklar/*.KUYRUK.done`) ön koşul olarak denetler.

## Tabloları yeniden üretmek

Tüm betikler depo kökünden, CPU'da çalışır (`OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8` önerilir).

| Çıktı | Betik | Girdi |
|---|---|---|
| `sonuclar/ablasyon.*`, `leaderboard*.csv/md` | `scripts/k5_ablasyon_leaderboard.py` | `runs/*/metrics*.json` + tahmin dosyaları |
| `sonuclar/k5_test_ana_tablo.csv/.tex`, `k5_test_*` | `scripts/k5_test_tablo.py` | test koşumları (`runs/*_test_*`) |
| `sonuclar/makale/tur1_*` | `scripts/makale_tur1_istatistik.py` | tur-1 koşumları |
| `sonuclar/makale/maliyet.csv` | `scripts/makale_maliyet.py` | `runs/*/metrics.json` |
| `sonuclar/makale/tur_delta.csv` | `scripts/makale_tur_delta.py` | koşum metrikleri |
| `sonuclar/makale/ttc_k4_analiz.*` | `scripts/makale_ttc_k4.py` | TTC koşumları |
| `sonuclar/makale/test_kosum.csv`, `offe_kucukk_test_vekil.*` | `scripts/makale_test_kosum.py`, `scripts/makale_offe_vekil_test.py` | test tahminleri |
| `sonuclar/tur*_*.csv/json`, `tahlil-*.md` girdileri | `scripts/analiz_tur1.py`, `analiz_tur2.py`, `analiz_tur3_h05a.py`, `analiz_tur3_h06a.py` | tur koşumları |
| `sonuclar/hata_kirilim_*`, `hata-kirilim-kazanan*` | `scripts/analiz_hata_kirilim.py`, `scripts/hata_kirilim_kazanan.py` | tahminler + veri |
| `sonuclar/yakin_kopya_*` | `scripts/yakin_kopya_olc.py`, `scripts/k5_test_yk_kshot.py` | veri |

**Önemli:** Koşum başına tahmin dosyaları (`preds_val.jsonl`, `preds_test.jsonl`; yalnız kimlik + etiket +
olasılık, toplam ≈ 206 MB) boyut nedeniyle depoda değildir. Yalnız `metrics*.json`'dan beslenen betikler
(maliyet, tur deltası, TTC K4 özeti) depodan doğrudan çalışır; tahmine dayalı tablolar (makro-F1 yeniden hesabı,
bootstrap, ECE, hata kırılımı) için ilgili koşumları yukarıdaki komutlarla yeniden üretin. Depodaki özet CSV'ler
(`sonuclar/`) makaledeki her sayının kaynağıdır.

## Dizin haritası

```
README.md · LICENSE · CITATION.cff · requirements.txt
konu.md                 konu kartı + ÖN-KAYIT + tarihli protokol ekleri
hipotezler/             ön-kayıtlı hipotez kartları (H01–H06b) + SIRALAMA.md
gunluk/                 deney günlüğü
env/                    KURULUM.md + requirements.lock (tam paket kilidi)
rakip/KURULUM.md        SetFit/BERTurk pinleri, protokol eşlemesi (rakip kodu kopyalanmadı)
data/                   README + bölme kimlikleri + ham dosya kilidi + manifest (metin yok)
scripts/                veri_hazirla.py · rakip_kos.py (rakip köprüsü) · kuyruk üreticileri · analiz/tablo betikleri
varyantlar/
  _ortak/               sarmalayıcıların ortak yardımcıları
  H01_setfit_emrecan/   Türkçe kodlayıcı
  H02_kmeans/           k-means seçimi (sec.py) + dondurulmuş kshot/*.json
  H03_metasil/          önişleme (öldürüldü)
  H04_emrecan_h02sec/   NİHAİ: Türkçe kodlayıcı + H02 seçimi
  H05a/H05b_e5_*        multilingual-e5 kodlayıcısı (öldürüldü)
  H06a/H06b_*           seçim varyantları
  K5_*_ttc[_test]/      K5 TTC genelleme ve test sarmalayıcıları
orkestra/               kosum.py (koşum sarmalayıcısı + damga) · kuyruk.py · beklenti_kontrol.py · leaderboard.py ·
                        replikasyon_kapisi.py · ortam_raporu.py
kuyruk/                 koşum kuyrukları (*.jsonl) + ön-kayıtlı beklentiler (*.beklenti.json)
runs/                   koşum başına config/metrics/metrics_test/kshot_ids/karisiklik + .done damgası
sonuclar/               leaderboard, ablasyon, test tabloları, tahlil/karar raporları, sonuclar/makale/
```

Kayıtlardaki makineye özgü mutlak yollar dışa aktarımda göreli yola çevrildi (`<proje>/`, `~/`, `<makine>`,
`<gecici>` yer tutucuları; sanal ortam yorumlayıcısı `python`). Kaynak çalışma alanında orkestra betikleri
`.claude/skills/konudan-makale/scripts/` altındaydı; depoda `orkestra/`'dadır ve 7 kuyruk betiğindeki yol satırı
buna göre (`WS / "orkestra"`) değiştirildi — başka kod değişikliği yoktur.

## Donanım

Tüm koşumlar tek bir **NVIDIA GeForce GTX 1650 (4 GB)** üzerinde yapıldı (sürücü 555.97, Windows 11, 15,9 GB RAM).
4 GB'a sığmak için SetFit kollarında kodlayıcının giriş sözcük gömmeleri donuk tutulur ve gradyan checkpoint kullanılır
(`--dondur-gomme`, `--grad-ckpt`; etkisi kapı A'da ölçüldü, `sonuclar/replikasyon-*.md`). GTX 1650'de AMP yavaş
olduğundan FP32 kullanıldı. Koşum başına süre ve bellek tepeleri `runs/*/metrics.json` ve
`sonuclar/makale/maliyet.csv`'dedir.

## Lisans

Kod ve belgeler: **MIT** (`LICENSE`), © 2026 Kürşat Küçükay, Ufuk Asil.

| Veri / bileşen | Lisans | Depoda |
|---|---|---|
| OffensEval-TR 2020 (Çöltekin 2020) | CC-BY | yalnız kimlik + sha256 |
| TTC-3600 (Kılınç ve ark. 2017) | CC BY 4.0 | yalnız kimlik + sha256 |
| TSATweets (Külcü, GitHub) | belirtilmemiş — araştırma amaçlı; yeniden dağıtılmaz | yalnız kimlik + sha256 |
| SetFit/sst5, SetFit/SentEval-CR | HF kartında belirtilmemiş (SST: Socher ve ark. 2013; CR: Hu & Liu 2004) | yalnız sha256 |
| SetFit (Tunstall ve ark. 2022) | Apache-2.0 | kopyalanmadı; `setfit==1.2.0` |
| Kodlayıcı modelleri | model kartlarındaki lisanslar | kopyalanmadı |

## Atıf

Makale henüz yayımlanmadı; künye kabulde eklenecek. Şimdilik `CITATION.cff`'i kullanın:

```bibtex
@unpublished{kucukay2026setfitturkce,
  title  = {Türkçe Az-Örnekli Metin Sınıflandırmada SetFit: Dile Özel Cümle Kodlayıcı ve Kümeleme Tabanlı Örnek Seçimi},
  author = {K{\"u}{\c{c}}{\"u}kay, K{\"u}r{\c{s}}at and Asil, Ufuk},
  note   = {Yayımlanmamış makale, Ostim Teknik Üniversitesi},
  year   = {2026}
}
```

İletişim: Kürşat Küçükay (sorumlu yazar) — 250801012@ostimteknik.edu.tr

---
<sub>Depo içeriği: 7313 dosya, 20.0 MB. Dışa aktarım `scripts/repo_disa_aktar.py`
(yazarların çalışma alanında) ile beyaz liste tabanlı üretildi ve veri metni sızıntısı için tarandı.</sub>
