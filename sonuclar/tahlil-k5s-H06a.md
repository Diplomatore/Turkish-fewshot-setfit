# E2 Tahlili — H06a-K5S (keşifsel test; K5 sonrası, koşumdan önce yazılmış kart)

*deney-tahlilci (mod 2, keşifsel kart) · 2026-10-23 · yalnız CPU (`CUDA_VISIBLE_DEVICES=""`, ≤2 thread). GPU'ya dokunulmadı.
Kart `hipotezler/H06a-K5S.md` (analiz anında sha `aa191464…`). Kartın "Raporlama planı" (madde 1–9) aynen uygulandı. Plan dışı her sayı
**[plan dışı, tanımlayıcı]** etiketini taşır.*

> **Ana sistem H04_setfit_emrecan_h02sec'tir ve değişmez** (konu.md TARİHLİ EK 2026-10-22, E2). Bu belge karar vermez, H06a'yı
> seçmez. Sonuçları ve kart beklentisiyle karşılaştırmayı raporlar.

**Tekrar üretim.** `CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/k5s_h06a_analiz.py`
(≈2 dk; betik sha `9cbafcea…`). Çıktılar:
- `sonuclar/k5s_h06a_ozet.json` (sha `5d7780f5…`; makine-okur, tüm maddeler)
- `sonuclar/k5s_h06a_hucre.csv` (15 hücre)
- `sonuclar/k5s_h06a_kosum.csv` (75 üçlü; koşum id'leri, val referansı)

İkincil ölçüler `hata_kirilim_kazanan.olc` tanımlarıyla hesaplandı (URL, notr, ECE 15 kutu, çöküş). TTC val koşumları için `k5_ttc_karar.topla` kullanıldı.

---

## 0. Ön-denetimler (kart D1–D5 + yeniden hesap) — hepsi GEÇTİ

| Denetim | Sonuç |
|---|---|
| S0 sayım | 225 test koşumu: H06a / H04 / kök SetFit-mmpnet (EB) 75'er, (set, k, seed) tekil ve tam. **Dışlanan:** `20261022-182743_test_H06a…offe_k16_s4` (rc = 98, metrik yok; yerine v2 koşumu `20261022-184745_…offe_k16_s4`; bkz. `teshis-k5s-offe-tsat-asama3.md`) |
| D1 bit-bit | OffE/TSAT 50/50: `val_bitbit = 1`. Ayrıca val/valfs makro-F1 ve doğrulukta test = K4 referansı = kendi `metrics.json` (Python `==`). Referanslar `karar-H06a.md`'deki 50 koşum ve tekil |
| D2 seçim dosyası | OffE/TSAT 50/50 `secim_sha256` = K4 referansı. TTC 25/25: `secim_sha_ozet_ayni = 1`, sha = `_ozet.json` = dosyanın sha256'sı. Bağımsız yeniden seçim 25/25 (kuyruk kapısı, `d2_dogrulama_sha256`) |
| D3 TTC kontrol | `20261022-190419_kontrol_K5S_H06a_ilkk_mmpnet_ttc_k2_s0`: val = K3 `baseline_setfit_mmpnet_ttc_k2_s0`. Test tahmin ve olasılık vektörü = `20261003-105133_test_baseline_setfit_mmpnet_ttc_k2_s0` (340/340, `==`) |
| D4 | `gpu_tasma = 0`, 75/75 |
| D5 bütçe | E2 toplamı ≈ **8.80 sa**. Geçerli tavan 9.0 sa: konu.md TARİHLİ EK 2026-10-22 ~17:30, TTC kuyruğu başlamadan önce yazıldı. Kartın kendi tavanı 7.5 sa; bunu aşan **5 koşum** var (TTC s4 satırı). Sarı not S4 |
| Yeniden hesap | 225/225 test makro-F1 ve doğruluk `preds_test.jsonl`'den == `metrics_test`. Test id/y her sette ortak. n_test 3528 / 593 / 340. TTC H06a val = valfs, `kisaltilmis = 0` |
| YK alt kümeleri | Test 3504 / 577 / 302, TTC val 303 (ön-kayıtlı boyutlar) |
| Plasebo | H06a tahmin vektörü H04 ile aynı: **0/75**. Hiçbir hücrede seed'ler arası aynı değer yok |
| Yeniden üretim | Madde 8'de H04 vs EB, ana tablo (`k5_test_ozet.json`) ile Δ, W ve GA'da birebir aynı çıktı |

---

## 1. Ana analiz (P1) — OffE + TSAT, 50 eşleştirilmiş üçlü, d = test makro-F1(H06a) − test makro-F1(H04)

| ölçü | değer |
|---|---|
| H06a, Δ_5k ortalaması (2 set × 5 k) | 0.5443 |
| H04 (aynı üçlüler) | 0.5346 |
| **Δ_5k = ort(d_i)** | **+0.97 puan** |
| Hücre-tabakalı bootstrap GA %95 (B = 10 000, `default_rng(0)`) | **[−0.61, +2.61]** |
| Hodges–Lehmann / medyan | +0.33 / +0.21 |
| d > 0 / < 0 / = 0 | 28 / 22 / 0 |
| Wilcoxon tek yönlü (greater) | W = 690, **p = 0.309** |
| Wilcoxon iki yönlü | **p = 0.619** |

## 2. Set düzeyi (iki yönlü Wilcoxon, üç test üzerinden Holm; tanımlayıcı)

| set | n | Δ (puan) | HL | +/− | p iki yönlü | p Holm | GA %95 hücre-tabakalı **[plan dışı, tanımlayıcı]** |
|---|---|---|---|---|---|---|---|
| OffE | 25 | **+2.46** | +1.49 | 14/11 | 0.381 | 0.762 | [−0.31, +5.40] |
| TSAT | 25 | **−0.52** | −0.14 | 14/11 | 0.874 | 0.874 | [−1.99, +0.88] |
| TTC | 25 | **+1.01** | +0.90 | 15/10 | 0.052 | 0.155 | [+0.29, +1.73] |

TTC'de bootstrap GA sıfırı dışlıyor, Wilcoxon ise p = 0.052. İki gösterge birbirine yakın ama aynı yöne bakmıyor. Bu yüzden TTC farkı
"zayıf, tutarlı yönlü" diye okunmalı, anlamlı diye okunmamalı. Holm sonrası hiçbir set ayrışmıyor.

## 3. Hücre tablosu (15 hücre, n = 5; hücre kararı yok)

Test makro-F1, 5 seed ortalaması. Δ ve d puan cinsinden. Val Δ'ları aynı koşumların val çıktısından (OffE/TSAT'ta K4 referansıyla bit-bit aynı).

