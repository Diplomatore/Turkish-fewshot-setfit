# H04_emrecan_h02sec — kart `hipotezler/H04.md` (K4 tur 2, birleşim Seçenek A)

**Ebeveynden (H02_setfit_mmpnet_kmeans) fark (tek cümle):** SetFit gövdesi `paraphrase-multilingual-mpnet-base-v2@4328cf26` yerine
`emrecan/bert-base-turkish-cased-mean-nli-stsb-tr@7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe` (H01'in gövdesi, tokenizer gövdeyle birlikte);
k-shot örnekleri H02'nin dondurulmuş seçim dosyalarından (`varyantlar/H02_kmeans/kshot/`, salt-okunur) birebir; başka her şey H02 ile aynı.

## Dosyalar
- `varyant_kos.py` — köprü sarmalayıcısı. H01'in gövde/pin mantığı + H02'nin `create_samples` yaması (ikisi de satır satır aynı;
  H01/H02 dosyaları değiştirilmedi, içe de aktarılmadı). Ortak yardımcı: `varyantlar/_ortak/varyant_kosum.py` (yeni dosya;
  `ortak.py`'ye dokunulmadı — H03 kuyruğu onu her koşumda yeniden içe aktarıyor).
- `kontrol_cpu.py` — GPU'suz kontrol (aşağıda).
- Kuyruk/beklenti üreticisi: `scripts/k4_t2_kuyruk_olustur.py` → `kuyruk/k4-t2-H04.jsonl` + `kuyruk/k4-t2-H04.beklenti.json`.

## Nasıl koşulur
Şef başlatır (tek kuyruk, bölme yok): `env/.venv/Scripts/python.exe scripts/ayrik_baslat.py k4-t2-H04` (kademeli; aşama 1→2 kapıları otomatik;
aşama 3 son aşama → bitince elle `beklenti_kontrol.py --kok . --kuyruk k4-t2-H04 --asama 3`). Satır biçimi:
```
env/.venv/Scripts/python.exe varyantlar/H04_emrecan_h02sec/varyant_kos.py --secim kmeans --yontem setfit \
  --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set <offenseval_tr|tsatweets> --k <k> --max-len 256 --seed <s> --out {RUN_DIR}/metrics.json
```
H01 satırıyla aynı köprü argümanları (betik yolu + `--secim` farklı); H02 satırına göre tek fark `--model`. `--cevrimici` gerekmez (pinli
anlık görüntü yerelde, H01'den). `--secim ilk_k` = `create_samples(df,k,seed)` = H01'in örnekleri → aşama-1 kontrol satırı
`kontrol_H04_ilkk_offe_k8` `20261001-181515_H01_setfit_emrecan_offe_k8_s0` valfs'ini (0.6124031007751938) bit-bit üretmeli.

## Mekanik ön koşul (kart) nasıl uygulanıyor
- **Eğitimden önce:** seçim dosyasının sha256'sı, aynı (set,k,seed)'deki H02 koşumunun (`config.varyant` tam eşleşme, `.done rc=0`, tek koşum)
  `metrics.secim_sha256`'sıyla karşılaştırılır; farklıysa koşum başlamaz (rc≠0 → kapı İHLAL / teşhis). Dosya tek okumayla hem sha'lanır hem ayrıştırılır.
- **Koşum sonrası** `metrics.json` alanları: `secim_sha256`, `h02_secim_sha256`, `secim_sha_H02_ayni`, `kshot_ayni_H02` (köprünün `kshot_ids.json`'ı
  H02 koşumununkiyle sıra dahil), `kshot_H02den_farkli_id`, `metrik_ayni_H02` (plasebo yakalayıcı: val+valfs H02 ile bit-bit aynı mı),
  `kshot_ayni_ebeveyn` (kök baseline'a göre; beklenen 0), `kshot_gecerli`, `n_train_tutarli`, `h02_run`; ilk_k yolunda `h01_run`, `kshot_ayni_H01`,
  `metrik_ayni_H01`; H01'in `govde_*` alanları (`govde_max_seq_length` 256, `govde_gomme_donuk` 1, …).

## CPU kontrolü (GPU'suz) — `kontrol_cpu.py <geçici_klasör>`
torch.cuda saf Python düzeyinde sabitlenir (`_ortak/cpu_durdurucu.py`; os.environ yetmez — tur-1 olayı); sonda `torch.cuda.is_initialized()==False`.
**2026-10-01 sonucu GEÇTİ** (çıktı: scratchpad `h04_kontrol.log`):
- argparse `allow_abbrev=False`: `--k 8` köprüye kalıyor; `--kshot X` kısaltması `--kshot-dizin`e yutulmuyor; varsayılan dizin H02 `kshot/`, `--secim` varsayılanı kmeans.
- **50/50** (set,k,seed) kmeans: gerçek `rakip_kos.main()` → modele gidecek id listesi = seçim dosyası = H02 koşumunun `kshot_ids.json`'ı (sıra dahil);
  dosya sha256 = H02 `secim_sha256`; gövde yolu pinli emrecan `@7e10e2fb` anlık görüntüsü; `kshot/` dizini kontrol boyunca bayt düzeyinde değişmedi.
- ilk_k (OffE k=8 s0, TSAT k=2 s0, OffE k=32 s4): eğitim kayıtları (alanlar + sıra) `create_samples(df,k,seed)` ile ve id'ler H01 koşumuyla birebir
  (kontrol referansı `20261001-181515_H01_setfit_emrecan_offe_k8_s0`).
- Negatif: sha'sı farklı dosya → eğitimden ÖNCE ret (kshot_ids.json yazılmadı); mmpnet gövdesi → ret; TTC → ret.
- Gövde CPU: BertModel + BertTokenizerFast, sözlük 32000, mean pooling, 2 modül, max_seq_length 256, donuk gömme, grad ckpt açık, 110,617,344 param;
  16 k-shot metni encode → [16, 768], sonlu.
- `sonrasi()` (H01 metrics'inin köprü-alanlı kopyasında): kmeans → `kshot_ayni_H02`=1, `secim_sha_H02_ayni`=1, `kshot_ayni_ebeveyn`=0, `n_train_tutarli`=1,
  `kshot_ort_uzunluk_kar` 117.81 (= H02 koşumununki); ilk_k → `kshot_ayni_H01`=1, `kshot_ayni_ebeveyn`=1.
- Kuyruk: 52 satır (a1 2 / a2 8 / a3 42), 50 tekil ızgara; kontrol satırının komutu H01 ebeveyn satırıyla betik yolu + `--secim ilk_k` dışında birebir,
  zaman sınırı/kural/gpu_zorunlu/seed aynı; ızgara satırları H01'e göre betik + `--secim kmeans`, H02'ye göre betik + `--model` farkı (üreticide assert).
- `torch.cuda.is_initialized()` = False (GPU'ya hiç gidilmedi).
