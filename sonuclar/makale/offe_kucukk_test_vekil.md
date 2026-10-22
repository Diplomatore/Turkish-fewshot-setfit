# OffE k≤4 mekanizması — geometri vekili TEST üzerinde

**ETİKET: AÇIKLAYICI — post-hoc, ÖN-KAYITSIZ.** Bu analiz test kilidi açıldıktan sonra (2026-10-04) tasarlandı. Test'e yeni tahmin üretilmedi, yalnız mevcut `preds_test.jsonl` okundu. Sonuç bir hipotez testi değildir; yalnız val'de bulunan mekanizmanın testte de görünüp görünmediğini betimler.

*Betik: `scripts/makale_offe_vekil_test.py` (makale için sonradan eklendi, 2026-10-04). Veri: `offe_kucukk_test_vekil.csv`.*

## Yöntem
- **Vekil:** tahlil-tur2 §4c ile aynı tanımı kullanır. Her koşumun k-shot örneklerinden kolun kendi ön-eğitimli uzayında sınıf merkezleri alınır (EB: rastgele k-shot + mmpnet; H04: k-means k-shot + emrecan). Önbellekteki 2981 OffE train metni en yakın merkeze atanır ve OFF'a atanan pay hesaplanır. Vekil yalnız train metninden gelir; koşumdan, val'den ve testten bağımsızdır.
- **Denetimler:** Vekil `tur2_offe_kucukk.csv` değerleriyle bağımsız olarak yeniden hesaplandı (en büyük fark 4.3e-06). Test koşumlarının k-shot'u val koşumlarınınkiyle 20/20 aynı.
- **Gözlenen:** Test tahmin-OFF oranı ve çöküş (>%90 tek sınıf), `hata_kirilim_kazanan.olc` tanımıyla hesaplandı. Test ve tam val doğal önsellidir (test %20,3 OFF); val_fewshot dengelidir. Spearman sıra tabanlı olduğu için düzey farkından etkilenmez.
- **Sınır:** Testte yalnız iki kol var (EB, H04). Val'deki ρ=0,82 dört kolla hesaplanmıştı (EB, H01, H02, H04). H01 ve H02'nin test tahmini yok ve test-bir-kez ön-kaydı gereği üretilmedi. Bu yüzden iki kollu test ρ'su val'deki dört kollu ρ ile doğrudan karşılaştırılamaz. Karşılaştırma için aynı iki kolun val ρ'su yan yana verilir.

## Hüküm ölçütü (betikte sonuç görülmeden sabitlendi)
- **DESTEK:** ρ_test(k≤4, n=20) ≥ 0.5, p < 0.05 ve testteki her OFF-çöküşünde vekil > 0.68
- **ZAYIF:** 0 < ρ < 0,5, ya da p ≥ 0,05, ya da vekili ≤ 0,68 olan bir çöküş var
- **DESTEK YOK:** ρ ≤ 0

## Sonuç: Spearman ρ (vekil ↔ gözlenen tahmin-OFF)

| kapsam | n | ρ test (p) | ρ val tam (p) | ρ val_fewshot (p) | ρ vekil↔test makro-F1 (p) | test çöküşü: n, vekilleri | vekil>0,68: n / test çöküşü | hüküm (test) |
|---|---|---|---|---|---|---|---|---|
| k=2, EB+H04 | 10 | 0.939 (5.5e-05) | 0.952 (2.3e-05) | 0.954 (1.8e-05) | -0.964 (7.3e-06) | 3, [0.846, 0.968, 0.713] | 5 / 3 | DESTEK |
| k≤4, EB+H04 | 20 | 0.881 (2.9e-07) | 0.896 (9e-08) | 0.877 (3.9e-07) | -0.758 (0.00011) | 3, [0.846, 0.968, 0.713] | 8 / 3 | DESTEK |
| k≤4, yalnız H04 | 10 | 0.903 (0.00034) | 0.903 (0.00034) | 0.952 (2.3e-05) | -0.745 (0.013) | 2, [0.846, 0.713] | 4 / 2 | (bilgi) |
| k≤4, yalnız EB | 10 | 0.952 (2.3e-05) | 0.952 (2.3e-05) | 0.875 (0.00091) | -0.915 (0.0002) | 1, [0.968] | 4 / 1 | (bilgi) |

Val referansı (dört kol, valfs tahmin-OFF; `tur2_ozet.json`): k=2 ρ = 0.821 (n=20, p=9.2e-06); k≤4 ρ = 0.645 (n=40, p=7.1e-06).

## Seed düzeyi (k≤4)