| set | k | H04 | H06a | **Δ** | d (s0…s4) | d>0 | valfs Δ | tam-val Δ |
|---|---|---|---|---|---|---|---|---|
| OffE | 2 | 0.369 | 0.530 | **+16.1** | +15.4, +3.8, +35.0, +10.5, +15.7 | 5/5 | +11.4 | +14.6 |
| OffE | 4 | 0.513 | 0.495 | −1.8 | −8.9, +1.8, −6.8, +4.2, +0.6 | 3/5 | +1.0 | −1.7 |
| OffE | 8 | 0.638 | 0.592 | **−4.6** | −6.0, +9.6, −16.7, −9.6, −0.1 | 1/5 | +1.9 | −4.3 |
| OffE | 16 | 0.649 | 0.671 | +2.2 | −4.4, −4.0, +13.8, +0.9, +4.4 | 3/5 | +2.6 | +2.4 |
| OffE | 32 | 0.690 | 0.694 | +0.4 | +2.2, +7.0, −1.4, −2.1, −3.5 | 2/5 | +1.4 | +0.3 |
| TSAT | 2 | 0.422 | 0.428 | +0.6 | −2.1, −7.3, +2.5, +5.4, +4.4 | 3/5 | +2.9 | +0.2 |
| TSAT | 4 | 0.487 | 0.474 | −1.3 | +1.0, −9.5, −2.3, +4.0, +0.3 | 3/5 | +2.4 | +2.1 |
| TSAT | 8 | 0.519 | 0.487 | **−3.2** | −7.7, −4.8, +2.4, −6.3, +0.2 | 2/5 | −3.0 | −2.6 |
| TSAT | 16 | 0.527 | 0.530 | **+0.3** | −2.6, +0.1, +0.1, +2.3, +1.4 | 4/5 | −4.6 | −3.6 |
| TSAT | 32 | 0.531 | 0.542 | +1.1 | −0.1, −0.4, +6.0, −1.9, +1.8 | 2/5 | +1.5 | +1.0 |
| TTC | 2 | 0.794 | 0.801 | +0.6 | −0.2, +3.9, +5.6, −1.3, −4.8 | 2/5 | +3.5 | +3.5 |
| TTC | 4 | 0.881 | 0.914 | **+3.4** | +4.7, +3.9, +2.8, +1.3, +4.1 | 5/5 | +3.3 | +3.3 |
| TTC | 8 | 0.935 | 0.943 | +0.8 | +2.1, +0.3, +0.1, +0.9, +0.4 | 5/5 | +0.3 | +0.3 |
| TTC | 16 | 0.955 | 0.955 | +0.05 | +2.0, −0.3, −0.6, −0.9, −0.0 | 1/5 | −0.4 | −0.4 |
| TTC | 32 | 0.954 | 0.956 | +0.2 | −0.0, −0.3, +0.6, +1.2, −0.2 | 2/5 | +0.7 | +0.7 |

