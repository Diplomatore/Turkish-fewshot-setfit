# Veri — indirme ve hazırlama

Bu depo **hiçbir veri metni içermez.** Burada yalnız şunlar vardır:

| Dosya | İçerik |
|---|---|
| `raw/raw_lock.json` | Ham dosyaların sabit (commit'e bağlı) URL'leri ve ölçülen sha256 değerleri |
| `splits/<set>_seed42.json` | Tohum 42 ile üretilmiş train/val/test(/val_fewshot) **kimlik listeleri** (metin yok) |
| `data_manifest.md`, `data_manifest.json` | İndirme, önişleme, tekilleştirme, sızıntı denetimi, lisans; alıntı/örnek metinler çıkarıldı |
| `_tablolar.md` | Otomatik dağılım/uzunluk tabloları |

## Veriyi indirip hazırlamak

```bash
# depo kökünden, etkin sanal ortamla (bkz. ana README "Kurulum")
export PYTHONIOENCODING=utf-8 HF_HOME="$PWD/data/hf_cache"
python scripts/veri_hazirla.py
```

Betik idempotenttir: ham dosyaları `raw_lock.json`'daki URL'lerden indirir, **sha256'yı kilitle karşılaştırır**
(uyuşmazlık = hata), `splits/*.json` mevcut olduğu için bölmeleri **yeniden üretmez, kimliklerden okur** ve
`data/<set>/{train,val,test,val_fewshot}.jsonl` dosyalarını yazar (satır başına `{"id","text","label","label_text"}`).
Üretilen jsonl'lerin sha256'ları `data_manifest.json → setler.<set>.bolmeler.<bölüm>.sha256` ile karşılaştırılabilir.

| Set | Kaynak (sabit sürüm) | Lisans |
|---|---|---|
| OffensEval-TR 2020 | coltekin.github.io/offensive-turkish (zip, sha256 kilitli) | CC-BY |
| TTC-3600 | github.com/denopas/TTC-3600 @ `e72a02dc` (UCI: DOI 10.24432/C5P32W) | CC BY 4.0 |
| TSATweets | github.com/sercankulcu/sentiment-analysis-of-tweets-in-Turkish @ `9647a08a` | **belirtilmemiş** — yalnız araştırma amaçlı; metinler yeniden dağıtılmaz |
| SetFit/sst5, SetFit/SentEval-CR (kapı A, İngilizce) | Hugging Face, revizyon sabit | kaynak lisansları |

Notlar: TTC-3600 `.rar` dosyası Windows'ta yerleşik `tar.exe` (bsdtar) ile açılır; diğer sistemlerde `bsdtar`
veya `pip install rarfile` + `unrar` gerekir. TSATweets'te `@kullanıcı → @USER` ve URL → `URL` maskelemesi uygulanır.
Hiçbir kaynak HF hesabı / lisans onayı gerektirmez.
