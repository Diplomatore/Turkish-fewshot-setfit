# Beklenti Kapısı — kuyruk `k3-kapiA` aşama 1 → **GEÇTİ**
*2026-10-01 01:58* · metrik `rep_accuracy` (max) · beklenti: `k3-kapiA.beklenti.json` · 1 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| kapiA_duman | 1 | 0.3533 | 0.3533 | 19.1 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | kapiA_duman: ort 0.3533 ∈ [0.2, 1.0] (SST-5 5 sınıf → tek-biçimli şans 1/C=0.20; 10 adımlık ince ayar bile donmuş gövde + LR (arşiv linear-probe SST-5 k=8: 36.7±2.1, setfit final_results) düzeyine yakın olmalı; alt sınır şans düzeyi) |
| 🟢 OK | min_kosum | 1 başarılı koşum (en az 1) |
| 🟢 OK | ikincil_aralik | kapiA_duman/s0 egitim_sure_sn=6.94 ∈ [1,900] |
