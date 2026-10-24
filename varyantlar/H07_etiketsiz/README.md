# H07_etiketsiz — kart `hipotezler/H07.md` (E3, K5 sonrası keşifsel; sha256 167f9a5f…)

**Ebeveynden (H01_setfit_emrecan) fark (tek cümle):** eğitim örnekleri `create_samples(df_train,k,seed)` (sınıf-tabakalı rastgele) yerine
sınıf etiketi hiç okunmadan, seed'in etiketsiz tek-biçimli 10·k·C havuzunda emrecan@7e10e2fb ön-eğitimli gömmeleri üzerinde global
`KMeans(k·C, n_init=10, random_state=seed)` + merkeze en yakın üye ile seçilir; yalnız bu k·C örnek etiketlenir, eksik sınıflar P0 ile
ele alınır; gövde/eğitim/başlık/değerlendirme H01 ile aynı.

Kollar: `h07` (ana; `H07_setfit_emrecan_etksiz_<set>_k<k>`), `r` (kontrol: havuzun ilk k·C'si = `df_train.sample(n=k·C, random_state=seed)`;
`H07R_setfit_emrecan_etkrast_*`), `h07t` (P1 tamamlama, yalnız tetiklenen üçlüler; `H07T_setfit_emrecan_etksiz_tamam_*`).
Test kipi koşumları `test_<varyant>` adını alır (K5 deseni; K4 karar betiğinin tam ad eşleşmesiyle çakışmaz). H01 test koşumları
`test_H01_setfit_emrecan_<set>_k<k>` = H01 val kuyruk satırının birebir komutu + `--k5-test --val-referans <H01 val>/metrics.json`
(yeni kod yok; H01 sarmalayıcısı → rakip_kos 0f7b5bee test kipi).

## Dosyalar
- `sec_etiketsiz.py` — `gomme` (H06a `sec_emrecan.cmd_gomme` aynen çağrılır; var olan önbellekler salt-okunur kopyalanır), `sec` (yalnız
  `id,text` okur → `kshot/<set>_k<k>_s<seed>_{h07,r}.json`, 150 dosya), `etiketle` (TEK etiket okuma noktası → `_h07t.json` 75 dosya,
  `kshot/_ozet.json` sha256 + bileşim, `sonuclar/h07_bilesim.md`). Global k-means için H02 `sec.kmeans_sec` DEĞİŞTİRİLMEDEN çağrılır.
- `kontrol_cpu.py <geçici>` — A0: M1 etiket-körlük, M2 bağımsız kod yolu + önbellek doğruluğu, M3 bütünlük, SetFit 1.2 tek-örnekli sınıf
  ön-denetimi → `kshot/_kontrol.json` (sarmalayıcı M1–M3 geçmeden koşum başlatmaz).
- `varyant_kos.py` — köprü sarmalayıcısı (`--kol`, `--secim etiketsiz|tabakali`, `--test-kipi`, `--val-referans auto|yol`, `--ref-val`, `--ref-test`).
- `kuyruk_yaz.py` — `e3-H07-val`, `e3-H07-test`, `e3-H07-ttc` beklenti dosyaları (önce) + satırlar (`kuyruk.py ekle`).

## Uygulama yorumları (kartın açık bıraktığı noktalar)
1. **Gömme önbelleği CPU'da** (H06a/K5_H06a_ttc önbellekleriyle aynı cihaz ve kod; kart "GPU'da dakikalar" diyordu): karışık CPU/GPU gömme
   seçimi tutarsızlaştırırdı ve GPU başka yürütücüyle paylaşımlı. Havuz birleşimi OffE 3,085 (323 eski + 2,762 yeni), TSAT 3,222 (2,143 + 1,079),
   TTC 2,717 (2,710 + 7); `cache/*.kaynak.json`. Süre ≈ 2 dk.
2. **P0 sütun genişletmesi:** SetFit 1.2 `predict_proba` sütunları `model_head.classes_` sırasındadır; köprü `argmax`'ı doğrudan sınıf numarası
   sayar → eksik sınıf varken (TSAT/TTC) tahminler yanlış sınıfa kayardı (ön-denetim (d)). Sarmalayıcı sütunları 0..C-1'e genişletir, gözlenmeyen
   sınıf 0 olasılık alır (kartın "gözlenmeyen sınıf hiç tahmin edilmez" tanımı). Tam sınıf kümesinde çıktıya dokunmaz → bit-bit.
   `p0_sutun_genisletme` alanı çağrı sayısını yazar.
