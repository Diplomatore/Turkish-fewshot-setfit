# Beklenti Kapısı — kuyruk `k3-kapiB-p01` aşama 2 → **İHLAL — BÜYÜK KOŞUMA GEÇİLMEZ**
*2026-10-01 05:33* · metrik `val_macro_f1` (max) · beklenti: `k3-kapiB-p01.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| kapiB_onucus_1ep | 1 | 0.8102 | 0.8102 | 831.5 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🔴 İHLAL | mekanik | 1 koşum rc≠0: 20261001-051732_kapiB_onucus_1ep_s0(rc=1) |
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟡 UYARI | min_kosum | 1 başarılı koşum (en az 2) |
| 🟢 OK | aralik | kapiB_onucus_1ep: ort 0.8102 ∈ [0.7, 0.843] (literatür [0.814,0.823] (Mukayese Tab.8 BERTurk 0.823; Zampieri 2020 Tab.11 KUISAIL 0.8141), tolerans 0.01, SARI üst 0.843 = sızıntı eşiği. Alt sınır tek epoch için 0.70'e gevşetildi (gerekçe: tam tarif en iyi epoch'u 15 epoch içinden seçer; BERT ince ayarında 1. epoch sonunda tipik olarak son skorun ≥%90'ı; çoğunluk baseline'ı 0.4435'in belirgin üstü şartı)) |
| 🟢 OK | ikincil_aralik | kapiB_onucus_1ep/s1 valfs_macro_f1=0.7845 ∈ [0.5,1.0] |
| 🟢 OK | ikincil_aralik | kapiB_onucus_1ep/s1 egitim_sure_sn=788.5 ∈ [1,2400] |
| 🟢 OK | ikincil_aralik | kapiB_onucus_1ep/s1 gpu_tasma=0 ∈ [0,0] |

## Yapılacak
1. Koşum kuyruğu durdu; sıradaki aşama başlatılmadı.
2. Her İHLAL için hata hipotezi kur (beklenti-ihlali.md): kurulum/veri yolu/seed/metrik hesabı.
3. Düzeltme sonra duman aşamasından yeniden; aynı kuyruk adı tekrar koşulmaz (`<ad>-v2`).
4. Beklenti yanlışsa: kaynağıyla düzelt (eşiği sonucu geçirmek için gevşetme yasak).
