# Beklenti Kapısı — kuyruk `k3-kapiB-p01` aşama 1 → **GEÇTİ**
*2026-10-01 05:17* · metrik `val_macro_f1` (max) · beklenti: `k3-kapiB-p01.beklenti.json` · 1 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| kapiB_duman | 1 | 0.4481 | 0.4481 | 73.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | kapiB_duman: ort 0.4481 ∈ [0.1619, 1.0] (alt: en kötü sabit tahmincinin makro-F1'i (val dağılımından türetildi; altı = etiket kayması); 63 adımlık duman için şans üstü şartı konmadı) |
| 🟢 OK | min_kosum | 1 başarılı koşum (en az 1) |
| 🟢 OK | ikincil_aralik | kapiB_duman/s0 egitim_sure_sn=60.73 ∈ [1,900] |
