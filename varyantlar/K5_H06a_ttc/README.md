# K5_H06a_ttc — K5 TTC val doğrulaması, aday (b) H06a (`H06a_setfit_emrecan_emsec`)

**Ön-kayıt:** konu.md "ÖN-KAYIT — Eleme Protokolü" madde 3. TTC `val` (= val_fewshot, 340 belge) üzerinde k ∈ {2,4,8,16,32} × 5 seed, **bir kez**.
Karşılaştırma `baseline_setfit_mmpnet_ttc_k*` (aynı k, seed). Karar `scripts/k5_ttc_karar.py --aday H06a`. **Yalnız kullanıcı H06a'yı
dondurursa koşulur** (madde 3: tek aday; H04 için eşdeğeri `varyantlar/K5_H04_ttc/`). Not (tahlil-tur3-H06a §4b): H06a seçilecekse
"TUT-eşdeğeri" tarihli eki TTC baseline çıktıları okunmadan yazılmalıdır.

**H06a'dan fark (tek cümle):** konfigürasyon aynı (gövde emrecan@7e10e2fb, k-means seçimi emrecan@7e10e2fb uzayında, havuz 10·k,
KMeans(k, n_init=10, random_state=seed), num_iterations 20, gövde lr 2e-5, batch 16, max_len 256, LR başlık, donuk sözcük gömmesi, grad ckpt);
yalnız set TTC-3600'dür ve seçim dosyaları TTC train havuzundan aynı kodla üretilmiştir.

## Dosyalar
- `sec_ttc.py` — seçim (CPU, 2 iş parçacığı). `H06a_emrecan_emsec/sec_emrecan.py`'yi (ve onun içe aktardığı H02 `sec.py`'yi) **değiştirmeden**
  içe aktarır, `cmd_gomme`/`cmd_sec`'i aynen çağırır; yalnız `h02sec.SETLER={"ttc3600":"ttc"}`, `sec_emrecan.CACHE/KSHOT` bu klasöre ve
  `h02sec.KSHOT` → `varyantlar/K5_H04_ttc/kshot` (YALNIZ BİLGİ alanı `h02_ids`/`ortak_H02`: TTC'de mmpnet-uzayı seçimiyle örtüşme; seçimi
  etkilemez) yönlendirilir. Çıktı: `cache/ttc3600_emrecan7e10e2fb_L256.{npz,meta.json}` (2720 belge, yalnız train), `kshot/` (25 + `_ozet.json`).
- `varyant_kos.py` — köprü sarmalayıcısı, `H06a_emrecan_emsec/varyant_kos.py`'nin türevi (`_ortak/t3_ortak.py`'nin aynı fonksiyonları).
  H06a'dan farkları (konfigürasyon değil): (1) yalnız `--set ttc3600`; (2) seçim dosyaları bu klasörden (sha256 = `_ozet.json`, gömme
  emrecan@7e10e2fb — H06a ile aynı denetim); (3) kök baseline `baseline_setfit_mmpnet_ttc_k<k>_s<seed>` eğitimden önce bulunur; H02/H04
  koşum karşılaştırmaları yok (TTC'de koşulmadılar); (4) kontrol kipi `--secim ilk_k` gövde mmpnet ile → kök baseline'ı bit-bit
  (`metrik_ayni_EB`; H06a'nın `--kshot-dizin H02` kontrolünün TTC karşılığı yok); (5) `test.jsonl` okuma koruması.

## Nasıl koşulur (şef; yalnız aday H06a dondurulduktan ve TTC baseline bittikten sonra)
```
env/.venv/Scripts/python.exe scripts/ayrik_baslat.py k5-ttc-H06a
env/.venv/Scripts/python.exe .claude/.../beklenti_kontrol.py --kok . --kuyruk k5-ttc-H06a --asama 3
env/.venv/Scripts/python.exe scripts/k5_ttc_karar.py --aday H06a --md sonuclar/karar-K5-ttc.md
```
Satır biçimi (K4 H06a satırından yalnız betik yolu ve `--set` farklı):
```
env/.venv/Scripts/python.exe varyantlar/K5_H06a_ttc/varyant_kos.py --yontem setfit \
  --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set ttc3600 --k <k> --max-len 256 --seed <s> --out {RUN_DIR}/metrics.json
```
Kuyruk/beklenti üreticisi: `scripts/k5_ttc_kuyruk_olustur.py --aday H06a` → `kuyruk/k5-ttc-H06a.jsonl` (27 satır) + `.beklenti.json`.
