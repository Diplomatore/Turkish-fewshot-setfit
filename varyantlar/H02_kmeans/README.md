# H02_kmeans — kart `hipotezler/H02.md`

**Ebeveynden fark (tek cümle):** k-shot örnekleri `create_samples(df,k,seed)` yerine aynı seed'in `create_samples(df,10·k,seed)`
havuzundan, sınıf başına ebeveyn gövdesinin ön-eğitimli gömmeleri üzerinde `KMeans(k, n_init=10, random_state=seed)` küme
merkezlerine en yakın gerçek örneklerle seçilir; başka her şey ebeveynle aynı.

## Dosyalar
- `sec.py` — seçim (CPU). `gomme` (artımlı gömme önbelleği → `cache/`), `sec` (50 dosya → `kshot/<set>_k<k>_s<seed>.json` + `kshot/_ozet.json`).
- `varyant_kos.py` — köprü sarmalayıcısı: `setfit.data.create_samples`'ı dondurulmuş seçim dosyasını okuyan fonksiyonla değiştirir.
- `kontrol_cpu.py` — GPU'suz veri akışı kontrolü.

## Nasıl koşulur
```
# (bir kez, yapıldı 2026-10-01) seçim dosyaları — CPU
env/.venv/Scripts/python.exe varyantlar/H02_kmeans/sec.py gomme --en-cok 3000   # tekrarla: eksik kalmayana dek
env/.venv/Scripts/python.exe varyantlar/H02_kmeans/sec.py sec
# kuyruk satırı (şef başlatır; kuyruk/k4-t1-H02-p0{1,2}.jsonl)
env/.venv/Scripts/python.exe varyantlar/H02_kmeans/varyant_kos.py --secim kmeans --yontem setfit \
  --model sentence-transformers/paraphrase-multilingual-mpnet-base-v2 --set <set> --k <k> --max-len 256 --seed <s> --out {RUN_DIR}/metrics.json
```
`--secim ilk_k` = havuzun ilk k'sı = ebeveynin örnekleri → ebeveyni bit-bit üretmeli (aşama 1 kontrol satırı `kontrol_H02_ilkk_offe_k8`).

## Uygulama yorumları (kartın açık bıraktığı noktalar)
1. "Merkeze en yakın gerçek örnek" küme **üyeleri** arasında aranır → yinelenen id olamaz; eşitlikte havuz sırası.
2. Boş küme olursa havuz sırasıyla doldurulur (`secim_bos_kume_doldurma`); 50 hücrenin hiçbirinde olmadı (0).
3. Sınıf içi sıra = havuz sırası (= ebeveyn örnekleyicisinin sırası); sınıf sırası `df.label.unique()`.
4. Gömme: `paraphrase-multilingual-mpnet-base-v2@4328cf26`, SetFit-öncesi, `max_seq_length=256`, mean pooling, L2-normalize,
   **CPU'da** (kart "GPU'da birkaç dakika" diyordu; o an GPU kapı B'de meşguldü). Önbellek **yalnız havuz birleşimi**
   (5 seed × k=32 havuzu; küçük k havuzları bunların öneki — betik assert ile denetler): OffE 2,981 + TSAT 3,113 tweet. KMeans
   yalnız havuz noktalarını gördüğü için seçim tüm-train gömmesiyle aynıdır; tüm OffE train CPU'da ≈30 dk sürecekti.
5. Seçim dosyaları dondurulmuş eserdir: OMP iş parçacığı 1 ve 4 ile bayt düzeyinde aynı (inertia 8 haneye yuvarlandı;
   id'ler hiç oynamadı). Her koşum dosyanın sha256'sını `metrics.secim_sha256`'ya yazar.

## CPU kontrol sonuçları (2026-10-01)
- Önek-tutarlılık (kart iddiası): `create_samples(df,k,s)` = havuz(10k)'nın sınıf başına ilk k'sı ve havuz(k) = havuz(32) öneki — 50/50.
- `kshot/*.json`'daki `ebeveyn_ids` = gerçek ebeveyn koşumlarının `kshot_ids.json`'ı (sıra dahil) — 50/50.
- 50 hücrenin **hepsinde** seçim ebeveynden farklı (k=2'de 2–6, k=32'de 57–89 farklı id); boş küme 0.
- Sarmalayıcı → gerçek `rakip_kos.main()` (model yüklemesinden hemen önce durdurularak): kmeans seçimi dosyayla birebir;
  `ilk_k` kayıtları (alanlar + sıra) ebeveyn `create_samples` çıktısıyla birebir; TTC reddediliyor.
- Ön bilgi (ikincil metrik, karar değil): seçilen örneklerin ort. uzunluğu çoğu hücrede ebeveynden kısa (ör. TSAT k=2 s0 34.5 vs 69.8 kar.);
  TSAT positive'lerde URL oranı k=32'de çoğunlukla düşük (0.28–0.41 vs 0.34–0.63), check-in oranı karışık — kartın "ters risk"i ölçülecek.
