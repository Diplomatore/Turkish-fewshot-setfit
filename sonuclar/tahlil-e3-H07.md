# Tahlil — E3 / H07 etiketsiz soğuk başlangıç (A2 val + A3 test + A4 TTC; keşifsel)

*2026-10-24 · tahlilci (Mod 2, tur tahlili; yalnız CPU, 2 thread; yeni koşum yok) · kart `hipotezler/H07.md` (tahlil öncesi sha256 `167f9a5f…`;
Sonuç bölümü dolduruldu, "## Sonuç" öncesi önek bayt aynı, önek sha256 `8fde4eab…`; betik bu öneki denetler) · konu.md TARİHLİ EK 2026-10-22 (E3) ve ~17:30 (bütçe 16 sa).*
*Betik `scripts/e3_h07_test_analiz.py` (sha256 `e90278ca…`), çıktılar `sonuclar/e3_h07_test_ozet.json` (sha `9748731e…`),
`e3_h07_hucre.csv`, `e3_h07_kosum.csv` (tüm koşum id'leri + val referansları), `e3_h07_esit_butce.csv` (D6),
`e3_h07_k1_sapma.csv`. Yeniden üretim: `CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/e3_h07_test_analiz.py`
(≈ 35 sn).*

> **Bu tahlil karar VERMEZ ve hiçbir kararı değiştirmez.** A2 val kararları betikle verildi: K1 **ÖLDÜR** (`karar-H07.md`), K2 **ÖLDÜR**
> (`karar-H07-K2.md`). Betik bu iki kararı yeniden üretti (Δ −0.1103, p = 1 / Δ +0.0351, p = 0.06316). Ana sistem **H04**'tür ve değişmez.
> A3/A4 test sayıları tanımlayıcıdır. Plan dışı her sayı `_plan_disi` ile işaretlidir.

## 0. Özet

| ölçü | değer |
|---|---|
| K1 val (H07 − H01, valfs), **karar** | **−11.03** puan, GA %95 [−13.41, −8.59], HL −10.70, p_tek = 1, Holm 1 → ÖLDÜR |
| K2 val (H07 − R, valfs), **karar** | **+3.51**, GA [+0.74, +6.45], HL +1.73, p_tek = 0.063, Holm 0.126 → ÖLDÜR |
| R − H01 val (valfs) | −14.53, GA [−16.62, −12.29], p_iki 5.6e-11 |
| K1 test (doğal önsel) | **−1.12**, GA [−2.69, +0.44], HL −0.55, p_tek 0.73 / p_iki 0.55, Holm 0.73 |
| K2 test | **+1.79**, GA [−0.27, +3.86], HL +1.15, p_tek 0.055, Holm 0.110 |
| R − H01 test | −2.91, GA [−4.68, −1.06], p_iki 0.016 |
| H07 − kök SetFit-mmpnet test (OffE+TSAT) | +1.03, GA [−1.30, +3.51], p_iki 0.42 (**gövde karışık**) |
| TTC H07 − R (k ≤ 8, 15) | **+9.91**, GA [+5.49, +14.95], 13/2, p_iki 8.5e-4 → **İNCELE bayrağı** (§8) |
| TTC H07 − kök (25) / H07 − H04 (25) | −2.93 [−5.27, −0.49] p_iki 0.34 / −5.07 [−6.65, −3.60] p_iki 2.7e-5 |
| TTC val, ön-kayıt madde 3 kuralı (H07 vs kök) | Δ_5k −1.44, p_tek 0.42 → **genelleşmedi (tanımlayıcı)** |
| Öngörü tutma | val bantları **0/3**; ikincil (a)–(d) **1/4** tam (yalnız (b)); alt koşullar 5/8; bileşim (1)–(5) 2/5 |
| Kırmızı bayrak | **2**: (i) TTC H07 − R > +7 (test ve aynı koşumların val'i; tek olgu), (ii) A2 aşama-3 önceden kayıtlı yön/teşhis İHLAL'i (OffE k=32). İkisi de teşhis edildi, arıza bulunmadı (§8). SOTA, sızıntı, şans altı, dejenere olmayan bit-bit aynılık: 0 |

## 1. Denetimler (önce; biri başarısız olsaydı hiçbir istatistik yazılmazdı)

| denetim | sonuç |
|---|---|
| S0 koşum kümesi | OffE/TSAT **162** (H01 50, H07 50, R 50, H07T 12) + TTC **45** (H07 25, R 15, H07T 5); kök 75, H04 75, H06a 75. Tekil. Dışlanan rc≠0: `20261023-060905_…H07R…tsat_k32_s1`, `20261023-182235_…H07R…tsat_k32_s1` (rc=96 yetim, metrics_test yok; `kosum.py durum` ile doğrulandı), `20261022-182743_test_H06a…offe_k16_s4` (rc=98, E2) |
| M1 etiket-körlük (A0) | `_kontrol.json`: permüte ve sabit etiketle 150/150 seçim dosyası bayt düzeyinde aynı (TTC'de 2.262 etiket değişti) |
| M2 bağımsız kod yolu / M3 bütünlük | 75/75 h07, 75/75 r, 75/75 H07T; 225/225 ⊂ havuz ⊂ train, kesişim 0 |
| M4 kontrol satırları | `20261023-015659_kontrol_H07_tabakali_offe_k8_s0` (ref `20261001-181515_H01…offe_k8_s0`) ve `20261023-213011_kontrol_H07_tabakali_mmpnet_ttc_k2_s0` (ref `20261002-033750_baseline…ttc_k2_s0` + test `20261003-105133_test_baseline…ttc_k2_s0`): tüm bit-bit bayrakları 1 |
| M5 bit-bit (yeniden denetim) | **162/162**: val/valfs makro-F1 + doğruluk `metrics_test` == referans == kendi (`==`); H01 referansları `karar-H01.md`'de, H07 referansları `karar-H07.md`'de, tekil; H07/R/H07T seçim sha == referans == `_ozet.json`, `kshot_ids` == referans. Şefin aşama-3 kapısındaki 6 İHLAL'in kısmi-seed artefaktı olduğu teyit edildi (`teshis-e3-H07-test-v3-asama3.md`) |
| TTC geçerlilik | 45/45 seçim sha == `_ozet` == dosya; val == valfs; kısaltılmış 0 |
| M6 / M7 | gpu_tasma = 0 (207/207); E3 kümülatif **14.87 sa** (326 klasör) ≤ 16 sa tavanı (kartın 10 sa tavanı ek ~17:30 ile değişti, kırpma uygulanmadı) |
| Muafiyet (`h07_muafiyet_kontrol.py --onek test_`) | 157 koşum, 24 dejenere, **0 ihlal** |
| T test yeniden hesap | 432/432 test makro-F1 + doğruluk `preds_test.jsonl`'den == `metrics_test`; test id/y set başına ortak |
| Sızıntı | 432 koşumun k-shot id'leri ⊂ train; val/val_fewshot/test kesişimi 0 |
| YK alt kümeleri | test 3504 / 577 / 302, TTC val 303 (`k5_test_tablo.py` duyarlılık (ii) yöntemi, `yk0.8`) |

## 2. A2 val (raporlama planı madde 1)

| karşılaştırma (valfs, 50 üçlü) | Δ | GA %95 | HL | +/−/0 | p_tek | p_iki | OffE Δ | TSAT Δ |
|---|---|---|---|---|---|---|---|---|
| **K1** H07 − H01 | −11.03 | [−13.41, −8.59] | −10.70 | 9/41/0 | 1 (Holm 1) | 3.1e-9 | −17.00 | −5.05 |
| **K2** H07 − R | +3.51 | [+0.74, +6.45] | +1.73 | 24/20/6 | 0.063 (Holm 0.126) | 0.126 | +7.16 (p_iki 0.022) | −0.15 |
| R − H01 | −14.53 | [−16.62, −12.29] | −14.37 | 5/45/0 | — | 5.6e-11 | −24.16 | −4.90 |
| *tam-val* K1 | −2.18 | [−3.83, −0.49] | −1.81 | 19/31 | 0.96 | 0.077 | −2.46 | −1.91 |
| *tam-val* K2 | +1.62 | [−0.35, +3.60] | +1.08 | 30/19/1 | 0.077 | 0.154 | +3.17 | +0.07 |
| *tam-val* R − H01 | −3.80 | [−5.46, −2.07] | −3.46 | 18/32 | — | 0.0011 | −5.63 | −1.98 |
| H07T − H01 *(plan dışı)* | −10.18 | [−12.62, −7.68] | −9.70 | 9/41 | 1 | 5.8e-8 | | |
| H06a − H07 *(plan dışı; P-002'nin doğrudan ölçüsü)* | +14.93 | [+12.27, +17.50] | +14.84 | 47/3 | — | 4.2e-12 | | |

Hücre tablosu (valfs, 5 seed ort.; tam tablo `e3_h07_hucre.csv`):

| set | k | H01 | R | H07 | H07T | H06a | H07−H01 | H07−R |
|---|---|---|---|---|---|---|---|---|
| offe | 2 | 0.558 | 0.342 | 0.383 | 0.416 | 0.590 | −0.175 | +0.041 |
| offe | 4 | 0.576 | 0.359 | 0.438 | 0.438 | 0.566 | −0.137 | +0.079 |
| offe | 8 | 0.639 | 0.362 | 0.469 | 0.469 | 0.679 | −0.171 | +0.107 |
| offe | 16 | 0.641 | 0.405 | 0.414 | 0.414 | 0.705 | −0.226 | +0.009 |
| offe | 32 | 0.708 | 0.446 | 0.568 | 0.568 | 0.758 | −0.141 | +0.122 |
| tsat | 2 | 0.406 | 0.369 | 0.393 | 0.430 | 0.496 | −0.013 | +0.024 |
| tsat | 4 | 0.473 | 0.368 | 0.357 | 0.371 | 0.533 | −0.117 | −0.012 |
| tsat | 8 | 0.530 | 0.476 | 0.444 | 0.444 | 0.529 | −0.086 | −0.032 |
| tsat | 16 | 0.556 | 0.522 | 0.521 | 0.521 | 0.580 | −0.035 | −0.001 |
| tsat | 32 | 0.584 | 0.568 | 0.581 | 0.581 | 0.624 | −0.002 | +0.013 |

Bileşim tablosu: `sonuclar/h07_bilesim.md` (A0, koşumdan önce sabit).

**Val bantları (kart "Beklenen etki"):** K1 −11.03 ∉ [−9, −1] (yön tuttu, büyüklük alt ucun 2.03 puan altında); R − H01 −14.53 ∉ [−10, −2]
(4.53 puan altında); K2 +3.51 ∉ [−3, +3] (0.51 puan üstünde). **0/3.** Üç sapmanın ortak kaynağı OffE'dir (§7).

## 3. A3 test, OffE+TSAT (raporlama planı madde 2)

| karşılaştırma (test makro-F1, 50 üçlü) | Δ | GA %95 | HL | +/− | p_tek | p_iki | OffE Δ (p_iki) | TSAT Δ (p_iki) |
|---|---|---|---|---|---|---|---|---|
| **K1** H07 − H01 | −1.12 | [−2.69, +0.44] | −0.55 | 22/28 | 0.727 (Holm 0.727) | 0.553 | −2.02 (0.21) | −0.22 (0.51) |
| **K2** H07 − R | +1.79 | [−0.27, +3.86] | +1.15 | 29/21 | 0.055 (Holm 0.110) | 0.110 | +2.99 (0.067) | +0.60 (0.69) |
| R − H01 | −2.91 | [−4.68, −1.06] | −2.57 | 19/31 | — | 0.016 | −5.01 (0.009) | −0.82 (0.83) |
| H07 − kök SetFit-mmpnet | +1.03 | [−1.30, +3.51] | +1.11 | 27/23 | 0.210 | 0.421 | +0.06 (0.89) | +2.00 (0.11) |
| H07T − H01 *(plan dışı)* | −0.68 | [−2.21, +0.89] | −0.22 | 23/27 | 0.60 | 0.80 | | |
| H07 − H04 *(plan dışı)* | −4.35 | [−6.28, −2.42] | −4.50 | 19/31 | — | 0.0015 | | |
| H01 − kök *(plan dışı; gövde etkisi bağlamı)* | +2.15 | [+0.01, +4.36] | +2.26 | 31/19 | — | 0.038 | | |

**Gövde karışıklığı beyanı (madde 2):** H07'nin gövdesi emrecan@7e10e2fb, kök rakibinki paraphrase-multilingual-mpnet'tir. H07 − kök farkı,
etiketsiz seçim ile gövde değişikliğinin birleşik etkisidir ve ayrıştırılamaz. Bağlam için aynı tabakalı seçimle yalnız gövdenin değiştiği
H01 − kök farkı +2.15 puandır (plan dışı). Kaba okuma şudur: H07, kök rakibe karşı kazandığı gövde avantajının yaklaşık yarısını etiketsiz
seçimde geri veriyor (spekülatif; iki farkın toplanabilirliği sınanmadı).

Test hücreleri (5 seed ort.):

| set | k | H01 | R | H07 | H07T | kök | H04 | H07−H01 (d>0) | H07−R (d>0) |
|---|---|---|---|---|---|---|---|---|---|
| offe | 2 | 0.447 | 0.439 | 0.459 | 0.473 | 0.424 | 0.369 | +0.012 (2/5) | +0.020 (5/5) |
| offe | 4 | 0.475 | 0.468 | 0.473 | 0.473 | 0.514 | 0.513 | −0.002 (1/5) | +0.006 (4/5) |
| offe | 8 | 0.542 | 0.481 | 0.547 | 0.547 | 0.530 | 0.638 | +0.005 (2/5) | +0.066 (3/5) |
| offe | 16 | 0.593 | 0.495 | 0.490 | 0.490 | 0.566 | 0.649 | −0.103 (1/5) | −0.005 (2/5) |
| offe | 32 | 0.651 | 0.575 | 0.638 | 0.638 | 0.569 | 0.690 | −0.013 (2/5) | +0.063 (3/5) |
| tsat | 2 | 0.389 | 0.360 | 0.404 | 0.427 | 0.373 | 0.422 | +0.015 (4/5) | +0.044 (3/5) |
| tsat | 4 | 0.434 | 0.363 | 0.365 | 0.373 | 0.388 | 0.487 | −0.069 (2/5) | +0.002 (2/5) |
| tsat | 8 | 0.475 | 0.486 | 0.461 | 0.461 | 0.469 | 0.519 | −0.014 (1/5) | −0.025 (2/5) |
| tsat | 16 | 0.503 | 0.516 | 0.516 | 0.516 | 0.473 | 0.527 | +0.013 (3/5) | −0.001 (2/5) |
| tsat | 32 | 0.514 | 0.548 | 0.558 | 0.558 | 0.502 | 0.531 | +0.044 (4/5) | +0.010 (3/5) |

**Öngörü (b) TUTTU (2/2):** K1 test −1.12 ∈ [−6, +1.5] (merkez −2); K2 test +1.79 ∈ [−3, +3] (merkez +0.5).
**I-bedel uyarısı (§9):** Testteki küçük K1 açığı, H07'nin OFF sınıfını neredeyse hiç tahmin etmemesini gizler. OffE test tahmin-OFF oranı H07'de 0.102,
H01'de 0.510 (gerçek 0.203); OFF F1 H07'de 0.185, H01'de 0.419. H07 OffE koşumlarının 18/25'i testte çöküyor (tahminlerin %90'ından fazlası
tek sınıf), H01'de bu sayı 0/25. Doğal önselli makro-F1'de yakın değerler, iki ayrı hataya karşılık geliyor: H07 OFF'u kaçırıyor, H01 OFF'u
aşırı tahmin ediyor.

## 4. A4 TTC (raporlama planı madde 3)

| karşılaştırma (TTC test makro-F1) | n | Δ | GA %95 | HL | +/− | p_tek | p_iki |
|---|---|---|---|---|---|---|---|
| **H07 − R** (k ≤ 8) | 15 | **+9.91** | [+5.49, +14.95] | +8.03 | 13/2 | 4.3e-4 | 8.5e-4 |
| H07 − kök SetFit-mmpnet | 25 | −2.93 | [−5.27, −0.49] | −1.66 | 12/13 | 0.84 | 0.34 |
| H07 − H04 | 25 | −5.07 | [−6.65, −3.60] | −3.93 | 3/22 | 1.0 | 2.7e-5 |
| H07T − H07, k=2 *(plan dışı)* | 5 | +6.73 | [+3.40, +10.05] | +6.80 | 5/0 | 0.031 | 0.063 |
| R − kök, k ≤ 8 *(plan dışı)* | 15 | −15.78 | [−20.36, −11.00] | −14.93 | 1/14 | — | 1.2e-4 |
| H07 − R, aynı koşumların TTC val'i *(plan dışı)* | 15 | +8.99 | [+3.62, +14.74] | +7.07 | 13/2 | 0.0027 | 0.0054 |

TTC test hücreleri: k=2 R 0.517 / H07 0.646 / H07T 0.714 / kök 0.755 / H04 0.794; k=4 R 0.677 / H07 0.818 / kök 0.879 / H04 0.881;
k=8 R 0.880 / H07 0.907 / kök 0.913 / H04 0.935; k=16 H07 0.941 / kök 0.923 / H04 0.955; k=32 H07 0.952 / kök 0.940 / H04 0.954.
H07 − kök: k ≤ 4'te negatif (−10.9, −6.1), k ≥ 16'da pozitif (+1.7, +1.3). Kartın "k=2'de eksik sınıf aleyhte, k ≥ 8'de gövde lehte" yön
öngörüsüyle uyumlu. Not: TTC'de eksik sınıf hiç oluşmadı (H07 0, R 0). k=2'deki kayıp tek-örnekli sınıflardan geliyor (§8).

**Ön-kayıt madde 3 kuralı, TTC val (aynı koşumlar, kök'e karşı; tanımlayıcı):** H07 5-k 0.8573, kök 0.8717 → Δ_5k = **−1.44**, 14/11, W = 171,
p_tek = 0.42 → **"genelleşmedi" (tanımlayıcı)**. Bağlam: aynı kural H04'te Δ +2.82, p 7.3e-4. Hücreler: k=2 −11.2, k=4 −3.9, k=8 +1.2,
k=16 +3.5, k=32 +3.2.

**Öngörü (c) TUTMADI (1/2):** H07 − kök −2.93 ∈ [−4, +3] tuttu. H07 − R +9.91 ∉ [−1, +5]: yön tuttu, büyüklük bandın 4.9 puan üstünde ve
"görülmemiş iyi" eşiğinin üstünde (§8).

## 5. Yakın-kopya duyarlılığı (madde 3; `yk0.8`, `k5_test_tablo.py` (ii) yöntemi)

| karşılaştırma | belge | Δ YK-hariç | Δ tam | fark |
|---|---|---|---|---|
| K1 (OffE+TSAT test) | 3504 / 577 | −1.13 | −1.12 | −0.01 |
| K2 | 3504 / 577 | +1.78 | +1.79 | −0.01 |
| R − H01 | 3504 / 577 | −2.91 | −2.91 | 0.00 |
| H07 − kök (OffE+TSAT) | 3504 / 577 | +1.00 | +1.03 | −0.03 |
| TTC H07 − R | 302 | +9.57 | +9.91 | −0.34 |
| TTC H07 − kök | 302 | −3.29 | −2.93 | −0.36 |
| TTC H07 − H04 | 302 | −4.92 | −5.07 | +0.15 |
| TTC val madde 3 (H07 − kök) | 303 | −1.55 (p 0.43, genelleşmedi) | −1.44 | −0.11 |

Hiçbir sonuç yakın kopyalara dayanmıyor; tüm farklar 0.4 puanın altında.

## 6. İkincil öngörüler (a) ve (d)

**(a) Tam-val — TUTMADI (1/2 koşul).**
- Koşul 1 tuttu: |Δ_tamval| 2.18 < |Δ_valfs|/2 = 5.51 (oran 0.20).
- Koşul 2 tutmadı: k ≥ 8 havuzlu tam-val Δ = −2.13, bant [−2, +3]'ün 0.13 puan altında. Hücre okumasıyla 2/6 hücre bantta: offe k8 +0.01 ve
  tsat k16 +0.05 içeride; offe k16 −10.08, offe k32 −2.36, tsat k8 −4.52, tsat k32 +4.13 dışarıda.
- Kartın ifadesi iki okumaya da açıktır; ikisi de verildi. Ana okuma havuzludur ve iki okuma da "tutmadı" sonucunu verir.

**(d) H07T — TUTMADI (ana metrik okuması); e ortancası tuttu.**
- Kart (d)'de bölme belirtmiyor, bu yüzden varsayılan okuma ana metrik valfs'tir. Tetiklenen 12 OffE/TSAT üçlüsünde H07'nin H01'e göre kaybı
  12.85 puan, H07T'nin geri aldığı 3.53 puan: **%27 < %50 → tutmadı**.
- Tam-val'de (%187) ve testte (%181) koşul sağlanıyor. Ama bu bilgilendirici değil, çünkü bu üçlülerde kaybın kendisi çok küçük (tam-val 1.26,
  test 1.01 puan) ve 12 testten 6'sında H07 zaten H01'den iyi. Örneğin OffE k2 s0'da sabit NOT tahmincisinin testi 0.4435, H01'inki 0.349.
- OffE k=2 ek etiket e ortancası (tetiklenen s0–s3: 6, 1, 13, 4) **5.0 ∈ [5, 10] → tuttu**. Değer sınırda: tetiklenmeyen s4 (e=0) de katılırsa
  ortanca 4 olur (plan dışı).
- TTC k=2'de H07T − H07 = +6.73 puan (5/5) ile ortalama 7.6 ek etiket (plan dışı).

**Bileşim yön öngörüleri (1)–(5), kart "Yan etkiler" (A0 + test Z1): 2/5.**

| öngörü | sonuç |
|---|---|
| (1) R k ≤ 4 eksik-sınıf üçlüsü ≈ 5 (2–9) | 6 → tuttu |
| (2) H07 OffE OFF payı ≤ 0.193 ve eksik H07 ≥ R | 0.234, eksik H07 2 < R 4 → tutmadı. k-means OFF'u kayırmadı, aksine biraz artırdı (R 0.218) |
| (3) H07 TSAT pos payı > R ve eksik H07 ≤ R | 0.314 > 0.294, ama eksik H07 4 > R 2 → tutmadı |
| (4) TTC k=2 eksik H07 < R | 0 = 0 → tutmadı (R'nin analitik eksik-sınıf olasılığı 0.56 iken 5 seed'de hiç gerçekleşmedi) |
| (5) Seçilen pos'larda URL payı H07 > R → URL'li non-pos yanlış-pos H07 > R | 0.534 > 0.495; test 0.433 > 0.423 → tuttu (fark çok küçük, p_iki 0.97) |

## 7. D6 — eşit etiket bütçesi paneli/tablosu (madde 4; `e3_h07_esit_butce.csv`)

x ekseni gerçek etiket sayısıdır.
- H07 ve R: k·C.
- H07T: k·C + e, seed ortalaması.
- H01 ve kök: nominal k·C; yanında örtük tabakalama maliyeti verilir. Bu, train önselleriyle rastgele etiketleyerek her sınıfta k örneğe
  ulaşmak için gereken beklenen etiket sayısıdır (Monte Carlo, 100.000 tekrar, (set, k) başına taze `default_rng(0)`).
- H04 ve H06a: 10·k·C etiketli havuz.

y ekseni test makro-F1'dir (5 seed ort. ± std CSV'de).

| set | H07 (k·C) | R (k·C) | H07T (k·C+e) | H01 (nominal; örtük ×) | kök (nominal) | H04 (10·k·C) | H06a (10·k·C) |
|---|---|---|---|---|---|---|---|
| OffE 5-k ort. | 0.521 | 0.491 | 0.524 (x = 8.8/8.2/17.8/32/64) | 0.542 (×2.59–2.64) | 0.521 | 0.572 | 0.597 |
| TSAT 5-k ort. | 0.461 | 0.455 | 0.467 (x = 13.2/15.4/24/48/96) | 0.463 (×1.88→1.47) | 0.441 | 0.497 | 0.492 |
| TTC 5-k ort. | 0.853 | 0.691 (yalnız k ≤ 8) | 0.866 (x = 19.6 k=2) | — (koşulmadı) | 0.882 (×2.02→1.26) | 0.904 | 0.914 |

Örtük maliyetin ortalama etiket sayıları:

| set | k=2 | k=4 | k=8 | k=16 | k=32 |
|---|---|---|---|---|---|
| OffE (nominal 4/8/16/32/64) | 10.6 | 20.8 | 41.4 | 82.9 | 165.7 |
| TSAT (nominal 6/12/24/48/96) | 11.3 | 20.5 | 38.3 | 73.0 | 141.1 |
| TTC (nominal 12/24/48/96/192) | 24.2 | 41.1 | 71.9 | 129.8 | 241.1 |

Train önselleri: OffE 0.807/0.193; TSAT 0.498/0.241/0.261; TTC 0.149–0.173. Medyan ve %95 değerleri JSON'da `madde4_D6.mc_ortuk` altında.

**Anlatı için okuma (D6, P-002 genişlemesi):**
- *Gerçek eşit bütçede* (H07 ↔ R): OffE/TSAT testinde etiketsiz kümeleme +1.8 puan (ns), TTC'de +9.9 puan (bayraklı; §8).
- *Rakiple aynı nominal bütçede*: H07 testte H01'e yakın (−1.1), kök rakibe karşı +1.0 (gövde karışık), TTC'de kök'ün −2.9 altında.
- H01 ve kök, nominal bütçenin 1.3–2.6 katı örtük etiket maliyeti taşır.
- Etiketli havuzla seçim (H04/H06a) her sette açık ara önde: OffE/TSAT'ta H04 − H07 +4.35. Etiketli havuz bütçesi 10·k·C'dir.

## 8. K1 val büyüklük sapmasının mekanizması (görev madde 5)

**Gözlem:** K1 −11.03; kart bandı [−9, −1], merkez ≈ −5. Bant alt ucuna uzaklık −2.03, merkeze uzaklık ≈ −6 puan.

**Kanıtlanan (ölçülmüş):**
1. **Sapma tamamen OffE'den geliyor.** Kartın türetmesi OffE ≈ −7, TSAT ≈ −4.4 öngörüyordu. Ölçülen OffE **−17.00** (fark −10.0),
   TSAT **−5.05** (fark −0.65, öngörüyle uyumlu). K1 iki setin eşit ağırlıklı ortalaması olduğu için OffE'nin −10'luk fazlası K1'e −5 olarak
   yansıyor ve sapmanın tamamını açıklıyor.
2. **Eksik sınıf açıklamıyor.** OffE H07'de eksik sınıf yalnız 2 sabit tahminci koşumunda var (k2 s0, k8 s1). Kart 0.42 / 0.18 / 0.03 / 0.001
   olasılıkla bunu beklemişti. Buna karşın OffE açığı eksik sınıfın olasılıksız olduğu k=16'da (−22.6) ve k=32'de (−14.1) de büyük.
3. **Asıl neden, eğitilmiş koşumların dengeli valfs'te çöküşü.** Doğal önselli eğitim kümesiyle eğitilmiş H07 OffE koşumlarının **13/23**'ü valfs'te
   çöküyor (tahminlerin %90'ından fazlası NOT). R'de bu sayı 18/21, H01'de **0/25**.
   - Hücreler (H07 / R çöken eğitilmiş): k2 3/2, k4 3/3, k8 2/5, k16 4/4, k32 1/4.
   - OffE valfs tahmin-OFF oranı H07'de 0.05–0.18, R'de 0.02–0.12, H01'de 0.54–0.63. İdeal oran 0.50'dir.
4. **Kartın "dengeli valfs cezası 4–6 puan" varsayımı ölçümle yanlışlandı.** OFF gözlenen ve eğitilmiş H07 OffE koşumlarında (n=23) ölçülen
   valfs cezası **−16.5** puan (k16–32'de −18.4). R'de (n=21) −24.1. Aynı koşumlar testte −2.2 (H07) ve −5.5 (R) puan kaybediyor. Yani ceza
   yapısal olarak dengeli ölçüme ait. Kart bu ayrımı mekanizma olarak doğru adlandırmış, ama büyüklüğünü yaklaşık 3 kat küçük tahmin etmiş.
5. **Doz-yanıt ilişkisi var.** Eğitilmiş OffE koşumlarında (H07 + R + H01, n=69) eğitimdeki OFF payı ile valfs tahmin-OFF oranı arasında
   Spearman ρ = **0.88**, testte ρ = 0.89. Seed düzeyinde örnek: H07 OffE k=32'de 19 OFF'lu seed'ler (s0, s4) valfs 0.71 / 0.66 alıyor
   (H01 düzeyi); 13–15 OFF'lu seed'ler 0.42–0.54 alıyor.
6. **Ayrıştırma.** K1'in −11.03'ünün **−7.38** puanı 15 dejenere H07 koşumundan geliyor (2 sabit + 13 valfs-çöküş; bu koşumlarda Δ −24.6).
   Kalan 35 sağlam koşum −3.64 katkı veriyor (kendi ortalamaları **−5.20**, kart merkezine eşit). Testte aynı ayrıştırma: dejenere katkı
   −1.31, sağlam katkı +0.19 (sağlam ortalama +0.30).
7. **K2'nin bant üstü (+3.51) ve R − H01'in bant altı (−14.53) sapmaları aynı mekanizmadan.** R, OffE'de H07'den daha sık çöküyor (18/21 >
   13/23). Bu R − H01'i büyütüyor (OffE −24.2), H07 − R'yi de OffE'de +7.2'ye çıkarıyor. TSAT'ta çöküş yok (valfs-çöküş H07 0, R 1) ve TSAT
   K2'si −0.15.

**Spekülatif (ölçülmedi; işaretli):**
- Çöküşün kaynağının, LR başlığının sınıf ağırlığı olmadan azınlık sınıfa düşük önsel olasılık atanması ve SetFit çift üretiminde NOT–NOT
  pozitif çiftlerinin baskınlığı olduğu düşünülüyor. `class_weight="balanced"` ya da eşik ayarıyla bir ablasyon yapılmadı. Kartta yoktur,
  yeni kart (H07b) gerekir.
- TSAT'ta çöküşün olmaması 3 sınıflı ve daha dengeli önselle (en küçük sınıf 0.24) uyumlu, ama ayrı sınanmadı.

## 9. Kırmızı bayrak taraması (S / D / I)

**S — uygulama doğruluğu: bayrak yok.**
- M1–M6, T, sızıntı ve muafiyet denetimleri geçti (§1).
- Bit-bit aynı tahmin vektörü: kollar arası tek örnek var. H07T = H07 OffE k2 s0'da H07 sabit tahminci, H07T ise eğitilmiş ama çökmüş
  (olasılıklar farklı). Dejenere muafiyeti kapsamında.
- Seed-aynı test tahmini 3 durumda var: H07 offe k8 s1/s3, R offe k2 s1/s2, R offe k4 s1/s2. Hepsi dejenere (sabit/çöküş), kart muafiyeti
  kapsamında.
- Dejenere olmayan aynılık 0.

**D — davranış makul mü: 2 bayrak, ikisi de teşhis edildi.**

*D1 — A2 val aşama-3 beklenti İHLAL'i (önceden kayıtlı yön/teşhis kuralı; yeniden değerlendirme).*
- `e3-H07-val-v2` kuyruğu aşama 3'te bitti, ama **kapı raporu üretilmemiş** (`KUYRUK.done` → `kapi_raporlari: []`; `beklenti-e3-H07-val-v2-asama3.md`
  yok). Betik, beklenti dosyasının aşama-3 kurallarını (51 kural) değiştirmeden A2 koşumlarına uyguladı. **1 İHLAL** çıktı:
  `H07_setfit_emrecan_etksiz_offe_k32` ort. 0.5677 < 0.5883.
- Kural: kart "yön/teşhis (k=32): H07 − H01 ≥ −0.12; daha büyük düşüş seçim/etiket eşleme hatası olabilir → teşhis, ÖLDÜR değil".
- Hücre tavanları, K2 tavanları (en büyük +0.122 ≤ 0.15) ve tüm alt/üst sınırlar OK.
- **Hata hipotezleri ve testleri:**
  - (i) *Seçim hatası* — M1 (permüte/sabit etiket → bayt aynı) ve M2 (bağımsız kod yolu 75/75) geçti. **Reddedildi.**
  - (ii) *Etiket eşleme hatası* — ters eşleme, OFF kesinliğini önselin (0.20) altına indirirdi. H07 OffE k=32 test OFF kesinliği 0.48–0.78
    (H01: 0.36–0.47). Aynı koşumlarda tam-val Δ −2.4, test Δ −1.3. **Reddedildi.**
  - (iii) *Doğal önsel × dengeli valfs* — §8 madde 3–5 (çöküş, ρ = 0.88, OFF sayısına bağlı seed farkı). **Kanıtlandı.**
- Sonuç: meşru mekanizma; arıza yok; eşik değiştirilmedi.

*D2 — TTC H07 − R = +9.91 > kartın K2 "görülmemiş iyi" eşiği +7.0* (kart: "Test/TTC: aynı eşikler"; Pecher ve ark. 1-shot metin +7,
https://arxiv.org/html/2402.03038). Aynı koşumların TTC val'inde +8.99. Bu iki satır tek olgudur. Hücre eşikleri aşılmadı: k=2 +0.130,
k=4 +0.141 < 0.15; k=8 +0.027.
- **Hata hipotezleri ve testleri** (`ttc_H07_R_incele_teshis`):
  - (i) *Kontrol kolu bozuk (R tesisatı)*:
    - R TTC'de eksik sınıf 0, P0 sütun genişletmesi 0, n_train = k·C, `metrik_sinif_tam` = 1.
    - R val ↔ test Spearman ρ = 0.996 (val 0.706, test 0.691).
    - R kolu OffE/TSAT'ta aynı kodla beklenen yerde (R − H01 test −2.9).
    - **Reddedildi.**
  - (ii) *Etiket sızıntısı H07 seçimine*: M1'de TTC'de 2.262 etiket permüte edildi, seçimler bayt düzeyinde aynı kaldı. **Reddedildi.**
  - (iii) *Yakın kopya*: YK-hariç +9.57 (fark −0.34). **Reddedildi.**
  - (iv) *Test artefaktı*: val'de aynı büyüklük (+8.99). **Reddedildi.**
  - (v) *Sınıf dengesizliği + tipiklik (meşru mekanizma)*:
    - Tek-örnekli sınıfların F1'i R'de 0.26, H07'de 0.47. 3–4 örnekli sınıflar R'de 0.67, H07'de 0.82.
    - k ≤ 4'te tek-örnekli sınıf sayısı test F1 ile Spearman ρ = −0.74 (p = 2e-4) ilişkili. Ortalama tek-örnekli sınıf sayısı k=2'de H07 1.6,
      R 2.2; k=4'te ikisinde de 0.
    - Seçilen belgelerin kendi sınıf merkezine kosinüsü (tipiklik) H07'de 0.62, R'de 0.57–0.58. Bu ölçümde etiket yalnız analizde okundu.
    - OLS (k ≤ 4, n=20, tanımlayıcı): tek-örnekli sınıf sayısı ayarlandıktan sonra H07 kol katsayısı +10.4 puan, entropi ayarıyla +6.5.
    - **Kısmen açıklandı.** k=4'te tek-örnekli sınıf yokken kalan +14 puanlık fark tipiklikle uyumlu (Hacohen ve ark. 2022, düşük bütçede tipik
      örnek seçimi; https://proceedings.mlr.press/v162/hacohen22a.html). Nedensellik sınanmadı.
- **I-aşırı etki / I-temel çizgi patolojisi değerlendirmesi:**
  - Kazanç, kalibre edilmemiş bir kontrol koluna göredir. R, TTC k ≤ 8'de kök rakibin **−15.8** puan altında (14/15).
  - Kalibre tabanlara karşı H07 geride: kök'e −2.9, H04'e −5.1.
  - Makalede "+9.9" tek başına yazılamaz. Yazım şöyle olmalı: "eşit gerçek bütçede rastgele etiketsiz seçime karşı +9.9; bu kontrol kolunun
    kendisi tabakalı köke göre −15.8 geride; kalibre tabanlara göre H07 geride".
  - Bayrak kayıtlı kalır. Karar etkisi yoktur, TTC tanımlayıcıdır.

**I — iddia dürüstlüğü:**
- **I-bedel.** OffE testinde H07'nin makro-F1 yakınlığı OFF'u kaçırmasıyla birlikte geliyor: tahmin-OFF 0.10 / 0.51 / 0.20 (H07 / H01 /
  gerçek), OFF F1 0.185 / 0.419, 18/25 çöküş. Makale bunu yan yana vermelidir.
- ECE H07'de daha düşük: 0.229, H01'de 0.267 (p_iki 0.008).
- TSAT notr F1 H07'de 0.204, H01'de 0.297 (p_iki 0.007).
- **I-dejenere birim.** Sabit tahminciler OffE'de H07'de 2, R'de 4 koşum (test 50'nin içinde). Çöken (>%90) koşumlar testte OffE'de H07 18,
  R 22, H01 0. §8 madde 6 ayrıştırması raporlanır.
- **I-eşleştirme tabanı.** Tüm karşılaştırmalar tam kesişimde: 50 / 15 / 25.
- H07T yalnız tetiklenen üçlülerde koşuldu. Ötekiler tanım gereği H07'dir (`t_ayni=1`) ve öyle doldurulur. Bu kural CSV'de etiketli.
- **Çoğunluk sabitinin altında kalan test koşumları** (tanımlayıcı): H01 3, H07 1, R 2, H07T 1, kök 2, H04 4. Doğal önselli OffE testinde
  tabakalı eğitimin OFF aşırı tahmini nedeniyle.
- **Şans altı** (en kötü sabit tahmincinin altı): 0.
- **SOTA tavanı** (OffE ≥ 0.80 / TSAT ≥ 0.70, tüm kollar, val ve test): 0.

## 10. Sonuç cümleleri (raporlama planı madde 5; önceden sabit eşleme)

- **K1 (ÖLDÜR):** "Etiketsiz seçim (H07), tabakalı rastgeleyi (H01) nominal eşit bütçede geçemedi: val (dengeli valfs) Δ = −11.03 puan,
  GA %95 [−13.41, −8.59], tek yönlü Wilcoxon p = 1 (K1 ÖLDÜR, keşifsel)."
- **K2 (ÖLDÜR → ablasyon satırındaki ikinci cümle):** "Seçimin değeri etiketli havuza bağlı (P-002 doğrulandı)." Val sayıları: Δ = +3.51,
  GA %95 [+0.74, +6.45], p = 0.063.
  - *Not (I):* GA sıfırı içermiyor, ama kart kuralı tek yönlü Wilcoxon'dur. GA bilgi olarak verilir, karar etiketi değişmez.
- **valfs ↔ test (ayrı cümle):** "Dengeli valfs ile doğal önselli test ayrışıyor. H07 − H01 farkı valfs'te −11.03, tam val'de −2.18, testte
  −1.12 puan (GA %95 [−2.69, +0.44], iki yönlü p = 0.553). H07 − R testte +1.79 puan (GA %95 [−0.27, +3.86], tek yönlü p = 0.055).
  Fark büyük ölçüde doğal önselli eğitim kümesinin dengeli ölçümde çökmesinden kaynaklanıyor (OffE'de 13/23 eğitilmiş koşum). Testte H07 OFF'u
  az tahmin ediyor, H01 ise aşırı tahmin ediyor. Test tanımlayıcıdır ve kararlar değişmez."

## 11. Kart başına karar satırı (tur tahlili biçimi)

| kart | ölçüm okuması | bayrak | karar (betik, A2) | öğrenilen |
|---|---|---|---|---|
| H07 K1 | val −11.03 [−13.41, −8.59], 50/50, p = 1; test −1.12 (ns) | D1 (teşhis: meşru) | **ÖLDÜR** (değişmez) | Etiket görmeyen seçim doğal önseli eğitime taşır. Dengeli ölçümde azınlık sınıf çöker (OffE 13/23); doğal önselli testte kayıp ≈ 1 puana iner |
| H07 K2 | val +3.51 [+0.74, +6.45], p = 0.063; test +1.79 (p 0.055); TTC +9.91 | D2 (TTC; teşhis: kısmen meşru, kontrol kolu patolojik) | **ÖLDÜR** (değişmez) → "P-002 doğrulandı" | Eşit gerçek bütçede kümeleme OffE/TSAT'ta ayırt edilemez. Konu kümeli TTC'de rastgeleye karşı büyük, kalibre tabanlara karşı negatif |

## 12. Sonraki adım ve bütçe görüşü

- **Kalan E3 bütçesi ≈ 1.1 sa** (14.87 / 16). Kart kapsamında koşulmamış satır yok. Kart A3/A4'ün tamamı koşuldu, kırpma uygulanmadı.
- **Öneri (kullanıcı kararı):** Yeni E3 koşumu gerekmiyor. Anlatı (D6 + §8 mekanizması) mevcut sayılarla tam.
  - Mekanizmayı nedensel sınamak isteniyorsa (`class_weight="balanced"` LR başlığı ya da kart ablasyonu (d) "aşırı kümeleme") bu **yeni kart
    (H07b)** gerektirir. Keşifsel bütçenin geri kalanından karşılanır. Ana sistem yine değişmez.
- **Orkestratöre açık işler:**
  1. `beklenti_kontrol.py --kuyruk e3-H07-val-v2 --asama 3` resmî kapı raporu üretilmemiş. Koşulursa §9-D1'deki tek İHLAL'i vermesi beklenir.
     Teşhis bu belgededir.
  2. Günlük arıza tablosuna satır önerileri:
     - `| 2026-10-24 | e3-H07-val-v2 aşama-3 kapı raporu yoktu; yeniden değerlendirme 1 İHLAL (H07 offe k32 yön/teşhis 0.568 < 0.588) | teşhis: doğal önsel × dengeli valfs çöküşü (13/23), seçim/eşleme hatası reddedildi; eşik değişmedi | tahlil-e3-H07.md §9-D1 |`
     - `| 2026-10-24 | İNCELE: TTC H07−R +9.91 > +7 (K2 eşiği) | tesisat/sızıntı/YK/test-artefaktı reddedildi; R kontrol kolu kök'e −15.8 (I-temel çizgi patolojisi); karar etkisi yok | tahlil-e3-H07.md §9-D2 |`
  3. Kart Sonuç bölümü dolduruldu (yeni sha aşağıda / dönüş mesajında).
- **Sınırlılıklar (makale için):**
  - Test bir kez koşuldu; n = 5 seed.
  - TTC'de H01 yok (kart D5). TTC'de R yalnız k ≤ 8.
  - H07 − kök farkında gövde karışıklığı var.
  - H07T tanımı gereği eşit bütçe değildir.
  - Tüm koşumlar yerel GTX 1650'de yapıldı.
  - (d) ve (a) öngörülerinin bölme/okuma belirsizliği beyan edildi.
