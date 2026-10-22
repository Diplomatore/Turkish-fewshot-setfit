# K5_H04_ttc — K5 TTC val doğrulaması, aday (a) H04 (`H04_setfit_emrecan_h02sec`)

**Ön-kayıt:** konu.md "ÖN-KAYIT — Eleme Protokolü" madde 3. TTC `val` (= val_fewshot, 340 belge) üzerinde k ∈ {2,4,8,16,32} × 5 seed, **bir kez**.
Karşılaştırma `baseline_setfit_mmpnet_ttc_k*` (aynı k, seed). Karar `scripts/k5_ttc_karar.py --aday H04`. **Yalnız kullanıcı H04'ü
dondurursa koşulur** (madde 3: tek aday; H06a için eşdeğeri `varyantlar/K5_H06a_ttc/`).

**H04'ten fark (tek cümle):** konfigürasyon aynı (gövde emrecan@7e10e2fb, H02'nin k-means seçimi mmpnet@4328cf26 uzayında, havuz 10·k,
KMeans(k, n_init=10, random_state=seed), num_iterations 20, gövde lr 2e-5, batch 16, max_len 256, LR başlık, donuk sözcük gömmesi, grad ckpt);
yalnız set TTC-3600'dür ve seçim dosyaları TTC train havuzundan aynı kodla üretilmiştir.

## Dosyalar
- `sec_ttc.py` — seçim (CPU, 2 iş parçacığı). H02 `sec.py`'yi **değiştirmeden** içe aktarır, `cmd_gomme`/`cmd_sec`'i aynen çağırır; yalnız
  `SETLER={"ttc3600":"ttc"}`, `CACHE`, `KSHOT` bu klasöre yönlendirilir. Çıktı: `cache/ttc3600_mmpnet4328cf26_L256.{npz,meta.json}`
  (TTC havuz birleşimi 2720 belge, yalnız train), `kshot/ttc3600_k<k>_s<seed>.json` (25) + `kshot/_ozet.json`.
- `varyant_kos.py` — köprü sarmalayıcısı, `H04_emrecan_h02sec/varyant_kos.py`'nin türevi. H04'ten farkları (konfigürasyon değil):
  (1) yalnız `--set ttc3600`; (2) seçim dosyaları bu klasörden; (3) eğitimden önce sha256 = `_ozet.json` + gömme alanı mmpnet@4328cf26
  (TTC'de H02 koşumu yok); (4) kök baseline `baseline_setfit_mmpnet_ttc_k<k>_s<seed>` eğitimden önce bulunur (yoksa başlamaz);
  (5) kontrol kipi `--secim ilk_k` gövde mmpnet ile → kök baseline'ı bit-bit (`metrik_ayni_EB`); (6) `test.jsonl` okuma koruması.
  `create_samples_yamala`, `model_yakalayici_kur`, `govde_ozellikleri` H04 ile AST düzeyinde aynı (`scripts/k5_ttc_kontrol_cpu.py`).

## Nasıl koşulur (şef; yalnız aday H04 dondurulduktan ve TTC baseline bittikten sonra)
```
env/.venv/Scripts/python.exe scripts/ayrik_baslat.py k5-ttc-H04          # kademeli; aşama 1→2 kapıları otomatik
env/.venv/Scripts/python.exe .claude/.../beklenti_kontrol.py --kok . --kuyruk k5-ttc-H04 --asama 3   # son aşama elle
env/.venv/Scripts/python.exe scripts/k5_ttc_karar.py --aday H04 --md sonuclar/karar-K5-ttc.md
```
Satır biçimi (K4 H04 satırından yalnız betik yolu ve `--set` farklı):
```
env/.venv/Scripts/python.exe varyantlar/K5_H04_ttc/varyant_kos.py --secim kmeans --yontem setfit \
  --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set ttc3600 --k <k> --max-len 256 --seed <s> --out {RUN_DIR}/metrics.json
```
Kuyruk/beklenti üreticisi: `scripts/k5_ttc_kuyruk_olustur.py --aday H04` → `kuyruk/k5-ttc-H04.jsonl` (27 satır) + `.beklenti.json`.
Seçim yeniden üretimi: `scripts/k5_ttc_secim_dogrula.py` (bağımsız kod yolu) → `sonuclar/k5_ttc_secim_dogrulama.json`.
