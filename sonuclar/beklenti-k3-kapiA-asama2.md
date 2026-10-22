# Beklenti Kapısı — kuyruk `k3-kapiA` aşama 2 → **GEÇTİ**
*2026-10-01 02:02* · metrik `rep_accuracy` (max) · beklenti: `k3-kapiA.beklenti.json` · 6 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| kapiA_onucus_sst5_R5 | 2 | 0.4057 | 0.3914, 0.4199 | 38.8 |
| kapiA_onucus_sst5_R5_trcfg | 2 | 0.4066 | 0.3923, 0.4208 | 38.2 |
| kapiA_onucus_cr_R5 | 2 | 0.8871 | 0.8831, 0.8911 | 20.4 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | kapiA_onucus_sst5_R5: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | kapiA_onucus_sst5_R5_trcfg: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | kapiA_onucus_cr_R5: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | aralik | kapiA_onucus_sst5_R5: ort 0.4057 ∈ [0.36, 0.46] (SetFit yazarlarının arşivlenmiş R=5 sonuçları (rakip/setfit/final_results/setfit/paraphrase-mpnet-base-v2-epochs_5, SST-5 train-8-*): 10 bölme 41.38±2.97, bölme 0-1 38.33/42.17; tolerans 2σ/√2=0.042→0.05. Kısaltılmış eğitim için R=20 aralığı [0.406,0.474] yerine R=5 arşivi kullanıldı (gevşetme gerekçesi: çift sayısı 1/4)) |
| 🟢 OK | aralik | kapiA_onucus_sst5_R5_trcfg: ort 0.4066 ∈ [0.36, 0.46] (aynı (R=5 arşivi); TR SetFit ayarı (sözcük gömme matrisi dondurulmuş — XLM-R gövdesinin 4 GB'a sığması için) makale ayarıyla aynı aralıkta olmalı) |
| 🟢 OK | aralik | kapiA_onucus_cr_R5: ort 0.8871 ∈ [0.84, 0.92] (arşiv R=5 CR (paraphrase-mpnet-base-v2-epochs_5/SentEval-CR): 10 bölme 88.02±2.77, bölme 0-1 89.77/89.64; tol 2σ/√2=0.039→0.04) |
| 🟢 OK | yon_vs | kapiA_onucus_sst5_R5_trcfg vs kapiA_onucus_sst5_R5: yönlü fark +0.000905, beklenen + (en az -0.03) |
| 🟢 OK | tavan | kapiA_onucus_sst5_R5_trcfg vs kapiA_onucus_sst5_R5: kazanç +0.000905 ≤ tavan 0.03  |
| 🟢 OK | ikincil_aralik | kapiA_onucus_sst5_R5/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kapiA_onucus_sst5_R5_trcfg/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kapiA_onucus_cr_R5/s0 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kapiA_onucus_sst5_R5/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kapiA_onucus_sst5_R5_trcfg/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | kapiA_onucus_cr_R5/s1 gpu_tasma=0 ∈ [0,0] |
| 🟢 OK | sure_orani | kapiA_onucus_sst5_R5_trcfg/kapiA_onucus_sst5_R5 süre oranı 0.99 ≤ 3.0 |
| 🟢 OK | sure_orani | kapiA_onucus_cr_R5/kapiA_onucus_sst5_R5 süre oranı 0.53 ≤ 3.0 |
| 🟢 OK | ikincil_aralik | kapiA_onucus_sst5_R5/s0 egitim_sure_sn=14.89 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | kapiA_onucus_sst5_R5_trcfg/s0 egitim_sure_sn=14.43 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | kapiA_onucus_cr_R5/s0 egitim_sure_sn=7.7 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | kapiA_onucus_sst5_R5/s1 egitim_sure_sn=15.81 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | kapiA_onucus_sst5_R5_trcfg/s1 egitim_sure_sn=15.42 ∈ [1,900] |
| 🟢 OK | ikincil_aralik | kapiA_onucus_cr_R5/s1 egitim_sure_sn=7.48 ∈ [1,900] |