TTC'de valfs = tam-val. Hücre std'leri `k5s_h06a_hucre.csv`'de.

## 4. OffE k=2 özel analizi (TANIMLAYICI; kart kirlenme notu: doğrulayıcı kanıt sayılmaz)

**Seed tablosu.** Her hücrede test makro-F1 (tahmin-OFF payı) verilir. Testin doğal OFF önseli 0.203, valfs'te doğru oran 0.50.
★ = çöküş (tahminlerin > %90'ı tek sınıf).

| seed | kök EB test | H04 test | **H06a test** | kök EB valfs | H04 valfs | H06a valfs | d test | d valfs | d tam-val |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.549 (0.30) | 0.466 (0.49) | **0.620** (0.33) | 0.574 (0.38) | 0.519 (0.54) | 0.612 (0.415) | +15.4 | +9.3 | +13.8 |
| 1 | 0.548 (0.28) | 0.528 (0.48) | 0.566 (0.44) | 0.427 (0.325) | 0.620 (0.53) | 0.609 (0.625) | +3.8 | −1.1 | +1.1 |
| 2 | 0.512 (0.51) | **0.208 ★ (0.96)** | 0.558 (0.37) | 0.573 (0.565) | 0.368 ★ (0.965) | 0.623 (0.36) | **+35.0** | +25.4 | +33.7 |
| 3 | **0.193 ★ (0.98)** | **0.239 ★ (0.93)** | 0.345 (0.83) | 0.353 ★ (0.985) | 0.384 ★ (0.925) | 0.475 (0.865) | +10.5 | +9.1 | +7.9 |
| 4 | 0.319 (0.86) | 0.406 (0.72) | **0.563** (0.38) | 0.420 ★ (0.925) | 0.491 (0.795) | 0.633 (0.425) | +15.7 | +14.2 | +16.8 |
| hücre | 0.424 | 0.369 | **0.530** | 0.470 | 0.476 | 0.590 | **+16.1** | +11.4 | +14.6 |

- **Çöküş sayısı (test):** H04 **2/5** (s2, s3). H06a **0/5**; en yüksek baskın pay s3'te 0.83 (val'de 0.865). Kök EB 1/5 (s3).
- **Val ↔ test:** çöküş deseni seed seed aynı. H04'ün çöken seed'leri testte de çöküyor, H06a hiçbirinde çökmüyor. Kök EB'nin s4'ü valfs'te ★ (0.925), testte 0.86 (eşiğin altında).
  Bu tablo, val'deki determinizm bulgusunun (günlük 02:04) test örnekleminde yinelendiğini gösteriyor.
- Tüm koşumlarda çöküş: H06a 0/75. H04 2/75 (ikisi de OffE k=2). EB 1/75.

