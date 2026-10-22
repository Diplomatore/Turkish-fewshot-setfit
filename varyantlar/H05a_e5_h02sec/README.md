# H05a_e5_h02sec — kart `hipotezler/H05a.md` (K4 tur 3, Dal-T; sha256 3b8e4678…)

**Ebeveynden (H04_setfit_emrecan_h02sec) fark (tek cümle):** SetFit gövdesi `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr@7e10e2fb` yerine
`intfloat/multilingual-e5-base@d128750597153bb5987e10b1c3493a34e5a4502a`, checkpoint sözleşmesiyle (XLM-R tokenizer, Transformer → mean Pooling →
Normalize, eğitim ve çıkarım metnine `"query: "`); k-shot örnekleri H04 ile (= H02 dosyaları) birebir; başka her şey H04 ile aynı (max_seq_length 256).

## Dosyalar
- `varyant_kos.py` — köprü sarmalayıcısı (H04 türevi; H05b ile aynı zincir; ek olarak koşum sonrası H04 koşumu: `h04_run`, `kshot_ayni_H04`).
- `kontrol_cpu.py` → `varyantlar/_ortak/t3_e5_kontrol.py`. Model indirmesi: H05b README'si (aynı pinli anlık görüntü, `data/hf_cache`).

## Nasıl koşulur — DİKKAT: kuyruk HENÜZ YAZILMADI
Ebeveyn H04 olduğundan kuyruk satırlarının `--ebeveyn` run id'leri ve beklentinin ebeveyn-göreli sınırları (hücre tavanı +0.10, k=32 yön/teşhis
−0.10, kontrol satırının bit-bit referansı) H04'ün ölçümlerinden yazılır. H04 kuyruğu bitip `sonuclar/karar-H04.md` yazıldıktan ve Dal-T seçildikten sonra:
`env/.venv/Scripts/python.exe scripts/k4_t3_kuyruk_olustur.py --kart H05a` (bu koşullar yoksa reddeder) → `kuyruk/k4-t3-H05a.jsonl` + `.beklenti.json`;
sonra `scripts/ayrik_baslat.py k4-t3-H05a`. Satırlar H04 satırlarından türetilir: betik yolu, `--secim kmeans` yerine `--govde e5 --onek "query: "`,
`--model` emrecan → e5. Kontrol satırı `kontrol_H05a_emrecan_onekyok_offe_k8` = `--govde emrecan --onek ""` → H04'ün OffE k=8 s0 valfs'i bit-bit.
Süre ≈ 84 dk (H02 hücre süreleri; e5 = XLM-R base). Yapı testi (H02 vekil, scratchpad) 52 satır, beklenti sentetik sınamada aşama 1–3 GEÇTİ.

## Mekanik alanlar / CPU kontrolü
H05b ile aynı alanlar + `h04_run`, `kshot_ayni_H04`, kontrol kipinde `metrik_ayni_H04` (varyant kipinde `plasebo_metrik_ayni_H04`).
CPU kontrolü 2026-10-02 GEÇTİ (H05b ile aynı maddeler; kontrol kipi emrecan pini; sonrasi() testinde H04 yerine H02 koşumu VEKİL — H04 runs/ okunmadı).