| k | seed | kol | vekil | test tahmin-OFF | test çöküş | test makro-F1 | val tahmin-OFF | valfs tahmin-OFF |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | EB | 0.261 | 0.298 | 0 | 0.549 | 0.283 | 0.380 |
| 2 | 0 | H04 | 0.628 | 0.493 | 0 | 0.466 | 0.515 | 0.540 |
| 2 | 1 | EB | 0.426 | 0.278 | 0 | 0.548 | 0.262 | 0.325 |
| 2 | 1 | H04 | 0.581 | 0.476 | 0 | 0.528 | 0.467 | 0.530 |
| 2 | 2 | EB | 0.603 | 0.509 | 0 | 0.512 | 0.498 | 0.565 |
| 2 | 2 | H04 | 0.846 | 0.961 | 1 | 0.208 | 0.949 | 0.965 |
| 2 | 3 | EB | 0.968 | 0.982 | 1 | 0.193 | 0.981 | 0.985 |
| 2 | 3 | H04 | 0.713 | 0.925 | 1 | 0.239 | 0.914 | 0.925 |
| 2 | 4 | EB | 0.889 | 0.862 | 0 | 0.319 | 0.870 | 0.925 |
| 2 | 4 | H04 | 0.688 | 0.722 | 0 | 0.406 | 0.737 | 0.795 |
| 4 | 0 | EB | 0.273 | 0.248 | 0 | 0.569 | 0.250 | 0.325 |
| 4 | 0 | H04 | 0.637 | 0.221 | 0 | 0.615 | 0.248 | 0.305 |
| 4 | 1 | EB | 0.241 | 0.231 | 0 | 0.575 | 0.220 | 0.240 |
| 4 | 1 | H04 | 0.672 | 0.526 | 0 | 0.527 | 0.534 | 0.645 |
| 4 | 2 | EB | 0.579 | 0.344 | 0 | 0.465 | 0.344 | 0.280 |
| 4 | 2 | H04 | 0.544 | 0.337 | 0 | 0.522 | 0.329 | 0.260 |
| 4 | 3 | EB | 0.850 | 0.613 | 0 | 0.480 | 0.601 | 0.630 |
| 4 | 3 | H04 | 0.656 | 0.589 | 0 | 0.467 | 0.597 | 0.630 |
| 4 | 4 | EB | 0.785 | 0.660 | 0 | 0.482 | 0.646 | 0.715 |
| 4 | 4 | H04 | 0.715 | 0.740 | 0 | 0.436 | 0.747 | 0.855 |

## Okuma (sayılardan, ölçüte göre)
- **Ana hüküm (k≤4, EB+H04, n=20): DESTEK.** ρ_test = 0.881 (p = 2.9e-07). Aynı iki kolun val ρ'su: tam val 0.896, val_fewshot 0.877.
- Test çöküşleri (k≤4): 3; vekilleri [0.846, 0.968, 0.713]; vekili > 0,68 olan 8 koşumun 3'ü testte çöktü (eşik gerekli görünüyor, yeterli değil).
- k=2 (n=10): ρ_test = 0.939 (p = 5.5e-05); etiket DESTEK. Test çöküşleri: 3; vekilleri [0.846, 0.968, 0.713].
- Makaleye dil önerisi: "Yalnız train metninden hesaplanan eğitim öncesi geometri vekili, aynı modellerin test bölmesindeki tahmin-OFF oranını da sıralıyor (açıklayıcı, post-hoc; test modelleri val modelleriyle aynı olduğundan bağımsız doğrulama değildir)."
- **Önemli sınır (yorumu şişirmemek için):** Test koşumları val koşumlarıyla aynı seed'le yeniden eğitilmiş ve val'i bit-bit üretmiş modellerdir; yani test ve val aynı modelin iki değerlendirme kümesidir. Aynı 20 koşumda tam val tahmin-OFF ile test tahmin-OFF arasındaki ρ = 0.997. Bu nedenle testteki yüksek ρ, mekanizmanın **bağımsız bir doğrulaması değildir**. Gösterdiği şey şudur: vekilin işaret ettiği OFF-yatkınlığı val'e özgü bir örnekleme artefaktı değildir, aynı modeller ikinci bir tutulmuş kümede de aynı davranışı gösterir. Ayrıca 0,68 eşiği val çöküşlerine bakılarak post-hoc seçilmişti. Nedensellik (gövde × örnek eşleşmesi → OFF-çöküşü) ancak müdahaleli bir deneyle sınanabilir; bu deneyde yapılmadı.
- Bu analiz dört kollu val ρ'sunun yerine geçmez. Kol içi satırlar (n=10) yalnız bilgi amaçlıdır.
