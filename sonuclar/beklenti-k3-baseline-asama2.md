# Beklenti Kapısı — kuyruk `k3-baseline` aşama 2 → **GEÇTİ**
*2026-10-01 02:37* · metrik `val_macro_f1` (max) · beklenti: `k3-baseline.beklenti.json` · 16 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline_setfit_mmpnet_offe_k2 | 2 | 0.5524 | 0.5624, 0.5424 | 43.9 |
| baseline_ft_berturk_offe_k2 | 2 | 0.4475 | 0.3686, 0.5264 | 54.4 |
| baseline_setfit_mmpnet_tsat_k2 | 2 | 0.3907 | 0.4076, 0.3737 | 24.8 |
| baseline_ft_berturk_tsat_k2 | 2 | 0.3134 | 0.3326, 0.2942 | 29.6 |
| baseline_setfit_mmpnet_offe_k8 | 2 | 0.565 | 0.5186, 0.6115 | 76.8 |
| baseline_ft_berturk_offe_k8 | 2 | 0.4704 | 0.4137, 0.5271 | 80.1 |
| baseline_setfit_mmpnet_tsat_k8 | 2 | 0.4372 | 0.4604, 0.4139 | 54.2 |
| baseline_ft_berturk_tsat_k8 | 2 | 0.419 | 0.4312, 0.4068 | 58.5 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline_setfit_mmpnet_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_ft_berturk_offe_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_setfit_mmpnet_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_ft_berturk_tsat_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_setfit_mmpnet_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_ft_berturk_offe_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_setfit_mmpnet_tsat_k8: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_ft_berturk_tsat_k8: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | aralik | baseline_setfit_mmpnet_offe_k2: ort 0.5524 ∈ [0.1619, 0.8] (alt: en kötü sabit tahmincinin makro-F1'i 0.1619 (val'den türetildi; altı = anti-öğrenme/etiket kayması). k=2'de (sınıf başına 2 örnek) bilgisiz ama yanlı bir sınıflandırıcı dengesiz val'de tek-biçimli şansın altına meşru olarak düşebilir (türetme: OffensEval'de %70 OFF yanlılığı → makro-F1 0.37 < şans 0.448), bu yüzden k=2'de şans şartı konmadı; şans şartı k≥4'te; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_ft_berturk_offe_k2: ort 0.4475 ∈ [0.1619, 0.8] (alt: en kötü sabit tahmincinin makro-F1'i (val'den türetildi) — k≤8'de BERTurk FT tek-sınıf çöküşü literatürde sık (Dodge 2020; Mosbach 2021; Tunstall Tab.2 FineTune std'leri), bu yüzden şans şartı konmadı; altı = anti-öğrenme/etiket kayması; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_setfit_mmpnet_offe_k8: ort 0.565 ∈ [0.379, 0.8] (alt: tek-biçimli rastgele tahminin makro-F1'i 0.4480 (val dağılımından türetildi) − seed marjı 2σ/√n=0.069 (σ=0.049, Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std; n=2); üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_ft_berturk_offe_k8: ort 0.4704 ∈ [0.1619, 0.8] (alt: en kötü sabit tahmincinin makro-F1'i (val'den türetildi) — k≤8'de BERTurk FT tek-sınıf çöküşü literatürde sık (Dodge 2020; Mosbach 2021; Tunstall Tab.2 FineTune std'leri), bu yüzden şans şartı konmadı; altı = anti-öğrenme/etiket kayması; üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_setfit_mmpnet_tsat_k2: ort 0.3907 ∈ [0.1295, 0.7] (alt: en kötü sabit tahmincinin makro-F1'i 0.1295 (val'den türetildi; altı = anti-öğrenme/etiket kayması). k=2'de (sınıf başına 2 örnek) bilgisiz ama yanlı bir sınıflandırıcı dengesiz val'de tek-biçimli şansın altına meşru olarak düşebilir (türetme: OffensEval'de %70 OFF yanlılığı → makro-F1 0.37 < şans 0.448), bu yüzden k=2'de şans şartı konmadı; şans şartı k≥4'te; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_ft_berturk_tsat_k2: ort 0.3134 ∈ [0.1295, 0.7] (alt: en kötü sabit tahmincinin makro-F1'i (val'den türetildi) — k≤8'de BERTurk FT tek-sınıf çöküşü literatürde sık (Dodge 2020; Mosbach 2021; Tunstall Tab.2 FineTune std'leri), bu yüzden şans şartı konmadı; altı = anti-öğrenme/etiket kayması; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_setfit_mmpnet_tsat_k8: ort 0.4372 ∈ [0.2548, 0.7] (alt: tek-biçimli rastgele tahminin makro-F1'i 0.3238 (val dağılımından türetildi) − seed marjı 2σ/√n=0.069 (σ=0.049, Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std; n=2); üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | aralik | baseline_ft_berturk_tsat_k8: ort 0.419 ∈ [0.1295, 0.7] (alt: en kötü sabit tahmincinin makro-F1'i (val'den türetildi) — k≤8'de BERTurk FT tek-sınıf çöküşü literatürde sık (Dodge 2020; Mosbach 2021; Tunstall Tab.2 FineTune std'leri), bu yüzden şans şartı konmadı; altı = anti-öğrenme/etiket kayması; üst: TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5)) |
| 🟢 OK | tavan | baseline_ft_berturk_offe_k2 vs baseline_setfit_mmpnet_offe_k2: kazanç -0.1049 ≤ tavan 0.1  |
| 🟢 OK | tavan | baseline_ft_berturk_offe_k8 vs baseline_setfit_mmpnet_offe_k8: kazanç -0.09465 ≤ tavan 0.1  |
| 🟢 OK | tavan | baseline_setfit_mmpnet_offe_k8 vs baseline_ft_berturk_offe_k8: kazanç +0.09465 ≤ tavan 0.3  |
| 🟢 OK | tavan | baseline_ft_berturk_tsat_k2 vs baseline_setfit_mmpnet_tsat_k2: kazanç -0.07728 ≤ tavan 0.1  |
| 🟢 OK | tavan | baseline_ft_berturk_tsat_k8 vs baseline_setfit_mmpnet_tsat_k8: kazanç -0.01814 ≤ tavan 0.1  |
| 🟢 OK | tavan | baseline_setfit_mmpnet_tsat_k8 vs baseline_ft_berturk_tsat_k8: kazanç +0.01814 ≤ tavan 0.3  |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k2/s0 valfs_macro_f1=0.5739 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k2/s0 valfs_macro_f1=0.5334 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k2/s0 valfs_macro_f1=0.3742 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k2/s0 valfs_macro_f1=0.3105 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k8/s0 valfs_macro_f1=0.6061 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k8/s0 valfs_macro_f1=0.4399 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k8/s0 valfs_macro_f1=0.4572 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k8/s0 valfs_macro_f1=0.452 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k2/s1 valfs_macro_f1=0.4275 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k2/s1 valfs_macro_f1=0.6086 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k2/s1 valfs_macro_f1=0.3692 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k2/s1 valfs_macro_f1=0.268 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k8/s1 valfs_macro_f1=0.6583 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k8/s1 valfs_macro_f1=0.5804 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k8/s1 valfs_macro_f1=0.4073 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k8/s1 valfs_macro_f1=0.3913 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k2/s0 val_accuracy=0.6824 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k2/s0 val_accuracy=0.3699 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k2/s0 val_accuracy=0.5514 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k2/s0 val_accuracy=0.4401 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k8/s0 val_accuracy=0.5655 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k8/s0 val_accuracy=0.4628 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k8/s0 val_accuracy=0.5059 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k8/s0 val_accuracy=0.4384 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k2/s1 val_accuracy=0.678 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k2/s1 val_accuracy=0.5778 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k2/s1 val_accuracy=0.4317 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k2/s1 val_accuracy=0.3946 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k8/s1 val_accuracy=0.7035 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k8/s1 val_accuracy=0.5788 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k8/s1 val_accuracy=0.4317 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k8/s1 val_accuracy=0.4469 ∈ [0.0,1.0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k2/s0 egitim_sure_sn=14.41 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k2/s0 egitim_sure_sn=10.02 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k2/s0 egitim_sure_sn=12.31 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k2/s0 egitim_sure_sn=15.24 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k8/s0 egitim_sure_sn=45.52 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k8/s0 egitim_sure_sn=34.62 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k8/s0 egitim_sure_sn=38.11 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k8/s0 egitim_sure_sn=42.08 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k2/s1 egitim_sure_sn=9.36 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k2/s1 egitim_sure_sn=8.38 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k2/s1 egitim_sure_sn=9.69 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k2/s1 egitim_sure_sn=14.49 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k8/s1 egitim_sure_sn=43.55 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k8/s1 egitim_sure_sn=34.59 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k8/s1 egitim_sure_sn=42.08 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k8/s1 egitim_sure_sn=44.38 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_offe_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_setfit_mmpnet_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_ft_berturk_tsat_k8/s1 gpu_tasma=0 ∈ [0,0] |
