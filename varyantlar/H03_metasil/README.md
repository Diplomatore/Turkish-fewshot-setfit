# H03_metasil — kart `hipotezler/H03.md`

**Ebeveynden fark (tek cümle):** modele giden metin (k-shot eğitim metni **ve** val/val_fewshot çıkarım metni) aynı
deterministik, etiketsiz `onisle.metasil` fonksiyonuyla önişlenir — check-in parantezi `\(@ [^)]*\)`, baştaki "I'm at/I’m at",
`URL` ve `@USER` yer tutucuları silinir; id, etiket, örnek seçimi ve geri kalan her şey ebeveynle aynı.

## Dosyalar
- `onisle.py` — saf fonksiyon. `test_onisle.py` — kartın istediği birim testleri (TSAT train'den 5 check-in, 5 URL, 5 @USER; elle yazılmış beklenen çıktılar) + 6 sentetik kenar durum: 21/21 geçti.
- `varyant_kos.py` — köprü sarmalayıcısı: `rakip_kos.oku_jsonl`'ı sarar (yalnız ilgili setin train/val/val_fewshot dosyalarının `text` alanı değişir; `test.jsonl` okunmaya çalışılırsa koşum düşer).
- `kontrol_cpu.py` — GPU'suz veri akışı + koşum-sonrası kontrolü.

## Nasıl koşulur
```
env/.venv/Scripts/python.exe varyantlar/H03_metasil/varyant_kos.py --onisleme metasil --yontem setfit \
  --model sentence-transformers/paraphrase-multilingual-mpnet-base-v2 --set <set> --k <k> --max-len 256 --seed <s> --out {RUN_DIR}/metrics.json
```
`--onisleme yok` = sarmalayıcı yolu açık, metin değişmez → ebeveyni bit-bit üretmeli (aşama 1 kontrol satırı `kontrol_H03_onislemeyok_offe_k8`).
Koşum sonrası `metrics.json`'a: `onisleme_silinen_belirtec_{train,val,valfs}`, tür bazında `onisleme_silinen_{url,user,checkin,imat}_*`,
`onisleme_degisen_metin_*`, `onisleme_bos_kalan` (val) + `_valfs/_train`, `onisleme_bos_kalan_oran_val`, `kshot_ayni_ebeveyn`, `kshot_ebeveyn_run`.
`preds_val.jsonl`'da `uzunluk_kar` **özgün** metin uzunluğuna döndürülür (ebeveynle aynı anlam; alt gruplar ham metinden), modele giden uzunluk `uzunluk_kar_girdi`.

## Uygulama yorumları
1. Boşluk sadeleştirme (`\s+→" "`, kırpma) **yalnız en az bir belirteç silinen** metinlere uygulanır; belirteçsiz metin bit-bit aynı kalır
   (kart: "silinir, boşluklar sadeleştirilir" — silme artığının temizliği olarak okundu; ilk sürüm her metne uyguluyordu, OffE'de
   belirteçsiz metinlerde çift boşlukları da değiştirdiği için daraltıldı).
2. "I'm at" yalnız metnin **başında** (kart: "öneki"); veride 0 örnek. Parantezsiz "@ yer" (ör. "@ bağdat cad.") check-in sayılmaz.
3. Sıra check-in → I'm at → URL → @USER; parantez içindeki @USER check-in olarak sayılır (sonuç metni sıradan bağımsız).
4. Silme sonrası boş kalan metin → özgün metin (sayılır). TSAT val'de 1/593 ("@USER"), valfs'te 1/300; OffE'de 0.

## CPU kontrol sonuçları (2026-10-01, GEÇTİ)
| set | k-shot id = ebeveyn | val değişen / silinen belirteç | valfs değişen / silinen | boş kalan (val) |
|---|---|---|---|---|
| TSAT (k=8 s0, k=32 s1) | evet | 161 / 241 | 94 / 149 | 1 (0.17%) |
| OffE (k=8 s0) | evet | 1521 / 2335 (yalnız @USER) | 98 / 155 | 0 |
`--onisleme yok`: hiçbir metin değişmiyor. Koşum-sonrası kısım ebeveyn çıktılarının geçici kopyasında sınandı: sayaçlar tutarlı,
`preds_val.uzunluk_kar` ebeveynle aynı, `test_` anahtarı yok, köprü metrikleri değişmiyor. Test bölmesi okuma girişimi reddediliyor.
