# Baseline replikasyonu — literatür ↔ bizim (birleşik tablo)
*Şef, 2026-10-03 23:35. Kaynaklar: `sonuclar/replikasyon-kapiA.md`, `replikasyon-kapiA2.md`, `replikasyon-kapiA-trcfg.md`, `replikasyon-kapiB.md`; protokol farkları `rakip/KURULUM.md`. Sayılar o raporlardan birebir.*

| Kapı | Görev / ayar | Rakip | Literatür (aralık) | Bizim (ort ± std, n) | Karar |
|---|---|---|---|---|---|
| A | SST-5, k=8, test accuracy | SetFit (makale ayarı yakını; AMP yok, gömme donuk, grad ckpt) | 0.436 – 0.444 | 0.4289 ± 0.0194 (n=5) | YEŞİL |
| A (trcfg) | SST-5, k=8, Türkçe koşum ayarlarıyla aynı yapılandırma | SetFit | 0.436 – 0.444 | 0.4302 ± 0.0180 (n=5) | YEŞİL |
| A2 | CR, k=8, test accuracy | SetFit | 0.885 | 0.8943 ± 0.0099 (n=5) | YEŞİL |
| B | OffensEval-TR tam veri, test makro-F1 | BERTurk FT (Mukayese tarifi; fp32, 8×4 birikim) | 0.814 – 0.823 | 0.8084 ± 0.0046 (n=3) | YEŞİL (alt uca yakın; makalede açık yazılır) |

Notlar: (i) A ve A-trcfg seed başına |Δ| ≤ 0.005 → Türkçe koşumlarda kullanılan bellek ayarları SetFit kod yolunu bozmuyor. (ii) Kapı B ön-uçuşu ilk denemede GPU bellek taşmasıyla durdu; düzeltme (mikro-batch 8×4, etkin 32 aynı) kullanıcı kararıyla (`sonuclar/teshis-k3-kapiB.md`). (iii) TTC-3600 için doğrudan k-shot literatür değeri yok; 0.92 tavanının uygunsuzluğu `sonuclar/teshis-k3-ttc-tavan.md`.
