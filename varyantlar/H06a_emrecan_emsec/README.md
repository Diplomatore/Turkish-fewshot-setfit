# H06a_emrecan_emsec — kart `hipotezler/H06a.md` (K4 tur 3, Dal-T; sha256 5a1f6f0e…)

**Ebeveynden (H04_setfit_emrecan_h02sec) fark (tek cümle):** k-means k-shot seçimi mmpnet@4328cf26 yerine emrecan@7e10e2fb'nin ön-eğitimli
(SetFit-öncesi) gömmelerinde yapılır (aynı havuz `create_samples(df,10·k,seed)`, aynı `KMeans(k, n_init=10, random_state=seed)`, aynı merkez-en-yakın
kuralı; tek-model sistem); gövde ve geri kalan her şey H04 ile aynı.

## Dosyalar
- `sec_emrecan.py` — H02 `sec.py`'nin işlem zinciri (havuzlar + kmeans_sec salt-okunur içe aktarılır), gömme kaynağı emrecan. `gomme` (CPU, 4 iş parçacığı,
  set başına tek encode; 2026-10-01 23:59:32 – 2026-10-02 00:05:13; OffE 2981 + TSAT 3113 id = 5 seed × k=32 havuz birleşimi, yalnız train — H02 ile
  aynı kapsam daraltması; KMeans yalnız havuz noktalarını gördüğünden seçim tüm-train gömmesiyle aynı) → `cache/`; `sec` → `kshot/<set>_k<k>_s<seed>.json`
  (50) + `kshot/_ozet.json` (sha256'lar, bileşim özetleri).
- `varyant_kos.py` — köprü sarmalayıcısı (H04 türevi). Eğitimden önce dosya sha = `_ozet.json` ve gömme alanı emrecan@7e10e2fb; değilse başlamaz.
- `kontrol_cpu.py <geçici> --bagimsiz-cache <npz>` — GPU'suz kontrol + bağımsız yeniden üretim.

## Nasıl koşulur — DİKKAT: kuyruk HENÜZ YAZILMADI
H05a ile aynı neden (ebeveyn H04). H04 bitip karar yazılıp Dal-T seçilince: `scripts/k4_t3_kuyruk_olustur.py --kart H06a`, sonra `ayrik_baslat.py k4-t3-H06a`.
Satırlar H04 satırlarından: yalnız betik yolu (`--secim kmeans` düşer). Kontrol satırı `kontrol_H06a_h02kshot_offe_k8` = `--kshot-dizin varyantlar/H02_kmeans/kshot`
→ H04 OffE k=8 s0 bit-bit. Süre ≈ 75 dk (H01 emrecan ızgarası 72.8 dk + duman + kontrol; gerçek yazımda H04 süreleri kullanılır).

## Mekanik ön koşul (kart) — koşumdan ÖNCE doğrulandı (2026-10-02)
- **Bağımsız yeniden üretim 50/50:** `scripts/analiz_tur1_secim_ortusme.py` değiştirilmeden, kendi (2026-10-01 21:15'te ayrı süreçte hesaplanmış) emrecan
  önbelleğinin kopyasıyla koşturuldu; B seçimi `sec.kmeans_sec` çağrıları kaydedilerek id düzeyinde alındı → 50/50 birebir; yeniden üretilen CSV
  `sonuclar/tur1_secim_ortusme.csv` ile bayt-bayt aynı (CSV geçici klasöre yönlendirildi, sonuclar/ değişmedi); iki önbellek arası gömme farkı 0.0.
- H02 ile ortak id 199/1550 = %12.84 (kart ≈%12.8 ± 1); 40/40 k≥4 hücresi (ve 50/50) H02'den farklı; boş küme 0; `kshot_gecerli` 50/50.
- Bileşim (öngörü 1; bilgi): OffE OFF ort. uzunluk 139.3 kar.; TSAT positive URL payı 0.507, check-in 0.151.

## Mekanik alanlar (metrics.json)
`secim_gomme` ("emrecan@7e10e2fb"), `secim_gomme_emrecan`, `secim_sha256`, `kshot_gecerli`, `n_train_tutarli`, `kshot_ayni_H02`, `kshot_H02den_farkli_id`,
`h02_run`, `h04_run`, `kshot_ayni_H04`, `kshot_ort_uzunluk_kar`, `govde_*`; kontrol kipinde `metrik_ayni_H04`, varyant kipinde `plasebo_metrik_ayni_H04`.
CPU kontrolü GEÇTİ: argparse, 50/50 veri akışı, kontrol kipi = H02 id'leri, negatifler (sha/_ozet, mmpnet, TTC) eğitimden önce ret,
gövde CPU BertModel 110,617,344 param; sonrasi() testinde H04 yerine H01 koşumu VEKİL (H04 runs/ okunmadı); torch.cuda başlatılmadı.
