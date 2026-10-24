# K5S_H06a_test — E2: H06a keşifsel test kipi (kart `hipotezler/H06a-K5S.md`, sha aa191464…)

**Ebeveynden fark (tek cümle):** eğitimde hiçbir şey değişmez; H06a'nın dondurulmuş konfigürasyonu (OffE/TSAT: K4 H06a, TTC: K5_H06a_ttc)
test kipinde yeniden eğitilir ve değerlendirmeye `test` bölmesi eklenir. Ana sistem H04 olarak kalır (konu.md TARİHLİ EK 2026-10-22, E2).

## Dosyalar (dondurulmuş H06a / K5_H06a_ttc / H04 dosyaları, `rakip/` ve `scripts/rakip_kos.py` DEĞİŞTİRİLMEDİ)
- `varyant_kos_offe_tsat.py`: `H06a_emrecan_emsec/varyant_kos.py`'yi modül olarak yükleyip çağırır. Test ve D1 bit-bit denetimi
  `rakip_kos.py --k5-test --val-referans <K4 H06a koşumu>` içinde yapılır; fark varsa rc=98 döner ve test değerlendirilmez.
  Eğitimden önce D2 (seçim sha = K4 secim_sha256), test kilidi, kısaltma yok ve D5 denetlenir. Koşum sonrasında `val_bitbit`,
  `secim_sha_K4_ayni`, `n_test`, `n_test_beklenen_ayni` ve `metrics_test_var` alanları yazılır.
- `varyant_kos_ttc.py`: `K5_H06a_ttc/varyant_kos.py`'yi modül olarak yükleyip çağırır (`--k5s-test` ister).
  - H06a TTC val koşumu yoktur, bu yüzden rakip_kos'un `--k5-test` yolu kullanılamaz. Test değerlendirmesi kancayla yapılır:
    köprü `karisiklik.json`'ı yazdığı anda rakip_kos test bloğunun aynısı çalışır.
  - Bu yolu D3 kontrol satırı sınar: `--secim ilk_k` ve mmpnet ile K3 baseline val'i, K5 baseline test tahmin vektörü,
    olasılıkları ve metrikleri bit-bit üretilmelidir. Karşılaştırmayı betik `==` ile yapar.
- `k5s_ortak.py`: test kilidi, kısaltma, D5 bütçesi (E2 kümülatif > 7.5 sa ise yeni koşum başlamaz) ve metrics alan yazımı.
- `d2_ttc_secim_kontrol.py` → `d2_ttc_secim.json`: D2 (TTC), `teshis_h06a_secim.py` T2 yöntemiyle bağımsız yeniden seçim yapar.
  Sonuç **25/25 birebir**, sha=_ozet 25/25, val/val_fewshot kesişimi 0 (2026-10-22 16:44, GEÇTİ). TTC sarmalayıcısı eğitimden önce
  bu dosyayı ve _ozet.json sha'sını denetler.
- Kuyruk/beklenti üreticisi: `scripts/k5s_h06a_kuyruk_olustur.py yaz|kontrol` (`k5_test_kuyruk_olustur.py` değiştirilmeden içe aktarılır).

## Kuyruklar (yazıldı, BAŞLATILMADI; sıra kartla aynı: önce OffE+TSAT, sonra TTC)
| kuyruk | satır | aşama 1 / 2 / 3 | tahmini süre |
|---|---|---|---|
| `k5s-test-H06a-offe-tsat` | 50 | 1 (offe k2 s0) / 3 / 46 | ≈ 1.31 sa |
| `k5s-test-H06a-ttc` | 26 | 1 (D3 kontrol) / 3 (k2 s0, k2 s1, k8 s1) / 22 | ≈ 6.1 sa |

Süreler aynı (set, k, seed) H04 test koşumlarının duvar süresinden alındı. Varyant adı `test_<K4/K5 adı>` (H04 test adlandırmasıyla aynı;
öneki çıkarınca kartın istediği ad tam eşleşir). Kontrol satırının adı `kontrol_K5S_H06a_ilkk_mmpnet_ttc_k2`.

## Şef komutları (WS kökü)
```
env/.venv/Scripts/python.exe scripts/ayrik_baslat.py k5s-test-H06a-offe-tsat --ilk-hatada-dur
env/.venv/Scripts/python.exe ../../orkestra/beklenti_kontrol.py --kok . --kuyruk k5s-test-H06a-offe-tsat --asama 3
env/.venv/Scripts/python.exe scripts/ayrik_baslat.py k5s-test-H06a-ttc --ilk-hatada-dur
env/.venv/Scripts/python.exe ../../orkestra/beklenti_kontrol.py --kok . --kuyruk k5s-test-H06a-ttc --asama 3
```
`ayrik_baslat.py`, `kuyruk.py kos <ad> --kademeli --ilk-hatada-dur` komutunu ayrık süreç olarak başlatır. İzleme kanalları:
`kuyruk.py --kok . bekle <ad>` (arka plan Bash) ve `kuyruk.py --kok . izle <ad>` (Monitor).

## Duman (2026-10-22, foreground, kuyruk dışı)
- `20261022-164921_duman_K5S_H06a_offe_k2_s0`: rc=1. Köprü düzeyinde bit-bit tuttu (rakip_kos rc=0). Düşüşün nedeni sarmalayıcıdaki
  bir bilgi alanının adının `test_` önekiyle başlamasıydı; metrics.json koruması bunu reddetti. Alan adı düzeltildi.
- `20261022-165130_duman_K5S_H06a_offe_k2_s0`: rc=0. val/valfs makro-F1 ve doğruluk değerleri K4 `20261002-021727_H06a_…_offe_k2_s0`
  koşumuyla Python `==` eşit (4/4). secim_sha256 aynı, `val_bitbit`=1, `k5_test_RED.json` yok. Test değeri okunmadı.
