# Teşhis — k3-kapiB-p01 aşama 2 İHLAL (2026-10-01 05:33)

**Durum:** Kapı B (BERTurk tam-veri ince ayarı, OffensEval-TR) ön-uçuş aşama kapısı **İHLAL** (rc=2,
`sonuclar/beklenti-k3-kapiB-p01-asama2.md`). Kullanıcı talimatı gereği **duruldu**: k3-kapiB-p02..p04 (tam koşum)
ve k3-baseline-ttc-p01..p10 BAŞLATILMADI. Düzeltme kullanıcı kararını bekliyor.

## Belirti
| koşum | rc | val makro-F1 | GPU rezerv tepe | not |
|---|---|---|---|---|
| `20261001-051613_kapiB_duman_s0` (2k tweet, 1 epoch) | 0 | 0.448 (= hep-NOT tabanı 0.4435) | — | duman; kısaltılmış eğitim çoğunluk sınıfına çöktü — aşama 1 kuralları geçti |
| `20261001-051732_kapiB_onucus_1ep_s0` | **1** | — | **4504 MB ≥ 4096 MB** | adım ~110/893'te (epoch 0.12) bellek bekçisi (`rakip_kos.py:263`) koşumu düşürdü |
| `20261001-051927_kapiB_onucus_1ep_s1` | 0 | **0.8102** (valfs 0.7845) | 3910 MB | literatür [0.814, 0.823] bandının 0.004 altında, 1 epoch için beklenen; gpu_tasma=0 |

Aşama kapısı kuralları: mekanik İHLAL (1 koşum rc≠0) + min_kosum UYARI (1 < 2). `aralik` kuralı **OK** (0.8102 ∈ [0.70, 0.843]).
→ Kod yolu ve tarif doğru görünüyor (seed 1 literatüre çok yakın); sorun yalnız **bellek payı**.

## Kök neden (ölçülmüş)
1. **Bellek payı çok dar.** Aynı ayarla başarılı seed 1'in rezerv tepesi 3910 MB → bekçi eşiğine (4096 − 64 = 4032 MB) yalnız
   ~120 MB pay. Ayar: fp32 (AMP bu GPU'da 3,6× yavaş — rakip/KURULUM.md), mikro-batch 16 × 2 birikim = etkin 32, `DataCollatorWithPadding` (dinamik dolgu).
2. **Dinamik dolgu + uzun kuyruk.** OffensEval train (28.568) BERTurk token uzunluğu: medyan 23, p95 64, p99 80, **en uzun 166**;
   128'i aşan 11 örnek, 256'yı aşan 0 (CPU ölçümü, `dbmdz/bert-base-turkish-cased`). Mikro-batch'e uzun bir tweet düştüğünde
   tüm batch o uzunluğa dolgulanır; aktivasyon belleği uzunlukla doğrusal-üstü büyür. Seed 0'ın karıştırma sırası erken bir adımda
   böyle bir batch üretti (4504 MB); seed 1'inki 1 epoch boyunca üretmedi.
3. **Risk tam koşumda büyür:** tam tarif en çok 15 epoch (tipik 5–6). Epoch başına 1.786 mikro-batch × 5–15 epoch boyunca uzun
   örneklerin bir mikro-batch'e düşmesi neredeyse kesin → mevcut ayarla tam koşumların bir kısmı aynı şekilde düşecek.
4. Ortam dışlandı: koşum sonrası `nvidia-smi` GPU'da başka süreç yok (0 MiB). K3.5 analizi CPU'daydı (`CUDA` kullanmadı).

## Düzeltme seçenekleri (kullanıcı kararı)
| seçenek | değişiklik | protokol etkisi | maliyet |
|---|---|---|---|
| **A (önerilen)** | mikro-batch **8 × 4 birikim** (etkin batch 32 aynı) | matematiksel olarak eşdeğer (BERT'te BatchNorm yok; yalnız dropout RNG akışı değişir); tarif değişmez | adım süresi tahmini +%15–30 (ölçülmedi); bellek tepe kabaca −%40 |
| B | yalnız kapı B'de `max_len` 128 | 28.568 örneğin 11'i (%0,04) kırpılır; Türkçe matristeki 256 eşitliğinden sapma (kapı B ayrı bir replikasyon olduğu için etkisi sınırlı) | hız aynı/daha hızlı |
| C | A + B | ikisinin toplamı | en güvenli |

Her durumda: düzeltme `rakip_kos.py`'de **bayrakla** (varsayılan değişmeden) yapılır, yeni kuyruklar `k3-kapiB-v2-*` adıyla
dumandan yeniden kurulur (aynı kuyruk adı tekrar koşulmaz), beklenti dosyası değiştirilmez (eşik gevşetme yok; ihlal beklenti
yanlışlığından değil bellek arızasından). Ayrıca öneri: **kapı B'den bağımsız olarak TTC kuyruğu** (SetFit ve FT, TTC'de
mikro-batch zaten bellek ölçümüyle ayarlı) kapı B düzeltmesini beklemeden koşabilir — kullanıcı "kapı B geçince TTC" dediği için başlatılmadı.

## Etkilenen koşumlar
`20261001-051732_kapiB_onucus_1ep_s0` (geçersiz; rc=1). Diğerleri geçerli ama kapı kararına girmez (aşama 1–2 kapı koşumu değildir).