**"Kötü-5 hariç" dilimi** (val'de tanımlı: OffE k2 s2/s3/s4, k4 s2/s4; testte yeniden tanımlanmadı):

| dilim | n | Δ (puan) | HL | +/− | Wilcoxon tek yönlü | iki yönlü / GA **[plan dışı, tanımlayıcı]** |
|---|---|---|---|---|---|---|
| Kötü-5 hariç | 45 | **−0.14** | −0.04 | 24/21 | W = 513, **p = 0.522** | p = 0.964 · GA [−1.62, +1.37] |
| Yalnız kötü-5 (d'ler) | 5 | — | — | 4/1 | — | k2 s2 +35.0 · k2 s3 +10.5 · k2 s4 +15.7 · k4 s2 −6.8 · k4 s4 +0.6 |

**Okuma.** P1'deki +0.97 puanın tamamı, val'de önceden tanımlanmış kötü-5 üçlüsünden geliyor. Bu beş üçlü çıkarılınca fark sıfır
(−0.14, p = 0.52). Test, val'deki tabloyu yineledi: H06a'nın H04'e üstünlüğü **çöküş onarımıdır**, genel bir düzey kazancı değildir.

## 5. Yakın-kopya duyarlılığı (preds'ten, yeniden koşum yok)

| alt küme | n belge | Δ_YK-hariç | Δ_tam | fark | +/− | p tek / iki yönlü | GA %95 |
|---|---|---|---|---|---|---|---|
| OffE test | 3504 | +2.47 | +2.46 | +0.01 | 14/11 | 0.190 / 0.381 | [−0.29, +5.40] |
| TSAT test | 577 | −0.45 | −0.52 | +0.07 | 13/12 | 0.563 / 0.895 | [−1.87, +0.92] |
| **TTC test** | 302 | **+1.19** | +1.01 | **+0.18** | 16/9 | 0.009 / 0.017 | [+0.32, +1.98] |
| **TTC val** | 303 | +1.46 | +1.49 | −0.03 | 17/8 | 0.007 / 0.014 | [+0.77, +2.16] |

Öngörü |Δ_YK − Δ_tam| ≤ 1.0 (TTC): **TUTTU**. Fark test için +0.18, val için −0.03. Yakın kopyalar iki sisteme eşit yarıyor.
Not: TTC test YK-hariç alt kümesinde iki yönlü p = 0.017. Tam testte p = 0.052. Fark, 38 belgenin çıkarılmasının yarattığı küçük bir
oynamadır. Ön-kayıtlı birincil sayı tam testtir.

## 6. Val → test tutarlılığı

| ölçü | değer | öngörü | hüküm |
|---|---|---|---|
| 10 OffE/TSAT hücresinde tam-val Δ ↔ test Δ, Spearman ρ | **0.806** (p = 0.005); aynı işaret 8/10 | ρ ≥ 0.5 | **TUTTU** |
| Aynı, valfs Δ ↔ test Δ **[plan dışı, tanımlayıcı]** | ρ = 0.588 (p = 0.074) | — | Tam-val daha iyi çıpa (kartın seçimi doğrulandı) |
| OffE+TSAT 5k: valfs Δ → tam-val Δ → test Δ | +1.74 → +0.84 → **+0.97** | Merkez +0.6 (tam-val küçültmesi) | Test, tam-val çıpasına yakın |
| TTC 5k: val Δ → test Δ | +1.49 → +1.01 | — | Yön korunuyor, %32 küçülme |

TTC hücreleri, val Δ → test Δ: k2 +3.5 → +0.6 · k4 +3.3 → +3.4 · k8 +0.3 → +0.8 · k16 −0.4 → +0.05 · k32 +0.7 → +0.2.
Val'deki TTC k=2 farkı testte büyük ölçüde kayboldu (2/5 seed pozitif). k=4 farkı birebir korundu (5/5).

Uyumsuz iki hücre: **TSAT k=16** (val −3.6 → test +0.3) ve TSAT k=4 (val +2.1 → test −1.3).

## 7. TTC val (aynı koşumların val çıktısı) — ön-kayıt madde 3 kuralı, TANIMLAYICI (K5 kararı değildir)

| ölçü | değer |
|---|---|
| H06a TTC val, beş k ortalaması | 0.9148 |
| Kök `baseline_setfit_mmpnet_ttc` (K5 val koşumları, 25; test koşumlarının val'iyle `==`) | 0.8717 |
| **Δ_5k (H06a − kök)** | **+4.30 puan**, 24/1, W = 314, tek yönlü p = 2e-6 → **"genelleşti" (tanımlayıcı)** |
| Karşılaştırma: H04, aynı kural (`karar-K5-ttc.md`) | +2.82 puan, p = 7.3e-4 |
| **H06a − H04, TTC val** | **+1.49 puan**, 18/7, iki yönlü p = 0.009 **[p plan dışı, tanımlayıcı]** |
| YK-hariç TTC val, H06a − kök **[plan dışı, tanımlayıcı]** | +4.28 (Δ_5k), tek yönlü p = 2e-6 |

Hücreler (val, kök / H04 / H06a): k2 0.758 / 0.782 / 0.817 · k4 0.869 / 0.874 / 0.907 · k8 0.900 / 0.932 / 0.935 ·
k16 0.905 / 0.954 / 0.950 · k32 0.927 / 0.957 / 0.965.

## 8. Kök rakibe karşı konum (ana tablo biçimi: tek yönlü Wilcoxon, set-tabakalı GA B = 10 000 rng 20261003; Holm 3 set)

| kapsam | **H06a − kök** Δ | GA %95 | +/− | p tek | p Holm (3 set) | H04 − kök (ana tablo, değişmez) |
|---|---|---|---|---|---|---|
| OffE | **+7.58** | [+4.38, +10.85] | 20/5 | 1.3e-4 | 1.3e-4 | +5.12 [+0.48, +9.32] |
| TSAT | **+5.12** | [+3.20, +7.24] | 20/5 | 1.6e-5 | 4.8e-5 | +5.64 [+3.61, +8.01] |
| TTC | **+3.16** | [+1.67, +5.08] | 21/4 | 5.1e-5 | 1.0e-4 | +2.14 [+0.58, +4.17] |
| üç set (Holm dışı) | **+5.29** | [+3.93, +6.67] | 61/14 | < 1e-6 | — | +4.30 [+2.48, +6.00] |

Ana tablodaki H04 satırı **değiştirilmedi**. Sağ sütun aynı betik yoluyla yeniden üretildi ve `k5_test_ozet.json` ile birebir aynı.

## 9. Sonuç cümlesi eşlemesi (önceden sabit)

P1 iki yönlü p = 0.619 ≥ 0.05 → **"Diğer durumlar"** kalıbı:

> **"Testte H04 ile H06a ayırt edilemedi (Δ = +0.97 puan, GA %95 [−0.61, +2.61], iki yönlü Wilcoxon p = 0.619)."**

Zorunlu ek cümleler:
- **OffE k=2 kararlılık:** "OffE k=2'de H04'ün test tahminleri 5 seed'in 2'sinde çöktü (s2, s3; tahmin-OFF 0.96 / 0.93).
  H06a'da çöküş yok (0/5; en yüksek baskın pay 0.83). Hücre farkı +16.1 puan (5/5 seed pozitif). Val'de tanımlı bu beş kötü üçlü
  dışında fark yok (45 üçlü, −0.14 puan, p = 0.52)."
- **TSAT k=16 ödünleşimi:** "Val'de görülen TSAT k=16 kaybı (tam-val −3.6, valfs −4.6, 0/5) testte yinelenmedi (+0.3, 4/5 seed pozitif).
  URL'li non-positive yanlış-positive artışı ise yinelendi (k=16'da +12.2 puan, 5/5). TSAT'ta makro-F1 maliyeti testte k=8'de görüldü
  (−3.2, 2/5)."

---

## 10. Kart beklentisiyle karşılaştırma

| # | Öngörü (kart) | Ölçülen | Hüküm |
|---|---|---|---|
| P1 | Δ ∈ [−1.5, +2.5], merkez +0.6 | +0.97 [−0.61, +2.61] | **TUTTU** (merkezden +0.37) |
| P1 bilgi | Tek yönlü p < 0.05 olasılığı ≈ 0.25 | p = 0.309 | Anlamlı çıkmadı (beklenen en olası sonuç) |
| Set OffE | −0.5…+4.5, merkez +2.0 | +2.46 | **TUTTU** |
| Set TSAT | −2.5…+1.5, merkez −0.6 | −0.52 | **TUTTU** |
| OffE k=2 | [+6, +18], merkez +12 | +16.1 (5/5) | **TUTTU** (kirlenme notu: doğrulayıcı sayılmaz) |
| OffE k=8 | Δ < 0, [−7, +1] | −4.6 (1/5 pozitif) | **TUTTU** |
| **TSAT k=16** | Δ < 0, [−6, 0], en az 3/5 seed negatif | **+0.3, 1/5 negatif** | **TUTMADI** (yön ters; S1) |
| Kötü-5 hariç | −1.8…+1.2, merkez −0.3, p ≥ 0.05 | −0.14, p = 0.52 | **TUTTU** |
| TTC test | −2.0…+2.0, merkez 0 | +1.01 (p iki 0.052) | **TUTTU** (bandın içinde, merkezin +1.0 üstünde) |
| TTC k=2 | H06a ≥ H04 | 0.801 ≥ 0.794 | **TUTTU** (hücrede; seed'lerin 2/5'i) |
| **TTC val** | "genelleşti", Δ_5k +1.5…+4.0; H06a ≈ H04 | Genelleşti, **+4.30**; H06a − H04 = +1.49 (p 0.009) | **Etiket TUTTU, büyüklük TUTMADI** (bandın 0.30 üstünde; H06a > H04; S3) |
| ECE | \|Δ\| ≤ 2 puan | OffE+TSAT −0.85 (25/25, p = 0.80) · TTC −0.16 | **TUTTU** |
| OffE tahmin-OFF | H06a < H04 | 0.425 < 0.452 (12/13, p = 0.56). Fark tümüyle k=2'den (−24.8) | **TUTTU** (yön) |
| OffE k=8 tahmin-OFF | H06a > H04 | 0.449 > 0.345 (4/5) | **TUTTU** (OFF fazla tahmini testte de var, k=8 F1 kaybıyla aynı hücre) |
| TSAT URL'li FP | H06a > H04 | 0.419 vs 0.345, **+7.3 puan** (17/8, p = 0.014); URL'siz +1.0 (p = 0.54) | **TUTTU** (S2) |
| TSAT notr F1 | \|Δ\| ≤ 3 | −0.17 | **TUTTU** |
| Çöküş (OffE k=2) | H06a ≤ 1, yalnız s3 riskli | 0; s3 baskın pay 0.83 (en yüksek) | **TUTTU** |
| Seçilen OFF uzunluğu (bilgi) | Aynı dosya | H06a 144.9 / H04 116.8 karakter (ham metin; 25 koşum havuzlanmış) | Bilgi; seçim dosyası K4 ile aynı (D2) |
| Süre / bellek | H04 ile aynı ölçek | Bellek: OffE +5.7 MB, TSAT ≈ 0, TTC +0.6 MB. Süre ortalaması OffE +23.7 s, TSAT +11.5 s, TTC +101 s (p = 0.34). **[plan dışı]** OffE/TSAT'ta medyan fark +3.8 / +3.3 s. n_adim ve n_cift 25/25 aynı. Ortalama farkı iki dış etkiden geliyor: kuyruğun ilk koşumu (OffE k2 s0, 288 s ısınma) ve 18:29'dan sonra yabancı GPU işiyle çakışan s4 koşumları | **TUTTU** (ortam notuyla) |
| YK (TTC) | \|Δ_YK − Δ_tam\| ≤ 1.0 | +0.18 (val −0.03) | **TUTTU** |
| Val → test | ρ ≥ 0.5 | 0.806 | **TUTTU** |

**Bilanço:** puanlanan 19 öngörünün 17'si TUTTU. **TUTMADI 2** (biri kısmi): TSAT k=16 yönü ve TTC val büyüklüğü (H06a ≈ H04 varsayımı).
Birincil öngörü (P1) bandın içinde. Kartın tam-val çıpası (+0.84 → +0.6 küçültme) testte +0.97 ile en yakın tahmin oldu.

## 11. 2×(2−1) okuma (tanımlayıcı; H02 testte koşulmadı, sınırlılık)

| seçim uzayı × gövde | valfs (OffE+TSAT 5k) | test (OffE+TSAT 5k) |
|---|---|---|
| (mmpnet, mmpnet) H02 | 0.5697 | — (koşulmadı) |
| (mmpnet, emrecan) H04 | 0.5887 | 0.5346 |
| (emrecan, emrecan) H06a | 0.6061 | 0.5443 |

Testte iki emrecan-gövdeli hücrenin farkı +0.97 puan, ayırt edilemiyor. Seçim uzayının etkisi küçük-k OffE kararlılığında yoğunlaşıyor.

---

## 12. Kırmızı bayrak taraması (mod 2 listesi)

| Bayrak | Durum |
|---|---|
| Görülmemiş kadar iyi (P1 > +5.0; OffE k=2 hücresi > +0.20; diğer 14 hücre > +0.10; SOTA OffE ≥ 0.80 / TSAT ≥ 0.70; TTC hücresi > +0.10) | **Yok.** P1 +0.97. OffE k=2 +0.161 < +0.20; val'de +0.114 genel tavanı aşmıştı, testte kartın önceden ayarlı ayrı eşiğinin altında. Diğer hücrelerin en büyüğü TTC k4 +0.034. Mutlak en yüksek değerler OffE 0.694, TSAT 0.542 |
| Ebeveynle bit-bit aynı (plasebo) | Yok (0/75) |
| n yetersiz | Yok (5 seed/hücre; 50 + 25 üçlü) |
| İkincil metrikte bedel | **S2:** TSAT URL'li yanlış-positive +7.3 puan (p = 0.014), k=8/16'da +15.5 / +12.2. Makale gizlemez (M7). Süre farkı ortam kaynaklı (yukarıda) |
| Beklentinin tersi | **S1:** TSAT k=16 (öngörü Δ < 0, ölçülen +0.3). Arıza imzası yok: D1–D5 ve yeniden hesap temiz, val bit-bit, plasebo yok, URL-FP mekanizması testte yinelendi. Yinelenmeyen kısım makro-F1'e yansıması. Bunun nedeni ölçülmedi (plan dışı kalır). İNCELE gerekmez: kart karar vermiyor ve hücre n = 5 tanımlayıcıdır |
| **Toplam kırmızı bayrak** | **0** |

**Sarı notlar (raporlanır, sonucu değiştirmez):**
- **S1:** TSAT k=16 hücre öngörüsü yön olarak tutmadı.
- **S2:** TSAT URL'li yanlış-positive ödünleşimi testte de var (yön öngörüsü tuttu, bedel gerçek).
- **S3:** TTC'de H06a, H04'ten val'de +1.49 (p = 0.009), testte +1.01 (p = 0.052, GA [+0.29, +1.73]) yüksek. Kart "≈" bekliyordu.
  Ana sistem kararını etkilemez (test kümesine bakarak seçim yasağı). Makalede "TTC'de küçük, tutarlı yönlü fark; ayırt edilebilirlik sınırda" diye yazılmalı.
- **S4:** E2 süresi kartın 7.5 sa tavanını aştı (8.80 sa). Tavan, kullanıcının tarihli ekiyle 9.0 sa'e TTC kuyruğu başlamadan önce
  çıkarılmıştı. Kart tavanından sonra başlayan 5 TTC koşumu (seed 4) bu ek kapsamında geçerli.
- **S5 (yeniden üretilebilirlik):** `runs/` altına `test_H06a_*` koşumları eklendiği için `scripts/k5_test_tablo.py` artık D1'de
  "beklenmeyen varyant" ile DUR'a düşer. `scripts/k5_test_yk_kshot.py` ise `YONT[...]` KeyError verir. İkisi de ana tablo betiği; kod
  incelemesiyle tespit edildi, koşturulmadı. E3'ün `test_H07_*` koşumları da aynı etkiyi yapacak. Öneri (kod sahibi deney-yürütücü):
  iki betikte tanınmayan varyantı DUR yerine atlayan bir beyaz liste filtresi. Ana tablo sayıları değişmez. Bu tahlil, H04 vs kök
  karşılaştırmasını kendi yoluyla birebir yeniden üretti (madde 8).

## 13. Öneri ve bütçe görüşü

- **Sonraki adım:** bu kart için ek koşum yok (kart: "Ek koşum yok"; M9). Makale: Tartışma'daki "H06a'yı neden ana yöntem yapmadık"
  alt bölümüne §1, §2, §4 ve §8 tabloları "K5 sonrası, koşumdan önce yazılmış keşifsel ek deney" etiketiyle girer.
  TSAT URL-FP ödünleşimi (S2) ve TTC'deki küçük fark (S3) aynı alt bölümde açıkça yazılır.
- **Bütçe:** E2 kapandı, 8.80 / 9.0 sa. Keşifsel bütçenin geri kalanı E3'e (H07) ait.

## 14. Makale için tek cümle (öneri)

"Koşumdan önce yazılmış keşifsel test ekinde, k-means seçimini sınıflandırıcı gövdesinin kendi gömme uzayına taşıyan H06a ile ana
sistem H04 ayırt edilemedi (OffE+TSAT, 50 eşleştirilmiş üçlü: Δ = +0.97 puan, GA %95 [−0.61, +2.61], p = 0.62). H06a'nın tek tutarlı
farkı OffE k=2'de H04'ün iki deterministik çöküşünü gidermesiydi (çöküş 2 → 0, hücre +16.1 puan). Val'de tanımlanan bu kötü üçlüler
dışında fark yoktu (−0.14 puan), ve ana sistem ön-kayıt gereği H04 olarak kaldı."
