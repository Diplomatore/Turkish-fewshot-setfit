# Ön-kayıt — tur-3 (H05a, H06a) için eğitim-öncesi geometri vekili öngörüsü

*deney-tahlilci · 2026-10-02 · şef kararı (tahlil-tur2 §6 madde 2). **Bu bir analiz öngörüsüdür, kart karar kuralı DEĞİLDİR.** H05a ve H06a'nın
TUT/ÖLDÜR kuralları kartlarda olduğu gibi kalır. Bu dosya kart, karar ve beklenti dosyalarının hiçbirini değiştirmez.*

**Görülme beyanı (yazım anında):** `runs/` altındaki hiçbir H05a/H06a koşumunun içeriği (metrics, preds, log) okunmadı. Tur-2 tahlili sırasında
dizin listesinde yalnız dört H05a dizin adı görüldü. H06a koşumu yok. Test ve TTC okunmadı. Kullanılan girdiler: train metni, seçim dosyaları
(`varyantlar/H02_kmeans/kshot/`, `varyantlar/H06a_emrecan_emsec/kshot/`), ön-eğitimli gömmeler ve H04'ün tur-2 sonuçları (`sonuclar/tur2_offe_kucukk.csv`).

## 1. Vekil tanımı (tur-2 ile birebir)

Bir koşumun k-shot örnekleri, kolun **kendi gövdesinin ön-eğitimli (SetFit öncesi), L2-normalize gömme uzayında** alınır. Sınıf merkezleri
(ortalama, sonra normalize) hesaplanır. OffE train havuzu önbelleğindeki 2,981 metin (5 seed × k=32 havuz birleşimi, yalnız train) en yakın
merkeze atanır. **Vekil = havuzda OFF'a atanan pay.** Kod: `scripts/analiz_tur2.py` → `geometri()`, tur-3 için `scripts/vekil_tur3.py`
(aynı formül). Tanım denetimi: H04 vekili tur-2 değerlerini 50/50 yeniden üretti (en büyük fark 5e-6).

| Kol | k-shot | Gömme uzayı |
|---|---|---|
| H04 (referans) | H02 dosyaları | emrecan@7e10e2fb (önbellek `varyantlar/H06a_emrecan_emsec/cache/`) |
| **H05a** | H02 dosyaları (= H04) | **multilingual-e5-base@d1287505**, `"query: "` öneki, Transformer → mean Pooling → Normalize, max_seq_length 256. CPU'da 2 thread ile hesaplandı (4 dk 52 sn). Önbellek tahlilcinin scratch dizininde, WS dışında |
| **H06a** | `varyantlar/H06a_emrecan_emsec/kshot/` | emrecan@7e10e2fb (aynı önbellek) |

## 2. Kalibrasyon (yalnız tur-2'den; bu dosyadan önce `tahlil-tur2.md` §4c'de yazıldı)

- OffE k=2'de dört kol birlikte (EB, H01, H02, H04; n=20): vekil ile gözlenen valfs tahmin-OFF arasında Spearman ρ = 0.82. k≤4'te ρ = 0.64.
- OffE k=2'deki dört çöküşün dördünde de vekil **> 0.68** idi. Vekili > 0.68 olan 8 koşumun 4'ü çöktü (taban oranı %50). Vekili ≤ 0.68
  olan 12 koşumun hiçbiri çökmedi. k=4'te hiç çöküş yok (vekil en çok 0.715).
- Çöküş tanımı (`analiz_tur1`): valfs tahminlerinin > %90'ı tek sınıfta.
- **e5 için kalibrasyon yok:** e5 uzayı tur-2'nin dört kolunda yoktu. 0.68 eşiğinin bu uzaya taşınıp taşınmadığı bilinmiyor. H05a öngörüleri
  bu yüzden H06a'nınkinden zayıf dayanaklıdır.

## 3. Koşum bazında vekil (OffE; `sonuclar/onkayit-vekil-tur3.csv`)

| k | seed | H04 vekil | H04 valfs tahmin-OFF (gözlenen) | H04 çöküş | **H05a vekil** | Δ vs H04 | **H06a vekil** | Δ vs H04 | H06a∩H02 ortak id |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 0.628 | 0.540 | 0 | 0.520 | −0.108 | 0.504 | −0.124 | 1/4 |
| 2 | 1 | 0.581 | 0.530 | 0 | 0.561 | −0.020 | 0.562 | −0.019 | 1/4 |
| 2 | 2 | 0.846 | 0.965 | **1** | **0.735** | −0.111 | 0.567 | −0.279 | 0/4 |
| 2 | 3 | 0.713 | 0.925 | **1** | 0.504 | −0.209 | **0.713** | 0.000 | 1/4 |
| 2 | 4 | 0.688 | 0.795 | 0 | 0.603 | −0.085 | 0.601 | −0.087 | 1/4 |
| 4 | 0 | 0.637 | 0.305 | 0 | 0.414 | −0.223 | 0.250 | −0.387 | 0/8 |
| 4 | 1 | 0.672 | 0.645 | 0 | 0.590 | −0.082 | 0.694 | +0.022 | 0/8 |
| 4 | 2 | 0.544 | 0.260 | 0 | 0.637 | +0.093 | **0.873** | +0.329 | 0/8 |
| 4 | 3 | 0.656 | 0.630 | 0 | 0.496 | −0.160 | 0.705 | +0.049 | 2/8 |
| 4 | 4 | 0.715 | 0.855 | 0 | 0.655 | −0.060 | 0.727 | +0.012 | 2/8 |
| 8 | 0–4 | 0.604 / 0.618 / 0.522 / 0.363 / 0.526 | 0.410 / 0.360 / 0.580 / 0.380 / 0.485 | 0 | 0.482 / 0.380 / 0.485 / 0.535 / 0.535 | — | 0.458 / 0.560 / 0.651 / 0.486 / 0.635 | — | — |
| 16, 32 | | 0.42–0.64 | | 0 | 0.43–0.56 | — | 0.46–0.55 | — | — |

