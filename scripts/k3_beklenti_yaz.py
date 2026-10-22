#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
k3_beklenti_yaz.py — K3 kuyruklarının ÖN-KAYITLI beklenti dosyalarını yazar
(kuyruk/k3-kapiA.beklenti.json, k3-kapiB.beklenti.json, k3-baseline.beklenti.json).
Kural türleri beklenti_kontrol.py'nin desteklediklerinden seçilir: sonlu · aralik · farkli_seedler_farkli ·
kollar_farkli · yon_vs · tavan · sure_orani · min_kosum · ikincil_aralik. 'aralik' ve 'tavan' kuralları
'varyant' alanıyla TAM varyant adına eşlenir (beklenti_kontrol.py: `if r.get("varyant") and v != r["varyant"]`).

Kuyruk başlatıldıktan sonra bu betik reddeder (M1: sonradan yazılan beklenti geçersizdir).
Şans düzeyleri val dağılımından TÜRETİLİR (data/<set>/val.jsonl).
"""
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
KAYNAK_TUNSTALL = "Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2"
SET_KISA = {"ttc3600": "ttc", "tsatweets": "tsat", "offenseval_tr": "offe"}
KLAR = [2, 4, 8, 16, 32]
# literatür tavanları (tam-veri SOTA → k-shot üst sınırı; literatur-cipa.md §5)
TAVAN = {
    "offenseval_tr": (0.80, "OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 "
                            "(Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5)"),
    "ttc3600": (0.92, "TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → "
                      "k-shot ≥0.92 sızıntı şüphesi (literatur-cipa §5)"),
    "tsatweets": (0.70, "TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 "
                        "sızıntı şüphesi (literatur-cipa §5)"),
}
SIGMA_SEED = 0.049  # SetFit N=8 bölme std ortalaması (Tunstall 2022 Tab.2 ort. ±4.9)
# egitim_sure_sn üst sınırları: duman ölçümünün ~3 katı (KURULUM.md "Ölçülen süreler")
SURE_UST = {"k3-kapiA": 900, "k3-kapiB_2": 2400, "k3-kapiB_3": 14400, "k3-baseline": 900, "k3-baseline-ttc": 6600}
TASMA = {"tur": "ikincil_aralik", "metrik": "gpu_tasma", "alt": 0, "ust": 0}  # VRAM paylaşımlı belleğe taştıysa İHLAL


def val_dagilimi(st):
    y = [json.loads(l)["label"] for l in open(WS / "data" / st / "val.jsonl", encoding="utf-8") if l.strip()]
    c = Counter(y)
    n = len(y)
    return [c[i] / n for i in range(len(c))]


def rastgele_makro_f1(pi):
    """Tek-biçimli rastgele tahminin beklenen makro-F1'i: F1_c = 2·π_c·(1/C)/(π_c+1/C)."""
    C = len(pi)
    return sum(2 * p * (1 / C) / (p + 1 / C) for p in pi) / C


def sabit_tahmin_min_makro_f1(pi):
    """En kötü sabit (tek sınıf) tahmincinin makro-F1'i: min_c [2π_c/(1+π_c)]/C — altı = anti-öğrenme (etiket kayması)."""
    C = len(pi)
    return min(2 * p / (1 + p) for p in pi) / C


