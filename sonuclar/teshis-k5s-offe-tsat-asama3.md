# Teşhis — k5s-test-H06a-offe-tsat aşama-3 kapısı İHLAL (2026-10-22 19:10)
- İhlaller: (1) mekanik — 20261022-182743_test_H06a…offe_k16_s4 rc=98 (yabancı GPU işi, bkz. orkestrasyon_durumu); (2) 4 "aralik" ihlali (offe/tsat k16, k32).
- Neden (2): kapı yalnız kuyruğun kendi koşumlarını okur; s4 satırları `k5s-test-H06a-offe-tsat-v2` kuyruğunda koşuldu → ana kuyrukta bu hücreler 4 seed ortalaması, beklenti 5 seed ortalaması. Kapı yapısı artefaktı.
- Doğrudan denetim (şef betiği): 50/50 test koşumu, K4 H06a val koşumlarının valfs_macro_f1, val_macro_f1, valfs_accuracy, val_accuracy değerlerini Python `==` ile üretti (tsat k2 s0'da glob eski kısaltılmış duman koşumunu da yakaladı; asıl referans 20261002-021815 ile eşit). k5_test_RED.json: 0. v2 kapısı: 4/4 GEÇTİ.
- Karar: E2 OffE+TSAT test koşumları GEÇERLİ; rc=98 koşumu analize girmez. Test metrikleri bu teşhiste OKUNMADI.
