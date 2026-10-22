# H01_setfit_emrecan — kart `hipotezler/H01.md`

**Ebeveynden fark (tek cümle):** SetFit gövdesi `paraphrase-multilingual-mpnet-base-v2@4328cf26` yerine
`emrecan/bert-base-turkish-cased-mean-nli-stsb-tr@7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe` (tokenizer gövdeyle birlikte); başka her şey ebeveynle aynı.

## Nasıl koşulur
Kuyruk satırı (şef başlatır; `kuyruk/k4-t1-H01-p01.jsonl`, `-p02.jsonl`), ebeveyn satırıyla birebir aynı argümanlar, yalnız betik yolu ve `--model` farklı:
```
env/.venv/Scripts/python.exe varyantlar/H01_setfit_emrecan/varyant_kos.py --yontem setfit \
  --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set <offenseval_tr|tsatweets> --k <k> --max-len 256 --seed <s> --out {RUN_DIR}/metrics.json
```
Model HF önbelleğinde (`data/hf_cache`, yalnız json/txt/safetensors, 2026-10-01 indirildi) → **`--cevrimici` GEREKMEZ**; köprü pinli sha'nın yerel anlık görüntüsünü çevrimdışı açar.

## Ne yapar
`scripts/rakip_kos.py` değiştirilmez; sarmalayıcı onu modül olarak yükler, `MODEL_SHA`'ya yeni gövdenin pinini ekler ve
`rk.main()`'i çağırır. `SetFitModel.from_pretrained` yalnız **sarılır** (aynı nesneyi döndürür) ki koşum sonunda yüklenen
modülün gerçek değerleri `metrics.json`'a yazılabilsin: `govde_max_seq_length`, `govde_mimari`, `govde_tokenizer`,
`govde_sozluk`, `govde_havuzlama`, `govde_gomme_donuk`, `govde_grad_ckpt`, `kart`.
Neden: modelin `sentence_bert_config.json`'ı `max_seq_length=75`; köprünün `metrics.max_len` alanı yalnız argüman yankısıdır,
256'ya gerçekten ezildiği ancak modülden okunarak doğrulanır (beklenti `govde_max_seq_length ∈ [256,256]`).

## CPU kontrolü (GPU'suz) — `kontrol_cpu.py <geçici_klasör>`
2026-10-01 sonucu GEÇTİ: pinli anlık görüntü yolu çözülüyor; BertModel + BertTokenizerFast (cased, 32k), havuzlama mean,
2 modül (Transformer+Pooling, normalizasyon yok); kart varsayılanı 75 → 256 (256 token'da kesiyor); toplam 110,617,344
parametre, donuk gömme sonrası eğitilen 86,041,344 (ebeveyn 86M ile aynı ölçek); grad ckpt destekli ve açık;
2 adımlık açık CPU döngüsünde (CosineSimilarityLoss, lr 2e-5) gömme matrisi değişmedi, katman 0 değişti; token uzunluğu
BERTurk/mmpnet ≈ 0.88–0.91 (TSAT medyan 16 vs 18, OffE 24 vs 27; hiçbir train örneği 256'yı aşmıyor).