3. **Sabit tahminci** (`egitilemedi=1`): rakip_kos'un SetFit dalıyla aynı metrics/preds/karisiklik şeması; olasılık = tek-sıcak; model yalnız
   `param_sayisi`/gövde alanları için yüklenir. `egitim_sure_sn = 0`, `n_cift = 0`.
4. **Test kipi** köprünün `--k5-test`'i yerine sarmalayıcıda: köprü val kipinde koşar (test.jsonl okuması engelli), sonra val/valfs makro-F1 +
   doğruluk + tahmin vektörü referansla `==`; eşitse aynı model nesnesiyle test → `metrics_test.json`/`preds_test.jsonl` (köprünün biçimi).
   Neden: (a) sabit tahminci köprüyü çağırmaz, (b) TTC'de val referansı yok (kart D5-A4, val aynı koşumdan) — köprünün `--k5-test`'i referans zorunlu tutar.
5. **H07T eğitim sırası** = havuz sırası (H07 ile aynı kural); `ek_etiket` = e; havuz biterse P0 (A0'da 0 üçlü).
6. **`kshot_ayni_H01`**: TTC'de H01 yok → `kshot_ayni_kok` (kök mmpnet seçimi).

## A0 sonuçları (2026-10-22) — ayrıntı `kshot/_kontrol.json`, bileşim `sonuclar/h07_bilesim.md`
Zaman sırası (M1 ön-kayıt): kart mtime 16:31:24 < ilk seçim dosyası (≈16:48) < ilk H07 koşumu (16:55, kontrol).
- **M1 etiket-körlük:** permüte (default_rng(0); OffE 8,876 / TSAT 2,989 / TTC 2,262 etiket değişti) ve sabit (tümü 0) etiketli veri kökleriyle
  `sec` ayrı süreçte → **150/150** (75 h07 + 75 r) bayt düzeyinde aynı. Ayrıca düzenleme sonrası yeniden üretim 150/150 aynı.
- **M2 bağımsız yol** (teshis_h06a_secim.py formülü): h07 **75/75**, r 75/75, P1 sırası 75/75, H07T 75/75; önbellek doğruluğu (transformers +
  elle mean pooling) kosinüs min 0.9999998; eski önbellekten kopyalanan 323/2,143/2,710 vektör bit-bit.
  Not: ilk deneme mesafeyi `np.linalg.norm(...)**2` ile hesapladı → 72/75 (`kshot/_kontrol_deneme1_M2norm.json`); 3 farkın hepsi **2 üyeli
  kümelerde** (merkez = iki üyenin orta noktası → geometrik eşitlik, fark ≤ 5.6e-17). 75 seçimde toplam 75 adet 2 üyeli küme var; bunların
  **11'inde** `kmeans_sec`'in argmin'i (kayan nokta yuvarlaması) havuzda ikinci sıradaki üyeyi seçiyor — kartın "eşitlikte havuz sırası"
  kuralı yalnız kayan noktada tam eşitlikte devreye giriyor (H02/H06a ile aynı davranış; kod kart gereği değiştirilmedi).
- **M3 bütünlük:** 225/225 dosya ⊂ havuz ⊂ train, yinelenen 0, val/val_fewshot/test kesişimi 0, sayı = k·C (+e), sha = `_ozet.json`.
- **Ön-denetim (SetFit 1.2):** tek-örnekli sınıf (OffE k2 s1 H07 [3,1]) → hata yok, çift sayısı 2·R·N = 160 (poz 69/11, neg 80; poz çiftlerin 46'sı
  öz-çift (x,x) — `combinations_with_replacement`); 3 sınıf [1,5,6] → 480 = 2·R·N; tek sınıf → `IndexError` (çift üretimi) ve LR `ValueError`
  (P0'ın SetFit'i çağırmama gerekçesi); LR eksik sınıfta `predict_proba` 2 sütun → köprü argmax'ı yanlış sınıfa kayardı → genişletme gerekli;
  uçtan uca CPU Trainer (2 adım) tek-örnekli sınıfla hatasız. **Kütüphane hatası yok → H07b gerekmiyor.**
- **Bileşim** (`sonuclar/h07_bilesim.md`): egitilemedi H07 2 (offe k2 s0, k8 s1), R 4 (offe k2 s1–2, k4 s1–2); eksik sınıflı (≥2 sınıf) TSAT
  H07 4, R 2; TTC eksik 0. H07T tetik **17** (OffE 6, TSAT 6, TTC 5 — hepsi k ≤ 8), e ortancası 6 (1–21), havuz bitişi 0.
  `kshot_ayni_H01 = 0`: k ≥ 4 OffE/TSAT H07 40/40.

## A1
Foreground deneme (`kuyruk e3-H07-a1`): `20261022-165541_kontrol_H07_tabakali_offe_k8_s0` **rc=98 (5 dk zaman sınırı, metrik yok)** — eğitim
9/40 adımda durdu; aynı anda E2'nin `k5s-test-H06a-offe-tsat` kuyruğu GPU'yu kullanıyordu (sonradan görüldü). Damga duruyor, leaderboard'a girmez.
GPU E2'de kaldığından A1 satırları kuyruklara **aşama 1** olarak kondu (H06a/K5 deseni): `e3-H07-val` aşama 1 = duman H07 TSAT k2 s0 (P0 sütun
genişletmesi), duman R OffE k2 s1 (sabit tahminci), M4 kontrol OffE k8 s0; `e3-H07-ttc` aşama 1 = M4 TTC kontrolü (+ test_H07/test_R k2 s0).
Aşama-1 kapısı bit-bit bayraklarını (`metrik_ayni_ref`, `metrik4_ayni_ref`, `tahmin_ayni_ref`, `kshot_ayni_ref`, TTC'de `tahmin_testte_ayni_ref`) = 1
otomatik sınar; ihlalde büyük koşum başlamaz. Sabit tahminci + test kipi kod yolu CPU düzeneğinde (test okuması val'e yönlendirilerek) denendi: rc=0.

## Nasıl koşulur (şef)
```
# A2 val (önce)
env/.venv/Scripts/python.exe scripts/ayrik_baslat.py e3-H07-val
#   aşama 3 sonunda: beklenti_kontrol.py --kok . --kuyruk e3-H07-val --asama 3
#   karar: scripts/k4_karar.py --kart H07 --varyant-onek H07_setfit_emrecan_etksiz --ebeveyn-onek H01_setfit_emrecan --incele 0.04 --tavan 0.10 --md sonuclar/karar-H07.md
#   K2:    scripts/k4_karar.py --kart H07-K2 --varyant-onek H07_setfit_emrecan_etksiz --ebeveyn-onek H07R_setfit_emrecan_etkrast --incele 0.07 --tavan 0.15
# A3 test (A2 BİTTİKTEN SONRA; --val-referans auto A2 koşumlarını bulur) — val kararından bağımsız (kart D5)
env/.venv/Scripts/python.exe scripts/ayrik_baslat.py e3-H07-test
# A4 TTC test kipi (A2'ye bağlı değil; GPU sırası şefin)
env/.venv/Scripts/python.exe scripts/ayrik_baslat.py e3-H07-ttc
```
Tek satır örneği: `env/.venv/Scripts/python.exe varyantlar/H07_etiketsiz/varyant_kos.py --kol h07 --yontem setfit --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set tsatweets --k 2 --max-len 256 --seed 0 --out {RUN_DIR}/metrics.json`

## Bütçe (M7) ve kırpma sırası (kart; önceden sabit)
Kümülatif E3 süresi 10 sa'yi aşacaksa sırayla: **(1)** H07T test + TTC koşumları (H07T yalnız val'de kalır), **(2)** R TTC k=8, **(3)** R TTC k=4 →
"koşulmadı" diye raporlanır. H07 TTC ve H01/H07/R OffE+TSAT testi kırpılmaz. > 11 sa → DUR. Kırpılabilir satırlar kuyruk sonunda kırpma
sırasının tersiyle durur (e3-H07-test sonu: H07T; e3-H07-ttc sonu: R k=4, R k=8, H07T). Öngörü `kuyruk/*.beklenti.json` `_butce` alanında.