def yaz(ad, B):
    bas = WS / "runs" / "kuyruklar" / f"{ad}.baslat.json"
    if bas.exists():
        raise SystemExit(f"HATA: {ad} başlatılmış — beklenti değiştirilemez (M1)")
    B["_yazildi"] = datetime.now().isoformat(timespec="seconds")
    yol = WS / "kuyruk" / f"{ad}.beklenti.json"
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_text(json.dumps(B, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"yazıldı: {yol}")


def kapiA():
    sure = {"tur": "ikincil_aralik", "metrik": "egitim_sure_sn", "alt": 1, "ust": SURE_UST["k3-kapiA"]}
    B = {
        "_aciklama": "ÖN-KAYIT (koşumdan önce). Kapı A: SetFit makale protokolü, SST-5 k=8 (+ yedek CR k=8), "
                     "paraphrase-mpnet-base-v2. Metrik resmî İngilizce TEST üzerinden rep_accuracy "
                     "(literatür değeri testte bildirildiği için; Türkçe test kilidinden bağımsız).",
        "metrik": "rep_accuracy", "yon": "max",
        "asama": {
            "1": {"aciklama": "DUMAN — 10 adım, 300 test örneği: kod yolu çalışıyor, çıktı şans üstü mü",
                  "kurallar": [
                      {"tur": "sonlu"},
                      {"tur": "aralik", "alt": 0.20, "ust": 1.0,
                       "kaynak": "SST-5 5 sınıf → tek-biçimli şans 1/C=0.20; 10 adımlık ince ayar bile donmuş "
                                 "gövde + LR (arşiv linear-probe SST-5 k=8: 36.7±2.1, setfit final_results) "
                                 "düzeyine yakın olmalı; alt sınır şans düzeyi"},
                      {"tur": "min_kosum", "n": 1}, sure]},
            "2": {"aciklama": "ÖN-UÇUŞ — R=5 (kısaltılmış: çift sayısı 1/4), seed 0-1, bütün kollar "
                              "(SST-5 makale-birebir, SST-5 TR SetFit ayarı, CR makale-birebir)",
                  "kurallar": [
                      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"},
                      {"tur": "aralik", "varyant": "kapiA_onucus_sst5_R5", "alt": 0.36, "ust": 0.46,
                       "kaynak": "SetFit yazarlarının arşivlenmiş R=5 sonuçları (rakip/setfit/final_results/setfit/"
                                 "paraphrase-mpnet-base-v2-epochs_5, SST-5 train-8-*): 10 bölme 41.38±2.97, bölme 0-1 "
                                 "38.33/42.17; tolerans 2σ/√2=0.042→0.05. Kısaltılmış eğitim için R=20 aralığı "
                                 "[0.406,0.474] yerine R=5 arşivi kullanıldı (gevşetme gerekçesi: çift sayısı 1/4)"},
                      {"tur": "aralik", "varyant": "kapiA_onucus_sst5_R5_trcfg", "alt": 0.36, "ust": 0.46,
                       "kaynak": "aynı (R=5 arşivi); TR SetFit ayarı (sözcük gömme matrisi dondurulmuş — XLM-R "
                                 "gövdesinin 4 GB'a sığması için) makale ayarıyla aynı aralıkta olmalı"},
                      {"tur": "aralik", "varyant": "kapiA_onucus_cr_R5", "alt": 0.84, "ust": 0.92,
                       "kaynak": "arşiv R=5 CR (paraphrase-mpnet-base-v2-epochs_5/SentEval-CR): 10 bölme "
                                 "88.02±2.77, bölme 0-1 89.77/89.64; tol 2σ/√2=0.039→0.04"},
                      {"tur": "yon_vs", "varyant": "kapiA_onucus_sst5_R5_trcfg", "referans": "kapiA_onucus_sst5_R5",
                       "beklenen": "+", "en_az": -0.03},
                      {"tur": "tavan", "varyant": "kapiA_onucus_sst5_R5_trcfg", "referans": "kapiA_onucus_sst5_R5",
                       "en_cok": 0.03,
                       "kaynak": "TR SetFit ayarı (dondurulmuş sözcük gömmesi) küçük bir eğitim farkıdır; aynı "
                                 "bölmelerde fark kapı toleransı 0.03'ü (Tunstall Tab.2 σ=3.0 → 2σ/√5) aşmamalı "
                                 "(yon_vs en_az=-0.03 ile birlikte |fark|≤0.03 eşdeğerlik kuralı)"},
                      TASMA,
                      {"tur": "sure_orani", "referans": "kapiA_onucus_sst5_R5", "en_cok": 3.0}, sure]},
            "3": {"aciklama": "TAM — 5 seed; kapı kararı replikasyon_kapisi.py'dedir (bu aşama kuyrukta "
                              "kapılanmaz, bilgi amaçlı)",
                  "kurallar": [
                      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"},
                      {"tur": "min_kosum", "n": 3},
                      {"tur": "aralik", "varyant": "kapiA_setfit_sst5_k8", "alt": 0.406, "ust": 0.474,
                       "kaynak": f"{KAYNAK_TUNSTALL} SST-5 N=8 43.6±3.0 + Helmeczi 2023 Tab.10 44.4±0.8 → "
                                 "[0.436,0.444] ± 0.03 (literatur-cipa §2.4 A)"},
                      {"tur": "aralik", "varyant": "kapiA_setfit_sst5_k8_trcfg", "alt": 0.406, "ust": 0.474,
                       "kaynak": "aynı (kapı A aralığı); TR SetFit ayarının (dondurulmuş gömme) kapıyı geçmesi Türkçe "
                                 "SetFit kod yolunu doğrular"},
                      {"tur": "aralik", "varyant": "kapiA2_setfit_cr_k8", "alt": 0.865, "ust": 0.905,
                       "kaynak": f"{KAYNAK_TUNSTALL} CR N=8 88.5±1.9 → ±0.02 (literatur-cipa §2.4 A2)"},
                      sure]},
        },
    }
    yaz("k3-kapiA", B)


def kapiB():
    pi = val_dagilimi("offenseval_tr")
    B = {
        "_aciklama": "ÖN-KAYIT. Kapı B: BERTurk tam-veri FT, OffensEval-TR. Aşama 1-2'de TEST OKUNMAZ (metrik val "
                     "makro-F1); aşama 3'te resmî test rep_macro_f1 (belgeli test istisnası) — kapı kararı "
                     "replikasyon_kapisi.py --metrik rep_macro_f1 ile.",
        "metrik": "val_macro_f1", "yon": "max",
        "asama": {
            "1": {"aciklama": "DUMAN — 2.000 tweet, 1 epoch, 500 val",
                  "kurallar": [{"tur": "sonlu"},
                               {"tur": "aralik", "alt": round(sabit_tahmin_min_makro_f1(pi), 4), "ust": 1.0,
                                "kaynak": "alt: en kötü sabit tahmincinin makro-F1'i (val dağılımından türetildi; "
                                          "altı = etiket kayması); 63 adımlık duman için şans üstü şartı konmadı"},
                               {"tur": "min_kosum", "n": 1},
                               {"tur": "ikincil_aralik", "metrik": "egitim_sure_sn", "alt": 1, "ust": 900}]},
            "2": {"aciklama": "ÖN-UÇUŞ — tam veri, 1 epoch, seed 0-1 (kısaltılmış: 15 epoch üst sınırı yerine 1)",
                  "kurallar": [
                      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "min_kosum", "n": 2},
                      {"tur": "aralik", "varyant": "kapiB_onucus_1ep", "alt": 0.70, "ust": 0.843,
                       "kaynak": "literatür [0.814,0.823] (Mukayese Tab.8 BERTurk 0.823; Zampieri 2020 Tab.11 "
                                 "KUISAIL 0.8141), tolerans 0.01, SARI üst 0.843 = sızıntı eşiği. Alt sınır tek epoch "
                                 "için 0.70'e gevşetildi (gerekçe: tam tarif en iyi epoch'u 15 epoch içinden seçer; "
                                 "BERT ince ayarında 1. epoch sonunda tipik olarak son skorun ≥%90'ı; çoğunluk "
                                 "baseline'ı 0.4435'in belirgin üstü şartı)"},
                      {"tur": "ikincil_aralik", "metrik": "valfs_macro_f1", "alt": 0.5, "ust": 1.0},
                      {"tur": "ikincil_aralik", "metrik": "egitim_sure_sn", "alt": 1, "ust": SURE_UST["k3-kapiB_2"]}, TASMA]},
            "3": {"aciklama": "TAM — 3 seed, Mukayese tarifi; kuyrukta kapılanmaz (son aşama), kapı kararı "
                              "replikasyon_kapisi.py'de",
                  "kurallar": [
                      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "min_kosum", "n": 3},
                      {"tur": "aralik", "varyant": "kapiB_ft_berturk_offe_full", "alt": 0.4435, "ust": 0.843,
                       "kaynak": "alt: çoğunluk sınıfı makro-F1 0.4435 (Zampieri 2020 Tab.11 metni); üst: SARI üst "
                                 "sınırı 0.843 (0.823+2×0.01) → aşarsa sızıntı şüphesi"},
                      {"tur": "ikincil_aralik", "metrik": "rep_macro_f1", "alt": 0.4435, "ust": 0.843},
                      {"tur": "ikincil_aralik", "metrik": "egitim_sure_sn", "alt": 1, "ust": SURE_UST["k3-kapiB_3"]}]},
        },
    }
    yaz("k3-kapiB", B)


