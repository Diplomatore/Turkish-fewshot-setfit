# Beklenti Kapısı — kuyruk `k3-baseline-ttc` aşama 2 → **GEÇTİ**
*2026-10-02 04:15* · metrik `val_macro_f1` (max) · beklenti: `k3-baseline-ttc.beklenti.json` · 8 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline_setfit_mmpnet_ttc_k2 | 2 | 0.6979 | 0.5829, 0.8129 | 159.5 |
| baseline_ft_berturk_ttc_k2 | 2 | 0.4572 | 0.377, 0.5373 | 95.5 |
| baseline_setfit_mmpnet_ttc_k8 | 2 | 0.9059 | 0.8975, 0.9143 | 565.8 |
| baseline_ft_berturk_ttc_k8 | 2 | 0.9111 | 0.9151, 0.9071 | 295.2 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline_setfit_mmpnet_ttc_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_ft_berturk_ttc_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_setfit_mmpnet_ttc_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_ft_berturk_ttc_k8: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | aralik | baseline_setfit_mmpnet_ttc_k2: ort 0.6979 ∈ [0.0427, 0.92] (alt: en kötü sabit tahmincinin makro-F1'i 0.0427 (val'den türetildi; altı = anti-öğrenme/etiket kayması). k=2'de (sınıf başına 2 örnek) bilgisiz ama yanlı bir sınıflandırıcı dengesiz val'de tek-biçimli şansın altına meşru olarak düşebilir (türetme: OffensEval'de %70 OFF yanlılığı → makro-F1 0.37 < şans 0.448), bu yüzden k=2'de şans şartı konmadı; şans şartı k≥4'te; üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_ft_berturk_ttc_k2: ort 0.4572 ∈ [0.0427, 0.92] (alt: en kötü sabit tahmincinin makro-F1'i (val'den türetildi) — k≤8'de BERTurk FT tek-sınıf çöküşü literatürde sık (Dodge 2020; Mosbach 2021; Tunstall Tab.2 FineTune std'leri), bu yüzden şans şartı konmadı; altı = anti-öğrenme/etiket kayması; üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_setfit_mmpnet_ttc_k8: ort 0.9059 ∈ [0.0975, 0.92] (alt: tek-biçimli rastgele tahminin makro-F1'i 0.1665 (val dağılımından türetildi) − seed marjı 2σ/√n=0.069 (σ=0.049, Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std; n=2); üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_ft_berturk_ttc_k8: ort 0.9111 ∈ [0.0427, 0.92] (alt: en kötü sabit tahmincinin makro-F1'i (val'den türetildi) — k≤8'de BERTurk FT tek-sınıf çöküşü literatürde sık (Dodge 2020; Mosbach 2021; Tunstall Tab.2 FineTune std'leri), bu yüzden şans şartı konmadı; altı = anti-öğrenme/etiket kayması; üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | tavan | baseline_ft_berturk_ttc_k2 vs baseline_setfit_mmpnet_ttc_k2: kazanç -0.2407 ≤ tavan 0.1  |
| 🟢 OK | tavan | baseline_ft_berturk_ttc_k8 vs baseline_setfit_mmpnet_ttc_k8: kazanç +0.005257 ≤ tavan 0.1  |
| 🟢 OK | tavan | baseline_setfit_mmpnet_ttc_k8 vs baseline_ft_berturk_ttc_k8: kazanç -0.005257 ≤ tavan 0.3  |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s0 valfs_macro_f1=0.5829 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s0 valfs_macro_f1=0.377 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s0 valfs_macro_f1=0.8975 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s0 valfs_macro_f1=0.9151 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s1 valfs_macro_f1=0.8129 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s1 valfs_macro_f1=0.5373 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s1 valfs_macro_f1=0.9143 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s1 valfs_macro_f1=0.9071 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s0 val_accuracy=0.5971 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s0 val_accuracy=0.4412 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s0 val_accuracy=0.8971 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s0 val_accuracy=0.9147 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s1 val_accuracy=0.8176 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s1 val_accuracy=0.5647 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s1 val_accuracy=0.9147 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s1 val_accuracy=0.9088 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s0 egitim_sure_sn=133.3 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s0 egitim_sure_sn=65.48 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s0 egitim_sure_sn=533.1 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s0 egitim_sure_sn=263.9 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s1 egitim_sure_sn=134.1 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s1 egitim_sure_sn=66.75 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s1 egitim_sure_sn=539.9 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s1 egitim_sure_sn=264.5 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s1 gpu_tasma=0 ∈ [0,0] |
