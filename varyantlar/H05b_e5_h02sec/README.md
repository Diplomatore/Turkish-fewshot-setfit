# H05b_e5_h02sec — kart `hipotezler/H05b.md` (K4 tur 3, Dal-Ö; sha256 0c8cbbcb…)

**Ebeveynden (H02_setfit_mmpnet_kmeans) fark (tek cümle):** SetFit gövdesi `paraphrase-multilingual-mpnet-base-v2@4328cf26` yerine
`intfloat/multilingual-e5-base@d128750597153bb5987e10b1c3493a34e5a4502a`, checkpoint sözleşmesiyle (Transformer → mean Pooling → Normalize;
eğitim ve çıkarım metninin başına `"query: "`; tokenizer aynı XLM-R 250002); k-shot örnekleri H02'nin dosyalarından (`varyantlar/H02_kmeans/kshot/`,
salt-okunur) birebir; başka her şey H02 ile aynı.

## Dosyalar
- `varyant_kos.py` — köprü sarmalayıcısı (H04 sarmalayıcısının türevi; H02/H04 dosyaları değiştirilmedi/içe aktarılmadı). Ortak parçalar
  `varyantlar/_ortak/t3_ortak.py` (YENİ: H04 seçicisinin kopyası, H03 deseni önek okuyucusu, gözlemciler, gövde alanları).
- `kontrol_cpu.py` → `varyantlar/_ortak/t3_e5_kontrol.py` (H05a ile ortak GPU'suz kontrol).
- Kuyruk/beklenti üreticisi: `scripts/k4_t3_kuyruk_olustur.py --kart H05b` → `kuyruk/k4-t3-H05b.jsonl` + `.beklenti.json`.
- Model: `snapshot_download(revision=d1287505…, allow_patterns=["*.json","*.txt","*.safetensors","sentencepiece.bpe.model","1_Pooling/*","2_Normalize/*"])`
  ile `data/hf_cache` (HF_HOME) önbelleğine indirildi (2026-10-02 ~00:05). HF API (2026-10-01/02): lisans MIT, gated=false, private=false.
  Repoda `2_Normalize/` klasörü yok (Normalize parametresiz; sentence-transformers modules.json'dan kurar). `"*.json"` deseni `onnx/*.json`
  küçük dosyalarını da aldı (onnx modelleri alınmadı).

## Nasıl koşulur
Şef başlatır: `env/.venv/Scripts/python.exe scripts/ayrik_baslat.py k4-t3-H05b`. Satır:
```
env/.venv/Scripts/python.exe varyantlar/H05b_e5_h02sec/varyant_kos.py --govde e5 --onek "query: " --yontem setfit \
  --model intfloat/multilingual-e5-base --set <offenseval_tr|tsatweets> --k <k> --max-len 256 --seed <s> --out {RUN_DIR}/metrics.json
```
H02 satırına göre fark: betik yolu, `--secim kmeans` yerine `--govde e5 --onek "query: "`, `--model` (üreticide assert). Aşama-1 kontrol satırı
`kontrol_H05b_mmpnet_onekyok_offe_k8` = `--govde mmpnet --onek ""` → `20261001-193636_H02_setfit_mmpnet_kmeans_offe_k8_s0` valfs 0.6038014995360967 bit-bit.

## Mekanik alanlar (metrics.json)
`onek_uygulandi` (modele GERÇEKTEN giden metinlerden: Trainer train_dataset + predict_proba gözlemcisi; hepsi önekli ve sayılar tam → 1), `onek_n_*`,
`onek_cift`; `kshot_ayni_H02`, `secim_sha256`, `secim_sha_H02_ayni` (eşitsizlikte eğitim BAŞLAMAZ), `h02_run`; `govde_moduller`
("Transformer,Pooling,Normalize"), `govde_normalize`, `govde_tokenizer`, `govde_sozluk` (250002), `govde_max_seq_length`; `kshot_gecerli`,
`n_train_tutarli`, `kshot_ort_uzunluk_kar` (özgün metin); kontrol kipinde `metrik_ayni_H02`, varyant kipinde tanı alanı `plasebo_metrik_ayni_H02`.
`preds_val.jsonl`: `uzunluk_kar` ÖZGÜN metin uzunluğu (ebeveynle aynı anlam), `uzunluk_kar_girdi` = modele giden (+7).

## CPU kontrolü (2026-10-02, GEÇTİ)
50/50 hücrede modele gidecek id'ler = H02 dosyası = H02 koşumu, sha = H02; eğitim + val + val_fewshot metinlerinin tamamı "query: " + özgün;
gövde yolu pinli e5 (çevrimdışı çözülüyor); kontrol kipinde metin özgün, gövde mmpnet pini. e5 CPU: XLMRobertaModel + XLMRobertaTokenizerFast, 250002,
modüller Transformer,Pooling,Normalize, 278,043,648 param, gömme normu 1.0; "query:" → "▁que","ry",":". Gözlemciler önekli 1 / öneksiz 0 / çift önek
yakalar. Kuyruk 52 satır (1:2, 2:8, 3:42), 50 tekil ızgara, ızgaranın tamamı `--govde e5 --onek "query: "`. torch.cuda başlatılmadı.