def baseline(ad, setler):
    sans = {st: rastgele_makro_f1(val_dagilimi(st)) for st in setler}
    sabit = {st: sabit_tahmin_min_makro_f1(val_dagilimi(st)) for st in setler}

    def v(y, st, k):
        return f"baseline_{y}_{SET_KISA[st]}_k{k}"

    def aralik_kurallari(klar, n_seed):
        marj = round(2 * SIGMA_SEED / n_seed ** 0.5, 3)
        R = []
        for st in setler:
            ust, kay = TAVAN[st]
            for k in klar:
                if k == 2:
                    sf_alt = sabit[st]
                    sf_kay = (f"alt: en kötü sabit tahmincinin makro-F1'i {sabit[st]:.4f} (val'den türetildi; altı = "
                              "anti-öğrenme/etiket kayması). k=2'de (sınıf başına 2 örnek) bilgisiz ama yanlı bir "
                              "sınıflandırıcı dengesiz val'de tek-biçimli şansın altına meşru olarak düşebilir (türetme: "
                              "OffensEval'de %70 OFF yanlılığı → makro-F1 0.37 < şans 0.448), bu yüzden k=2'de şans şartı "
                              f"konmadı; şans şartı k≥4'te; üst: {kay}")
                else:
                    sf_alt = max(0.0, sans[st] - marj)
                    sf_kay = (f"alt: tek-biçimli rastgele tahminin makro-F1'i {sans[st]:.4f} (val dağılımından "
                              f"türetildi) − seed marjı 2σ/√n={marj} (σ=0.049, {KAYNAK_TUNSTALL} N=8 ort. std; "
                              f"n={n_seed}); üst: {kay}")
                R.append({"tur": "aralik", "varyant": v("setfit_mmpnet", st, k),
                          "alt": round(sf_alt, 4), "ust": ust, "kaynak": sf_kay})
                ft_alt = sabit[st] if k <= 8 else max(0.0, sans[st] - marj)
                R.append({"tur": "aralik", "varyant": v("ft_berturk", st, k), "alt": round(ft_alt, 4), "ust": ust,
                          "kaynak": ("alt: en kötü sabit tahmincinin makro-F1'i (val'den türetildi) — k≤8'de BERTurk FT "
                                     "tek-sınıf çöküşü literatürde sık (Dodge 2020; Mosbach 2021; Tunstall Tab.2 FineTune "
                                     "std'leri), bu yüzden şans şartı konmadı; altı = anti-öğrenme/etiket kayması"
                                     if k <= 8 else
                                     f"alt: şans düzeyi {sans[st]:.4f} − marj {marj} (k≥16'da FT şans üstü beklenir: "
                                     f"{KAYNAK_TUNSTALL} FineTune N=64 tüm setlerde şans üstü)") + f"; üst: {kay}"})
        return R

    def karsilastirma(klar):
        R = []
        for st in setler:
            for k in klar:
                R.append({"tur": "tavan", "varyant": v("ft_berturk", st, k), "referans": v("setfit_mmpnet", st, k),
                          "en_cok": 0.10,
                          "kaynak": "literatur-cipa §5 'Genel': k≤8'de BERTurk-FT'nin SetFit'i >+10 puan geçmesi "
                                    f"literatürdeki yönle çelişir ({KAYNAK_TUNSTALL}: SetFit−FineTune N=8 ort. +19.3)"})
                if k == 8:
                    R.append({"tur": "tavan", "varyant": v("setfit_mmpnet", st, k), "referans": v("ft_berturk", st, k),
                              "en_cok": 0.30,
                              "kaynak": "literatur-cipa §5 'Genel': SetFit−FT farkı >+30 puan → teşhis (Tab.2 N=8 "
                                        "set başına en büyük fark ≈+30: CR +29.7, AmazonCF +31.1 MCC); k=2'de FT "
                                        "çöküşü beklendiğinden yalnız k=8'de uygulanır"})
        return R

    genel2 = [{"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}]
    ikincil = [{"tur": "ikincil_aralik", "metrik": "valfs_macro_f1", "alt": 0.0, "ust": 1.0},
               {"tur": "ikincil_aralik", "metrik": "val_accuracy", "alt": 0.0, "ust": 1.0},
               {"tur": "ikincil_aralik", "metrik": "egitim_sure_sn", "alt": 1, "ust": SURE_UST[ad]}, TASMA]
    B = {
        "_aciklama": "ÖN-KAYIT. Türkçe baseline matrisi {SetFit+paraphrase-multilingual-mpnet, BERTurk FT} × "
                     f"{setler} × k∈{{2,4,8,16,32}} × seed 0-4. Varyant adı = "
                     "baseline_<yöntem>_<set>_k<k> (leaderboard.py yalnız varyant adına göre gruplar). Metrik: val "
                     "(tam, test dağılımına yakın) makro-F1; seçim metriği valfs_macro_f1 ayrıca yazılır. Şans düzeyleri: "
                     + ", ".join(f"{st} rastgele={sans[st]:.4f} sabit-min={sabit[st]:.4f}" for st in setler),
        "metrik": "val_macro_f1", "yon": "max",
        "asama": {
            "1": {"aciklama": "DUMAN — her yöntemden 1 kısaltılmış koşum (kuyruğun ilk seti, k=2)",
                  "kurallar": [{"tur": "sonlu"},
                               {"tur": "aralik", "alt": 0.0, "ust": 1.0, "kaynak": "metrik tanımı gereği [0,1]"},
                               {"tur": "min_kosum", "n": 2},
                               {"tur": "ikincil_aralik", "metrik": "egitim_sure_sn", "alt": 1, "ust": 900}]},
            "2": {"aciklama": "ÖN-UÇUŞ — TAM PROTOKOL, bütün kollar (2 yöntem × setler), k∈{2 (en zor), 8}, seed 0-1; "
                              "bu koşumlar aşama 3 matrisinin parçasıdır",
                  "kurallar": genel2 + aralik_kurallari([2, 8], 2) + karsilastirma([2, 8]) + ikincil},
            "3": {"aciklama": f"TAM — kalan hücreler (toplam {len(setler) * 50} koşum); son aşama kuyrukta kapılanmaz, kurallar "
                              "şefin elle beklenti_kontrol.py koşumu içindir",
                  "kurallar": genel2 + [{"tur": "min_kosum", "n": 3}] + aralik_kurallari(KLAR, 3)
                  + karsilastirma([2, 4, 8]) + ikincil},
        },
    }
    yaz(ad, B)


if __name__ == "__main__":
    kapiA()
    kapiB()
    baseline("k3-baseline", ["offenseval_tr", "tsatweets"])
    baseline("k3-baseline-ttc", ["ttc3600"])
