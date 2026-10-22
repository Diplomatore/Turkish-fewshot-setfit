# Beklenti Kapısı — kuyruk `k3-kapiB-v2-p04` aşama 3 → **GEÇTİ (uyarılı)**
*2026-10-01 18:13* · metrik `val_macro_f1` (max) · beklenti: `k3-kapiB-v2-p04.beklenti.json` · 1 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| kapiB_ft_berturk_offe_full | 1 | 0.8172 | 0.8172 | 4052.4 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟡 UYARI | min_kosum | 1 başarılı koşum (en az 3) |
| 🟢 OK | aralik | kapiB_ft_berturk_offe_full: ort 0.8172 ∈ [0.4435, 0.843] (alt: çoğunluk sınıfı makro-F1 0.4435 (Zampieri 2020 Tab.11 metni); üst: SARI üst sınırı 0.843 (0.823+2×0.01) → aşarsa sızıntı şüphesi) |
| 🟢 OK | ikincil_aralik | kapiB_ft_berturk_offe_full/s2 rep_macro_f1=0.8041 ∈ [0.4435,0.843] |
| 🟢 OK | ikincil_aralik | kapiB_ft_berturk_offe_full/s2 egitim_sure_sn=3965 ∈ [1,14400] |
