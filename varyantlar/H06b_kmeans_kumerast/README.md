# H06b_kmeans_kumerast — kart `hipotezler/H06b.md` (K4 tur 3, Dal-Ö; sha256 75a6bab7…)

**Ebeveynden (H02_setfit_mmpnet_kmeans) fark (tek cümle):** aynı havuz, aynı mmpnet gömme önbelleği ve aynı KMeans kümelerinden temsilci
"merkeze en yakın üye" yerine "küme üyeleri arasından tekdüze rastgele" seçilir; gövde (mmpnet) ve geri kalan her şey H02 ile aynı.

## Dosyalar
- `sec_kumerast.py` — `sec --kural {merkez,kume_ici_rastgele}` (H02 `sec.py`'nin havuzlar/cache_oku salt-okunur içe aktarılır; KMeans her hücre/sınıfta
  TEK kez fit, iki kural aynı `km`'den) ve `dogrula` (mekanik ön koşul 1–3, dosya yazmaz). Çıktı `kshot/` (50) + `kshot/_ozet.json`.
- `varyant_kos.py` — köprü sarmalayıcısı (H02 türevi; mmpnet kilidi korunur). Eğitimden önce dosya sha = `_ozet.json`, `secim_kural` = kume_ici_rastgele,
  dosya içi küme üyeliği; koşumda ayrıca küme birleşimi = koşumun gördüğü sınıf havuzu.
- `kontrol_cpu.py <geçici>` — GPU'suz kontrol.

## Nasıl koşulur
Şef başlatır: `env/.venv/Scripts/python.exe scripts/ayrik_baslat.py k4-t3-H06b`. Satırlar H02 satırlarından yalnız betik yolu farkıyla
(`--secim kmeans` düşer). Kontrol satırı `kontrol_H06b_h02kshot_offe_k8` = `--kshot-dizin varyantlar/H02_kmeans/kshot` → `20261001-193636_H02_…_offe_k8_s0`
valfs 0.6038014995360967 bit-bit. Süre ≈ 84 dk.

## Uygulama yorumları (kartın açık bıraktığı noktalar)
1. RNG `default_rng([seed, k, sinif_indeksi])`: **sinif_indeksi = sınıfın etiket değeri** int(c) (df.label.unique() içindeki konumu değil; OffE'de sıra [1,0]).
2. "id'ye göre sıralama" = id dizgesinin sözlük sırası.
3. Tek üyeli kümede rng.choice çağrılmaz; numpy'de 1 elemanlı choice RNG durumunu ilerletmediği doğrulandı → iki okuma eşdeğer.
4. Boş küme H02 kuralıyla doldurulur (gözlenen 0). Seçilen id'lerin sınıf içi sırası havuz sırası.

## Mekanik ön koşul (kart) — koşumdan ÖNCE doğrulandı (2026-10-02, `dogrula` GEÇTİ)
(1) `--kural merkez` H02'nin 50 dosyasını (ids_sinif + ids) 50/50 yeniden üretti ve `sec.kmeans_sec` ile aynı; iki kuralın küme atamaları özdeş.
(2) rastgele: `kume_uyesi` 50/50, havuzda/train'de, sınıf başına tam k, yinelenen yok. (3) 40/40 k≥4 hücresi (ve 50/50) H02'den farklı.
`param_sayisi` = H02 (278,043,648). Bileşim (öngörü 1; bilgi): OffE OFF ort. uzunluk 148.1 kar. (H02 117.5); TSAT positive check-in 0.142 (H02 0.209), URL 0.371.

## Mekanik alanlar (metrics.json)
`secim_kural`, `secim_kural_rastgele`, `kume_uyesi` (varyant kipinde), `secim_sha256`, `kshot_gecerli`, `n_train_tutarli`, `kshot_ayni_H02`,
`kshot_H02den_farkli_id`, `h02_run`, `kshot_ort_uzunluk_kar`, `govde_*`; kontrol kipinde `metrik_ayni_H02`, varyant kipinde `plasebo_metrik_ayni_H02`.
CPU kontrolü GEÇTİ: argparse, 50/50 veri akışı, kontrol kipi = H02 id'leri, negatifler (_ozet, küme üyeliği bozuk, emrecan, TTC) eğitimden önce ret;
kuyruk 52 satır (1:2, 2:8, 3:42), 50 tekil; torch.cuda başlatılmadı.
