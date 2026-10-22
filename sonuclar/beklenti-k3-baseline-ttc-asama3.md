# Beklenti Kapısı — kuyruk `k3-baseline-ttc` aşama 3 → **İHLAL — BÜYÜK KOŞUMA GEÇİLMEZ**
*2026-10-02 12:47* · metrik `val_macro_f1` (max) · beklenti: `k3-baseline-ttc.beklenti.json` · 42 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline_setfit_mmpnet_ttc_k4 | 5 | 0.8687 | 0.84, 0.87, 0.8862, 0.9078, 0.8393 | 299.5 |
| baseline_ft_berturk_ttc_k4 | 5 | 0.7694 | 0.8072, 0.8556, 0.488, 0.8372, 0.8591 | 158.4 |
| baseline_setfit_mmpnet_ttc_k16 | 5 | 0.9049 | 0.894, 0.9233, 0.9356, 0.8924, 0.8791 | 1117.8 |
| baseline_ft_berturk_ttc_k16 | 5 | 0.9242 | 0.9209, 0.9348, 0.9325, 0.9268, 0.906 | 560.3 |
| baseline_setfit_mmpnet_ttc_k32 | 5 | 0.9268 | 0.9258, 0.9351, 0.9319, 0.935, 0.9063 | 2185.1 |
| baseline_ft_berturk_ttc_k32 | 5 | 0.9522 | 0.95, 0.9583, 0.9414, 0.9616, 0.9495 | 1084.8 |
| baseline_setfit_mmpnet_ttc_k2 | 3 | 0.7982 | 0.8212, 0.7717, 0.8017 | 164.2 |
| baseline_ft_berturk_ttc_k2 | 3 | 0.5275 | 0.2999, 0.5525, 0.73 | 90.9 |
| baseline_setfit_mmpnet_ttc_k8 | 3 | 0.8965 | 0.9056, 0.9101, 0.874 | 571.5 |
| baseline_ft_berturk_ttc_k8 | 3 | 0.8929 | 0.9014, 0.8605, 0.9167 | 296.3 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline_setfit_mmpnet_ttc_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_ft_berturk_ttc_k4: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_setfit_mmpnet_ttc_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_ft_berturk_ttc_k16: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_setfit_mmpnet_ttc_k32: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_ft_berturk_ttc_k32: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_setfit_mmpnet_ttc_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_ft_berturk_ttc_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_setfit_mmpnet_ttc_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_ft_berturk_ttc_k8: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | min_kosum | 42 başarılı koşum (en az 3) |
| 🟢 OK | aralik | baseline_setfit_mmpnet_ttc_k2: ort 0.7982 ∈ [0.0427, 0.92] (alt: en kötü sabit tahmincinin makro-F1'i 0.0427 (val'den türetildi; altı = anti-öğrenme/etiket kayması). k=2'de (sınıf başına 2 örnek) bilgisiz ama yanlı bir sınıflandırıcı dengesiz val'de tek-biçimli şansın altına meşru olarak düşebilir (türetme: OffensEval'de %70 OFF yanlılığı → makro-F1 0.37 < şans 0.448), bu yüzden k=2'de şans şartı konmadı; şans şartı k≥4'te; üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_ft_berturk_ttc_k2: ort 0.5275 ∈ [0.0427, 0.92] (alt: en kötü sabit tahmincinin makro-F1'i (val'den türetildi) — k≤8'de BERTurk FT tek-sınıf çöküşü literatürde sık (Dodge 2020; Mosbach 2021; Tunstall Tab.2 FineTune std'leri), bu yüzden şans şartı konmadı; altı = anti-öğrenme/etiket kayması; üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_setfit_mmpnet_ttc_k4: ort 0.8687 ∈ [0.1095, 0.92] (alt: tek-biçimli rastgele tahminin makro-F1'i 0.1665 (val dağılımından türetildi) − seed marjı 2σ/√n=0.057 (σ=0.049, Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std; n=3); üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_ft_berturk_ttc_k4: ort 0.7694 ∈ [0.0427, 0.92] (alt: en kötü sabit tahmincinin makro-F1'i (val'den türetildi) — k≤8'de BERTurk FT tek-sınıf çöküşü literatürde sık (Dodge 2020; Mosbach 2021; Tunstall Tab.2 FineTune std'leri), bu yüzden şans şartı konmadı; altı = anti-öğrenme/etiket kayması; üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_setfit_mmpnet_ttc_k8: ort 0.8965 ∈ [0.1095, 0.92] (alt: tek-biçimli rastgele tahminin makro-F1'i 0.1665 (val dağılımından türetildi) − seed marjı 2σ/√n=0.057 (σ=0.049, Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std; n=3); üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_ft_berturk_ttc_k8: ort 0.8929 ∈ [0.0427, 0.92] (alt: en kötü sabit tahmincinin makro-F1'i (val'den türetildi) — k≤8'de BERTurk FT tek-sınıf çöküşü literatürde sık (Dodge 2020; Mosbach 2021; Tunstall Tab.2 FineTune std'leri), bu yüzden şans şartı konmadı; altı = anti-öğrenme/etiket kayması; üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_setfit_mmpnet_ttc_k16: ort 0.9049 ∈ [0.1095, 0.92] (alt: tek-biçimli rastgele tahminin makro-F1'i 0.1665 (val dağılımından türetildi) − seed marjı 2σ/√n=0.057 (σ=0.049, Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std; n=3); üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🔴 İHLAL | aralik | baseline_ft_berturk_ttc_k16: ort 0.9242 ∉ [0.1095, 0.92] (alt: şans düzeyi 0.1665 − marj 0.057 (k≥16'da FT şans üstü beklenir: Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 FineTune N=64 tüm setlerde şans üstü); üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🔴 İHLAL | aralik | baseline_setfit_mmpnet_ttc_k32: ort 0.9268 ∉ [0.1095, 0.92] (alt: tek-biçimli rastgele tahminin makro-F1'i 0.1665 (val dağılımından türetildi) − seed marjı 2σ/√n=0.057 (σ=0.049, Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std; n=3); üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🔴 İHLAL | aralik | baseline_ft_berturk_ttc_k32: ort 0.9522 ∉ [0.1095, 0.92] (alt: şans düzeyi 0.1665 − marj 0.057 (k≥16'da FT şans üstü beklenir: Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 FineTune N=64 tüm setlerde şans üstü); üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | tavan | baseline_ft_berturk_ttc_k2 vs baseline_setfit_mmpnet_ttc_k2: kazanç -0.2707 ≤ tavan 0.1  |
| 🟢 OK | tavan | baseline_ft_berturk_ttc_k4 vs baseline_setfit_mmpnet_ttc_k4: kazanç -0.09923 ≤ tavan 0.1  |
| 🟢 OK | tavan | baseline_ft_berturk_ttc_k8 vs baseline_setfit_mmpnet_ttc_k8: kazanç -0.003662 ≤ tavan 0.1  |
| 🟢 OK | tavan | baseline_setfit_mmpnet_ttc_k8 vs baseline_ft_berturk_ttc_k8: kazanç +0.003662 ≤ tavan 0.3  |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s0 valfs_macro_f1=0.84 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s0 valfs_macro_f1=0.8072 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s0 valfs_macro_f1=0.894 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s0 valfs_macro_f1=0.9209 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s0 valfs_macro_f1=0.9258 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s0 valfs_macro_f1=0.95 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s1 valfs_macro_f1=0.87 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s1 valfs_macro_f1=0.8556 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s1 valfs_macro_f1=0.9233 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s1 valfs_macro_f1=0.9348 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s1 valfs_macro_f1=0.9351 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s1 valfs_macro_f1=0.9583 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s2 valfs_macro_f1=0.8212 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s2 valfs_macro_f1=0.2999 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s2 valfs_macro_f1=0.8862 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s2 valfs_macro_f1=0.488 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s2 valfs_macro_f1=0.9056 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s2 valfs_macro_f1=0.9014 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s2 valfs_macro_f1=0.9356 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s2 valfs_macro_f1=0.9325 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s2 valfs_macro_f1=0.9319 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s2 valfs_macro_f1=0.9414 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s3 valfs_macro_f1=0.7717 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s3 valfs_macro_f1=0.5525 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s3 valfs_macro_f1=0.9078 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s3 valfs_macro_f1=0.8372 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s3 valfs_macro_f1=0.9101 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s3 valfs_macro_f1=0.8605 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s3 valfs_macro_f1=0.8924 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s3 valfs_macro_f1=0.9268 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s3 valfs_macro_f1=0.935 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s3 valfs_macro_f1=0.9616 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s4 valfs_macro_f1=0.8017 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s4 valfs_macro_f1=0.73 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s4 valfs_macro_f1=0.8393 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s4 valfs_macro_f1=0.8591 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s4 valfs_macro_f1=0.874 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s4 valfs_macro_f1=0.9167 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s4 valfs_macro_f1=0.8791 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s4 valfs_macro_f1=0.906 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s4 valfs_macro_f1=0.9063 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s4 valfs_macro_f1=0.9495 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s0 val_accuracy=0.8412 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s0 val_accuracy=0.8029 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s0 val_accuracy=0.8941 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s0 val_accuracy=0.9206 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s0 val_accuracy=0.9265 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s0 val_accuracy=0.95 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s1 val_accuracy=0.8706 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s1 val_accuracy=0.8588 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s1 val_accuracy=0.9235 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s1 val_accuracy=0.9353 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s1 val_accuracy=0.9353 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s1 val_accuracy=0.9588 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s2 val_accuracy=0.8206 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s2 val_accuracy=0.3794 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s2 val_accuracy=0.8882 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s2 val_accuracy=0.4824 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s2 val_accuracy=0.9059 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s2 val_accuracy=0.9029 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s2 val_accuracy=0.9353 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s2 val_accuracy=0.9324 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s2 val_accuracy=0.9324 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s2 val_accuracy=0.9412 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s3 val_accuracy=0.7824 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s3 val_accuracy=0.5765 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s3 val_accuracy=0.9088 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s3 val_accuracy=0.8412 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s3 val_accuracy=0.9118 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s3 val_accuracy=0.8647 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s3 val_accuracy=0.8941 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s3 val_accuracy=0.9265 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s3 val_accuracy=0.9353 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s3 val_accuracy=0.9618 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s4 val_accuracy=0.8059 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s4 val_accuracy=0.7294 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s4 val_accuracy=0.8441 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s4 val_accuracy=0.8588 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s4 val_accuracy=0.8765 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s4 val_accuracy=0.9176 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s4 val_accuracy=0.8794 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s4 val_accuracy=0.9059 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s4 val_accuracy=0.9059 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s4 val_accuracy=0.95 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s0 egitim_sure_sn=272.6 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s0 egitim_sure_sn=131.3 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s0 egitim_sure_sn=1080 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s0 egitim_sure_sn=522.9 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s0 egitim_sure_sn=2136 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s0 egitim_sure_sn=1037 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s1 egitim_sure_sn=264.8 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s1 egitim_sure_sn=128.7 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s1 egitim_sure_sn=1059 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s1 egitim_sure_sn=516.2 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s1 egitim_sure_sn=2117 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s1 egitim_sure_sn=1032 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s2 egitim_sure_sn=133 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s2 egitim_sure_sn=65.18 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s2 egitim_sure_sn=263.6 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s2 egitim_sure_sn=127.7 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s2 egitim_sure_sn=526.6 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s2 egitim_sure_sn=260.1 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s2 egitim_sure_sn=1092 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s2 egitim_sure_sn=530.6 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s2 egitim_sure_sn=2155 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s2 egitim_sure_sn=1059 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s3 egitim_sure_sn=134.9 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s3 egitim_sure_sn=65.45 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s3 egitim_sure_sn=274.3 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s3 egitim_sure_sn=130.7 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s3 egitim_sure_sn=558.6 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s3 egitim_sure_sn=271.3 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s3 egitim_sure_sn=1115 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s3 egitim_sure_sn=550.5 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s3 egitim_sure_sn=2177 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s3 egitim_sure_sn=1065 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s4 egitim_sure_sn=136.7 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s4 egitim_sure_sn=65.25 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s4 egitim_sure_sn=277.5 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s4 egitim_sure_sn=131.8 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s4 egitim_sure_sn=546.5 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s4 egitim_sure_sn=266.2 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s4 egitim_sure_sn=1095 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s4 egitim_sure_sn=538.7 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s4 egitim_sure_sn=2203 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s4 egitim_sure_sn=1090 ∈ [1,6600] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s2 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s3 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k2/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k2/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k4/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k4/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k8/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k8/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k16/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k16/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_ttc_k32/s4 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_ttc_k32/s4 gpu_tasma=0 ∈ [0,0] |

## Yapılacak
1. Koşum kuyruğu durdu; sıradaki aşama başlatılmadı.
2. Her İHLAL için hata hipotezi kur (beklenti-ihlali.md): kurulum/veri yolu/seed/metrik hesabı.
3. Düzeltme sonra duman aşamasından yeniden; aynı kuyruk adı tekrar koşulmaz (`<ad>-v2`).
4. Beklenti yanlışsa: kaynağıyla düzelt (eşiği sonucu geçirmek için gevşetme yasak).
