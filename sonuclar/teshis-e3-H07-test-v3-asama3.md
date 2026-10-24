# Teşhis — e3-H07-test-v3 aşama 3 beklenti İHLAL'i (2026-10-24 05:45, şef)

**Belirti:** `beklenti-e3-H07-test-v3-asama3.md` 6 İHLAL: H01 OffE k4/k16/k32, TSAT k4/k16/k32 hücre ortalaması ≠ K4 H01 val referans ortalaması (kart M5 "bit-bit" aralığı, 5 seed ortalaması).

**Neden:** Kuyruk bölünmesi. e3-H07-test 06:00 kapanışında 59/162'de yarıda kaldı; kalan 103 satır v2→v3'e taşındı. v3'te bu H01 hücrelerinin yalnız bir kısmı (seed 2–4, birkaçında seed 1–4) var; kapı kısmi-seed ortalamasını 5 seed'lik referans ortalamasıyla karşılaştırıyor. Kart M8'de kayıtlı bilinen artefakt (H01/H02/H06a arıza kayıtları); kod/veri hatası DEĞİL.

**Doğrudan denetim (koşum bazında, Python `==`):** 2026-10-22…24 tarihli tüm `test_H01*`/`test_H07*` OffE+TSAT koşumları için `metrics.json` valfs_macro_f1 ve val_macro_f1 = `metrics_test.json["val_referans"]` koşumunun değerleri → **162/162 eşit**, `val_bitbit=1` 162/162. 2 klasör metrics_test.json'sız = rc=96 yetim (06:09 ve 18:22 kapanışları; leaderboard dışı). TTC (45 + M4 kontrol satırı) A4 gereği val'i kendisi üretir, referans eşitliği yoktur.

**Karar:** M5 karşılandı; İHLAL artefakt olarak kapatıldı, test değerleri geçerli. Eşik değiştirilmedi.