Hücre ortalaması, OffE k=2: H04 0.691 · **H05a 0.585** · **H06a 0.589**. OffE k=4: H04 0.645 · H05a 0.558 · H06a 0.650.

## 4. Öngörü kuralları (sabit, sonuçtan önce)

**K1 — çöküş riski (OffE k=2; birincil).** Vekili > 0.68 olan koşum "riskli" sayılır. Vekili ≤ 0.68 olan koşumda çöküş öngörülmez.
Öngörülen çöküş sayısı aralığı [0, riskli sayısı], nokta tahmini ≈ 0.5 × riskli sayısı.
*Yanlışlama:* vekili ≤ 0.68 olan bir koşumun çökmesi.

**K2 — tahmin-OFF yönü, H04'e göre (OffE k=2 birincil, k=4 ikincil).** Aynı seed'de |Δvekil| ≥ 0.05 ise
işaret(valfs tahmin-OFF_yeni − valfs tahmin-OFF_H04) = işaret(Δvekil) olmalı. |Δvekil| < 0.05 ise "belirsiz", puanlanmaz.
Hücre düzeyinde: işaret(hücre ort. tahmin-OFF_yeni − H04 hücre ort.) = işaret(hücre ort. Δvekil).
*Tuttu ölçütü:* karar verilen seed'lerin ≥ %75'inde işaret doğru **ve** hücre yönü doğru.

## 5. Öngörüler

| Kol | OffE k=2 riskli koşum (vekil > 0.68) | **K1: öngörülen çöküş** | **K2 seed yönü (k=2)** | K2 hücre yönü (k=2; H04 0.751) | K2 ikincil (k=4) |
|---|---|---|---|---|---|
| **H05a** | yalnız s2 (0.735) | **0–1 çöküş, yalnız s2'de olabilir.** s0, s1, s3, s4'te çöküş K1'i yanlışlar. H04'ün s3 çöküşü yinelenmez (vekil 0.713 → 0.504) | s0 ↓, s2 ↓, s3 ↓, s4 ↓ (s1 belirsiz) — 4/4 tahmin-OFF H04'ten **düşük** | **↓** (hücre ort. tahmin-OFF < 0.751) | s0 ↓, s1 ↓, s2 **↑**, s3 ↓, s4 ↓; hücre ↓ |
| **H06a** | yalnız s3 (0.713) | **0–1 çöküş, yalnız s3'te olabilir.** s0, s1, s2, s4'te çöküş K1'i yanlışlar. H04'ün s2 çöküşü yinelenmez (vekil 0.846 → 0.567) | s0 ↓, s2 ↓, s4 ↓ (s1, s3 belirsiz) — 3/3 **düşük** | **↓** | s0 ↓, s2 **↑** (vekil 0.873: OffE k=4 s2'de OFF fazla tahmini riski; kalibrasyon aralığı dışında, tur-2'de k=4 vekili en çok 0.715), s3 ve s1/s4 belirsiz (+0.049 / +0.022 / +0.012); hücre ≈ (Δ +0.005, belirsiz) |

**Ana metriğe çeviri (bilgi; kural değil):** iki kol için de K1, H04'ün OffE k=2 çöküşlerinden en az birinin yinelenmeyeceğini öngörüyor.
Bu doğru çıkarsa tur-3 Δ_ana'sı H04'ün kötü üçlülerinin onarımından pay alacak (tahlil-tur2 §6 madde 1: üst sınır ≈ +1.7 puan, OffE k≤4'teki
5 üçlü). Tur-3 tahlili Δ'yı bu üçlüler dahil ve hariç birlikte raporlar.

## 6. Sınırlılıklar

- Eşik (0.68) ve %50 taban oranı post-hoc ve küçük örnekten (n=20, 4 çöküş). Bu ön-kayıt, eşiği **ilk kez bağımsız veride** sınar.
- e5 uzayında kalibrasyon yok (§2). H06a'nın k=4 s2 vekili (0.873) kalibrasyon aralığının dışında.
- Vekil k-shot başlangıç geometrisini ölçer. 10 adımlık kontrastif ince ayarın (k=2) etkisini içermez. ρ = 0.82 ile çöküşün tamamını değil,
  bir kısmını açıklar.
- Değerlendirme, tur-3 tahlilinde valfs `tahmin_OFF` ve `cokme` alanlarıyla (`analiz_tur1`/`analiz_tur2` tanımları) yapılır. Bu dosya
  sonradan değiştirilmez; düzeltme gerekirse yeni bir dosya açılır.
