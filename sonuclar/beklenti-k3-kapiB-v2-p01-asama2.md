# Beklenti Kapısı — kuyruk `k3-kapiB-v2-p01` aşama 2 → **GEÇTİ**
*2026-10-01 14:31* · metrik `val_macro_f1` (max) · beklenti: `k3-kapiB-v2-p01.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| kapiB_onucus_1ep | 2 | 0.8178 | 0.8156, 0.82 | 832.5 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | kapiB_onucus_1ep: seed'ler farklı |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | aralik | kapiB_onucus_1ep: ort 0.8178 ∈ [0.7, 0.843] (literatür [0.814,0.823] (Mukayese Tab.8 BERTurk 0.823; Zampieri 2020 Tab.11 KUISAIL 0.8141), tolerans 0.01, SARI üst 0.843 = sızıntı eşiği. Alt sınır tek epoch için 0.70'e gevşetildi (gerekçe: tam tarif en iyi epoch'u 15 epoch içinden seçer; BERT ince ayarında 1. epoch sonunda tipik olarak son skorun ≥%90'ı; çoğunluk baseline'ı 0.4435'in belirgin üstü şartı)) |
| 🟢 OK | ikincil_aralik | kapiB_onucus_1ep/s0 valfs_macro_f1=0.8002 ∈ [0.5,1.0] |
| 🟢 OK | ikincil_aralik | kapiB_onucus_1ep/s1 valfs_macro_f1=0.7947 ∈ [0.5,1.0] |
| 🟢 OK | ikincil_aralik | kapiB_onucus_1ep/s0 egitim_sure_sn=742.6 ∈ [1,2400] |
| 🟢 OK | ikincil_aralik | kapiB_onucus_1ep/s1 egitim_sure_sn=829.9 ∈ [1,2400] |
| 🟢 OK | ikincil_aralik | kapiB_onucus_1ep/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kapiB_onucus_1ep/s1 gpu_tasma=0 ∈ [0,0] |
