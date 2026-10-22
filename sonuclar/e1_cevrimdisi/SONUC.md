# E1 — Çevrimdışı duman testi (konu.md TARİHLİ EK 2026-10-22) — GEÇTİ

- Tarih: 2026-10-22. Koşum: H04, OffensEval-TR, k=2, seed 0, tam (kısaltılmamış) val koşumu.
- Sarmalayıcı: `scripts/e1_cevrimdisi_kos.py` — HF_HUB_OFFLINE/TRANSFORMERS_OFFLINE/HF_DATASETS_OFFLINE=1 ve yerel adres dışındaki her
  socket.connect / getaddrinfo çağrısı engellenip kaydedildi.
- Sonuç: rc=0; **ağ denemesi 0** (`ag_denetimi.json`); valfs_macro_f1 = 0.5192307692307692 — referans koşum
  `runs/20261001-232945_H04_setfit_emrecan_h02sec_offe_k2_s0` ile **bit-bit aynı**.
- Donanım: GTX 1650 4 GB; GPU tepe bellek 1745 MB (rezerv 1920 MB); toplam süre 54,5 sn (süreç 92 sn, model yükleme dahil).
- Makaleye izinli iddia: "Modeller bir kez indirildikten sonra yöntem ağ erişimi olmadan çalışır; eğitim ve çıkarım sırasında
  hiçbir dış servise bağlantı kurulmaz (soket düzeyinde doğrulandı)." İzinsiz: kurumsal güvenlik sertifikası / tam hava boşluklu ağ testi.
