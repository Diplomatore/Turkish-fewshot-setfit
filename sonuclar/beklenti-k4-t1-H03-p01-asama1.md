# Beklenti Kapısı — kuyruk `k4-t1-H03-p01` aşama 1 → **GEÇTİ**
*2026-10-01 21:05* · metrik `valfs_macro_f1` (max) · beklenti: `k4-t1-H03-p01.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| duman_H03_setfit_mmpnet_metasil_tsat_k2 | 1 | 0.273 | 0.273 | 20.7 |
| kontrol_H03_onislemeyok_offe_k8 | 1 | 0.6061 | 0.6061 | 78.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | aralik | duman_H03_setfit_mmpnet_metasil_tsat_k2: ort 0.273 ∈ [0.0, 1.0] (metrik tanımı gereği [0,1] (duman, kısaltılmış)) |
| 🟢 OK | aralik | kontrol_H03_onislemeyok_offe_k8: ort 0.6061 ∈ [0.6060606060606061, 0.6060606060606061] (EBEVEYN-EŞDEĞERİ KONTROL: sarmalayıcı yolu, manipülasyon kapalı → ebeveyni bit-bit üretmeli (20261001-022457_baseline_setfit_mmpnet_offe_k8_s0 valfs_macro_f1 = 0.6060606060606061; rakip/KURULUM.md §6: aynı seed → bit-bit aynı metrik; kart H03 'Uygulama notu')) |
| 🟢 OK | ikincil_aralik | duman_H03_setfit_mmpnet_metasil_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kontrol_H03_onislemeyok_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | duman_H03_setfit_mmpnet_metasil_tsat_k2/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | kontrol_H03_onislemeyok_offe_k8/s0 kshot_ayni_ebeveyn=1 ∈ [1,1] |
