# Beklenti Kapısı — kuyruk `k5-ttc-H04` aşama 2 → **GEÇTİ**
*2026-10-02 21:33* · metrik `valfs_macro_f1` (max) · beklenti: `k5-ttc-H04.beklenti.json` · 4 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H04_setfit_emrecan_h02sec_ttc_k2 | 2 | 0.7612 | 0.7825, 0.7398 | 154.7 |
| H04_setfit_emrecan_h02sec_ttc_k8 | 2 | 0.9322 | 0.929, 0.9354 | 562.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H04_setfit_emrecan_h02sec_ttc_k2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H04_setfit_emrecan_h02sec_ttc_k8: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_ttc_k2: ort 0.7612 ∈ [0.0427, 0.98] (alt: k=2: en kötü sabit tahmincinin TTC val makro-F1'i 0.0427 (val dağılımından türetildi; altı = anti-öğrenme/etiket kayması). k=2'de (sınıf başına 2 örnek) yanlı bilgisiz sınıflandırıcı tek-biçimli şansın altına meşru olarak düşebilir → şans şartı k≥4'te (k3-baseline-ttc beklentisiyle aynı); üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5; k3-baseline-ttc beklentisiyle aynı) | EK 2026-10-02 (kullanıcı kararı): üst sınır 0.92 → 0.98; gerekçe sonuclar/teshis-k3-ttc-tavan.md (sızıntı yok; 0.92 çıpası protokolü belirsiz; aynı split TF-IDF+LinearSVC tam veri 0.962, GA üst 0.980).) |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_ttc_k8: ort 0.9322 ∈ [0.0975, 0.98] (alt: k≥4: 6 sınıflı TTC val'de tek-biçimli rastgele tahminin makro-F1'i 0.1665 (val dağılımından türetildi) − seed marjı 2σ/√n = 0.069 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std; n=2); üst: TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5; k3-baseline-ttc beklentisiyle aynı) | EK 2026-10-02 (kullanıcı kararı): üst sınır 0.92 → 0.98; gerekçe sonuclar/teshis-k3-ttc-tavan.md (sızıntı yok; 0.92 çıpası protokolü belirsiz; aynı split TF-IDF+LinearSVC tam veri 0.962, GA üst 0.980).) |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 param_sayisi=1.106e+08 ∈ [110000000.0,112000000.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 max_len=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 dondur_gomme=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 govde_max_seq_length=256 ∈ [256,256] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 egitim_sure_sn=131.1 ∈ [1,6600.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 egitim_sure_sn=530.9 ∈ [1,6600.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 egitim_sure_sn=132.3 ∈ [1,6600.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 egitim_sure_sn=539 ∈ [1,6600.0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 kisaltilmis=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 val_macro_f1=0.7825 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 val_macro_f1=0.929 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 val_macro_f1=0.7398 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 val_macro_f1=0.9354 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 valfs_macro_f1=0.7825 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 valfs_macro_f1=0.929 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 valfs_macro_f1=0.7398 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 valfs_macro_f1=0.9354 ∈ [0,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 kshot_gecerli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 n_train_tutarli=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 secim_sha_ozet_ayni=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 secim_gomme_mmpnet=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 secim_gomme_mmpnet=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 secim_gomme_mmpnet=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 secim_gomme_mmpnet=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s0 plasebo_metrik_ayni_EB=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s0 plasebo_metrik_ayni_EB=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k2/s1 plasebo_metrik_ayni_EB=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_setfit_emrecan_h02sec_ttc_k8/s1 plasebo_metrik_ayni_EB=0 ∈ [0,0] |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_ttc_k2: ort 0.7612 ∈ [0.0, 0.858085] (EK 2026-10-02 TAVAN (baseline-göreli, T=+0.1; K4 kart hücre tavanıyla tutarlı): baseline_setfit_mmpnet_ttc_k2 5-seed ort 0.758085 + 0.1. Kısmi-seed İHLAL'i teşhis edilir.) |
| 🟢 OK | aralik | H04_setfit_emrecan_h02sec_ttc_k8: ort 0.9322 ∈ [0.0, 1.000275] (EK 2026-10-02 TAVAN (baseline-göreli, T=+0.1; K4 kart hücre tavanıyla tutarlı): baseline_setfit_mmpnet_ttc_k8 5-seed ort 0.900275 + 0.1. Kısmi-seed İHLAL'i teşhis edilir.) |
