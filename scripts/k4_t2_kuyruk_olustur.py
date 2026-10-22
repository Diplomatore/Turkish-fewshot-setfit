#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
k4_t2_kuyruk_olustur.py — K4 tur-2 kartı H04 için TEK kademeli kuyruğu (`kuyruk/k4-t2-H04.jsonl`) ve ön-kayıtlı beklenti
dosyasını (`kuyruk/k4-t2-H04.beklenti.json`) yazar. Kuyruğu BAŞLATMAZ (kosum-izleme.md K1: yalnız şef başlatır;
başlatma `scripts/ayrik_baslat.py k4-t2-H04`).
  env/.venv/Scripts/python.exe scripts/k4_t2_kuyruk_olustur.py [--sil] [--kuru]

Satırlar H01 ızgara satırlarından TÜRETİLİR (kart "Kuyruk satırı: H01 satırıyla aynı argümanlar"): kuyruk/k4-t1-H01-p0{1,2}.jsonl.
Komutta yalnız (i) betik yolu varyantlar/H01_setfit_emrecan → varyantlar/H04_emrecan_h02sec ve (ii) `--secim kmeans`
(kontrol satırında `--secim ilk_k`) eklenir. Ayrıca H02 satırına göre tek fark `--model` (mmpnet → emrecan) olduğu assert
edilir (tek değişken = gövde; ebeveyn H02). zaman_siniri_dk, kural, gpu_zorunlu H01 ve H02 satırlarıyla birebir (assert).

Bölme YOK (tek kuyruk; 2 sa bg sınırı ayrik_baslat.py ile aşılıyor). Aşamalar (kart "Bütçe"):
  1  duman TSAT k=2 s0 kısaltılmış (--max-steps 10 --eval-limit 120; H01 duman satırının bayrakları)
     + kontrol_H04_ilkk_offe_k8 (--secim ilk_k, OffE k=8 s0, tam protokol) → H01 20261001-181515…offe_k8_s0 valfs'i bit-bit
  2  ön-uçuş k∈{2,8} × seed 0–1 × 2 set (8; ızgaranın parçası)
  3  kalan 42 (seed-major). Toplam ızgara 50.
Ebeveyn (--ebeveyn) = aynı (set,k,seed)'deki H02 koşumu; kontrol satırının ebeveyni H01 koşumu (karşılaştırma referansı).
Süre tahmini = H01 koşumlarının ölçülen hücre süreleri (.done sure_sn; aynı gövde).
"""
import argparse
import hashlib
import json
import subprocess
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import mean

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
SK = WS / "orkestra"  # depo düzeni (README "Dizin haritası")
AD = "k4-t2-H04"
HIP = "H04"
SETLER = ["offenseval_tr", "tsatweets"]
KISA = {"offenseval_tr": "offe", "tsatweets": "tsat"}
KLAR = [2, 4, 8, 16, 32]
SEEDLER = [0, 1, 2, 3, 4]
ONUCUS = {(k, s) for k in (2, 8) for s in (0, 1)}
M_MMPNET = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
M_EMRECAN = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
BETIK_H01 = "varyantlar/H01_setfit_emrecan/varyant_kos.py"
BETIK_H02 = "varyantlar/H02_kmeans/varyant_kos.py"
BETIK_H04 = "varyantlar/H04_emrecan_h02sec/varyant_kos.py"
KALIP = "H04_setfit_emrecan_h02sec_{s}_k{k}"
H01_KALIP = "H01_setfit_emrecan_{s}_k{k}"
H02_KALIP = "H02_setfit_mmpnet_kmeans_{s}_k{k}"
KONTROL_V = "kontrol_H04_ilkk_offe_k8"
KONTROL_REF = "20261001-181515_H01_setfit_emrecan_offe_k8_s0"   # kart "Bütçe" / beklenti taslağı
H01_KUYRUKLAR = ["k4-t1-H01-p01", "k4-t1-H01-p02"]
H02_KUYRUKLAR = ["k4-t1-H02-p01b", "k4-t1-H02-p02"]               # p01 duman rc=96'da durdu → p01b yerine geçti
ACIKLAMA = "birleşim A: H02 k-means seçimi (dondurulmuş) + gövde mmpnet → emrecan@7e10e2fb"
TAVAN = 0.14
TESHIS32 = 0.10
ESIK = "+0.07 (kart H04 İNCELE eşiği Δ_ana > +7.0 puan: tam toplamsallık sınırı +3.8 × ≈2; kök baseline'a göre +11.1 = gövde değişiminin literatür maksimumu +10'u aşan toplam, çıpa §5 satır 2 / kütüphane A4)"

UST = {"offenseval_tr": (0.80, "OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5)"),
       "tsatweets": (0.70, "TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5)")}
ALT = {("offenseval_tr", True): (0.333, "k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme"),
       ("tsatweets", True): (0.167, "k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme"),
       ("offenseval_tr", False): (0.443, "k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3)"),
       ("tsatweets", False): (0.276, "k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3)")}


def kosumlar(onek):
    """(set,k,seed) → dict(run_id, valfs, sure, sha) — config.varyant TAM eşleşme H0x_..._<kisa>_k<k>, rc=0 + metrics_var."""
    E = {}
    ters = {v: k for k, v in KISA.items()}
    for d in (WS / "runs").iterdir():
        cfg, done = d / "config.json", d / ".done"
        if not (cfg.exists() and done.exists()):
            continue
        c = json.loads(cfg.read_text(encoding="utf-8"))
        j = json.loads(done.read_text(encoding="utf-8"))
        v = c.get("varyant", "")
        if not v.startswith(onek) or j.get("rc") != 0 or not j.get("metrics_var"):
            continue
        kisa, kk = v[len(onek):].split("_k")
        st = ters[kisa]
        assert v == onek + f"{kisa}_k{kk}"
        anahtar = (st, int(kk), int(c["seed"]))
        assert anahtar not in E, f"birden fazla koşum: {onek} {anahtar}"
        m = j["metrics"]
        E[anahtar] = {"run": c["run_id"], "valfs": float(m["valfs_macro_f1"]), "sure": float(j["sure_sn"]),
                      "sha": m.get("secim_sha256"), "kuyruk": c.get("kuyruk")}
    assert len(E) == 50, f"{onek}: 50 koşum değil ({len(E)})"
    return E


def satirlar(kuyruklar, onek):
    S, duman = {}, None
    for ad in kuyruklar:
        for l in (WS / "kuyruk" / f"{ad}.jsonl").read_text(encoding="utf-8").splitlines():
            if not l.strip():
                continue
            j = json.loads(l)
            if j["varyant"].startswith("duman_"):
                duman = j
            elif j["varyant"].startswith(onek):
                kom = j["komut"]
                anahtar = (kom[kom.index("--set") + 1], int(kom[kom.index("--k") + 1]), int(j["seed"]))
                assert anahtar not in S
                S[anahtar] = j
    assert len(S) == 50, (onek, len(S))
    return S, duman


def turet(j1, j2, secim):
    """H01 satırı j1 → H04 komutu. Denetim: H01'e göre fark = betik yolu + [--secim X]; H02'ye göre fark = betik yolu + --model."""
    k1 = list(j1["komut"])
    assert k1[1] == BETIK_H01
    yeni = [k1[0], BETIK_H04, "--secim", secim] + k1[2:]
    if j2 is not None:
        k2 = list(j2["komut"])
        assert k2[1] == BETIK_H02 and k2[2:4] == ["--secim", "kmeans"]
        a = [x if x != M_MMPNET else "<GOVDE>" for x in k2[4:]]
        b = [x if x != M_EMRECAN else "<GOVDE>" for x in yeni[4:]]
        assert a == b, (a, b)
        assert k2[0] == yeni[0]
        for alan in ("zaman_siniri_dk", "kural", "gpu_zorunlu"):
            assert j1[alan] == j2[alan], alan
    return yeni


def ekle(v, seed, asama, etiket, eb_run, j, komut, kuru):
    cmd = [sys.executable, str(SK / "kuyruk.py"), "--kok", str(WS), "ekle", AD, "--varyant", v, "--seed", str(seed),
           "--asama", str(asama), "--etiket", etiket, "--hipotez", HIP, "--ebeveyn", eb_run,
           "--zaman-siniri-dk", str(j["zaman_siniri_dk"]), "--kural", j["kural"]]
    if j.get("gpu_zorunlu"):
        cmd.append("--gpu-zorunlu")
    cmd += ["--"] + komut
    if kuru:
        return
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit(f"ekle başarısız: {r.stdout}\n{r.stderr}")


def beklenti(E2, E1, a1v, a3_hucreler):
    hucre = lambda st, k: KALIP.format(s=KISA[st], k=k)  # noqa: E731

    def h02_ort(st, k):
        return mean(E2[(st, k, s)]["valfs"] for s in SEEDLER)

    def h02_ids(st, k):
        return ", ".join(E2[(st, k, s)]["run"] for s in SEEDLER)

    def hucre_kurallari(hucreler, asama):
        K = []
        for (st, k), seeds in sorted(hucreler.items()):
            alt, alt_k = ALT[(st, k == 2)]
            ust, ust_k = UST[st]
            K.append({"tur": "aralik", "varyant": hucre(st, k), "alt": alt, "ust": ust,
                      "kaynak": f"alt: {alt_k}; üst: {ust_k} (kart H04 beklenti taslağı 'aralik')"})
            e = h02_ort(st, k)
            kismi = sorted(seeds) != SEEDLER
            K.append({"tur": "aralik", "varyant": hucre(st, k), "alt": 0.0, "ust": round(e + TAVAN, 6),
                      "kaynak": f"TAVAN (ebeveyn-göreli, kart H04 'tavan' en_cok +{TAVAN:.2f} = kart eşiği {ESIK} × 2): H04 hücre ort. − "
                                f"H02 hücre ort. ≤ +{TAVAN:.2f}. H02 referansı = 5 seed'lik hücre ortalaması {e:.6f} ({h02_ids(st, k)}); "
                                "beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi. "
                                + (f"Bu aşamada H04 seed'leri {sorted(seeds)} (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i "
                                   "teşhis edilir, karar 5 seed'le verilir (gunluk 2026-10-01 19:31/20:26/21:00 arıza kayıtları; k4_karar.py)."
                                   if kismi else "Bu aşamada 5 seed'in hepsi var → kartın tanımıyla birebir.")})
            if k == 32:
                K.append({"tur": "aralik", "varyant": hucre(st, k), "alt": round(e - TESHIS32, 6), "ust": 1.0,
                          "kaynak": f"YÖN/TEŞHİS (kart H04, k=32): H04 − H02 ≥ −{TESHIS32:.2f} (H02 k=32 std ≤ 0.029; H01 k=32 hücreleri kök "
                                    "ebeveynin üstündeydi; 10 puanlık düşüş ≈ kurulum hatası: yanlış gövde/tokenizer, seçim dosyası okunmaması) "
                                    f"→ İHLAL = teşhis, ÖLDÜR değil. H02 5-seed ort {e:.6f}."})
        return K

    ik = lambda L: [{"tur": "ikincil_aralik", "metrik": m, "alt": a, "ust": u} for m, a, u in L]  # noqa: E731
    kart_ikincil = [("param_sayisi", 1.10e8, 1.12e8), ("max_len", 256, 256), ("dondur_gomme", 1, 1), ("govde_gomme_donuk", 1, 1),
                    ("govde_max_seq_length", 256, 256), ("gpu_tasma", 0, 0), ("egitim_sure_sn", 1, 900),
                    ("val_macro_f1", 0, 1), ("valfs_macro_f1", 0, 1)]
    mek = [("kshot_gecerli", 1, 1), ("kshot_ayni_H02", 1, 1), ("secim_sha_H02_ayni", 1, 1), ("kshot_ayni_ebeveyn", 0, 0),
           ("n_train_tutarli", 1, 1)]
    plasebo = [("metrik_ayni_H02", 0, 0)]
    kref = E1[("offenseval_tr", 8, 0)]
    assert kref["run"] == KONTROL_REF
    kv = kref["valfs"]
    B = {"_aciklama": f"ÖN-KAYIT (kart H04: {ACIKLAMA}; hipotezler/H04.md 'Beklenti dosyası taslağı'). Kuyruk başlatılmadan ÖNCE yazıldı, "
                      "koşum sonrası değiştirilmez. Metrik valfs_macro_f1 (ön-kayıt madde 1), yön max. Ebeveyn H02_setfit_mmpnet_kmeans "
                      "(aynı (set,k,seed); run id'leri _ebeveyn_runlari). TEK kuyruk (bölme yok): aşama 1 ve 2 kapıları kuyruk.py --kademeli "
                      "tarafından otomatik koşar. Aşama 3 kuyruğun SON aşaması olduğundan kuyruk.py onu kapılamaz → aşama-3 kuralları şefin "
                      "kuyruk bitince elle `beklenti_kontrol.py --kok WS --kuyruk k4-t2-H04 --asama 3` koşumu içindir. beklenti_kontrol.py "
                      "yalnız aynı kuyruğun koşumlarını okuduğundan ebeveyn-göreli kurallar (tavan, k=32 yön/teşhis) H02'nin ölçülmüş "
                      "5-seed hücre ortalamalarından mutlak sınırlara çevrildi. NOT: beklenti_kontrol aşama başına filtreler → aşama 3'te "
                      "k∈{4,16,32} hücreleri 5 seed'in hepsini, k∈{2,8} hücreleri yalnız seed 2–4'ü görür (seed 0–1 aşama 2'de); kısmi-seed "
                      "tavan İHLAL'i teşhis edilir, karar kartın 50-üçlü Wilcoxon kuralından ve 5-seed hücre tavanından (k4_karar.py) verilir. "
                      "Kartın string eşitliği (secim_sha256 = H02'ninki) ikincil_aralik ile sınanamadığından sarmalayıcı bayrağa çevirir "
                      "(secim_sha_H02_ayni; ayrıca eşitsizlikte eğitim BAŞLAMAZ, rc≠0); beklenen sha'lar _h02_secim_sha256'da. "
                      "metrik_ayni_H02 = 0 (plasebo yakalayıcı: H04 val+valfs H02 ile bit-bit aynıysa gövde değişimi devreye girmemiş) "
                      "deney-yürütücü ön-uçuş P maddesidir (kart dışı karar kuralı DEĞİL). Uyarı: ikincil_aralik metriği olmayan koşumu "
                      "atlar — kshot_ayni_H02/secim_sha_H02_ayni yalnız --secim kmeans koşumlarında, kshot_ayni_H01 yalnız kontrol satırında yazılır.",
         "metrik": "valfs_macro_f1", "yon": "max", "asama": {}}
    k1 = [{"tur": "sonlu"}, {"tur": "min_kosum", "n": len(a1v)},
          {"tur": "aralik", "varyant": a1v[0], "alt": 0.0, "ust": 1.0, "kaynak": "metrik tanımı gereği [0,1] (duman, kısaltılmış)"},
          {"tur": "aralik", "varyant": KONTROL_V, "alt": kv, "ust": kv,
           "kaynak": f"H01-EŞDEĞERİ KONTROL (kart H04 beklenti taslağı): --secim ilk_k = create_samples(df,k,seed) = H01'in örnekleri, gövde "
                     f"emrecan → {KONTROL_REF} valfs_macro_f1 = {kv!r} bit-bit (rakip/KURULUM.md §6: aynı seed → bit-bit aynı metrik). "
                     "Sarmalayıcının gövde + yama zincirinin H01 yolunu bozmadığının kanıtı. Farklı → DUR, teşhis."}]
    k1 += ik([("gpu_tasma", 0, 0), ("param_sayisi", 1.10e8, 1.12e8), ("dondur_gomme", 1, 1), ("govde_gomme_donuk", 1, 1),
              ("govde_max_seq_length", 256, 256), ("kshot_gecerli", 1, 1), ("n_train_tutarli", 1, 1),
              ("kshot_ayni_H02", 1, 1), ("secim_sha_H02_ayni", 1, 1), ("kshot_ayni_H01", 1, 1), ("metrik_ayni_H01", 1, 1)])
    B["asama"]["1"] = {"aciklama": "DUMAN — TSAT k=2 s0 kısaltılmış (--max-steps 10 --eval-limit 120; H01 duman satırıyla aynı bayraklar) "
                                   f"+ H01-eşdeğeri kontrol satırı {KONTROL_V} (--secim ilk_k, OffE k=8 s0, tam protokol)",
                       "kurallar": k1}
    a2 = defaultdict(list)
    for (k, s) in sorted(ONUCUS):
        for st in SETLER:
            a2[(st, k)].append(s)
    B["asama"]["2"] = {"aciklama": "ÖN-UÇUŞ — tam protokol, iki set × k∈{2 (en zor), 8} × seed 0–1 (aşama 3 ızgarasının parçası; 8 koşum)",
                       "kurallar": [{"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}]
                       + hucre_kurallari(a2, 2) + ik(kart_ikincil + mek + plasebo)}
    B["asama"]["3"] = {"aciklama": f"TAM — kalan {sum(len(v) for v in a3_hucreler.values())} koşum (k∈{{4,16,32}} × 5 seed, k∈{{2,8}} × seed 2–4). "
                                   "Kuyruğun son aşaması → otomatik kapı YOK; şef elle koşar.",
                       "kurallar": [{"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}, {"tur": "min_kosum", "n": 5}]
                       + hucre_kurallari(a3_hucreler, 3) + ik(kart_ikincil + mek + plasebo)}
    B["_ebeveyn_runlari"] = {f"{st}_k{k}_s{s}": E2[(st, k, s)]["run"] for st in SETLER for k in KLAR for s in SEEDLER}
    B["_h02_secim_sha256"] = {f"{st}_k{k}_s{s}": E2[(st, k, s)]["sha"] for st in SETLER for k in KLAR for s in SEEDLER}
    B["_h02_hucre_ort_5seed"] = {hucre(st, k): round(h02_ort(st, k), 6) for st in SETLER for k in KLAR}
    B["_kontrol_referansi"] = {"varyant": KONTROL_V, "run": KONTROL_REF, "valfs_macro_f1": kv}
    B["_kart"] = {"dosya": "hipotezler/H04.md",
                  "sha256": hashlib.sha256((WS / "hipotezler" / "H04.md").read_bytes()).hexdigest()}
    B["_yazildi"] = datetime.now().isoformat(timespec="seconds")
    return B


def main():
    p = argparse.ArgumentParser(allow_abbrev=False)
    p.add_argument("--sil", action="store_true", help="henüz başlatılmamış k4-t2-H04 kuyruk dosyasını sıfırdan yaz")
    p.add_argument("--kuru", action="store_true", help="yalnız planı yazdır")
    a = p.parse_args()
    if (WS / "runs" / "kuyruklar" / f"{AD}.baslat.json").exists() or (WS / "runs" / "kuyruklar" / f"{AD}.KUYRUK.done").exists():
        raise SystemExit(f"HATA: {AD} başlatılmış; yeniden yazılamaz (yeni ad: {AD}-v2)")
    if any((WS / "runs").glob("*_H04_*")) or any((WS / "runs").glob("*_kontrol_H04_*")):
        raise SystemExit("HATA: runs/ altında H04 koşumu var — beklenti 'koşumdan önce' yazılamaz")
    E1 = kosumlar("H01_setfit_emrecan_")
    E2 = kosumlar("H02_setfit_mmpnet_kmeans_")
    S1, d1 = satirlar(H01_KUYRUKLAR, "H01_setfit_emrecan_")
    S2, _ = satirlar(H02_KUYRUKLAR, "H02_setfit_mmpnet_kmeans_")
    # H02 koşumlarının seçim dosyası sha'ları diskteki dosyalarla aynı mı (dosyalar donmuş mu)
    for (st, k, s), e in E2.items():
        f = WS / "varyantlar" / "H02_kmeans" / "kshot" / f"{st}_k{k}_s{s}.json"
        assert hashlib.sha256(f.read_bytes()).hexdigest() == e["sha"], f"seçim dosyası değişmiş: {f}"
    sure = {(st, k): mean(E1[(st, k, s)]["sure"] for s in SEEDLER) for st in SETLER for k in KLAR}
    plan = []   # (varyant, seed, asama, etiket, ebeveyn, kaynak_satir, komut, tahmini_dk)
    # aşama 1: duman
    dk = turet(d1, None, "kmeans")
    assert d1["varyant"] == "duman_H01_setfit_emrecan_tsat_k2" and d1["seed"] == "0"
    assert dk[dk.index("--max-len") + 2:dk.index("--seed")] == ["--max-steps", "10", "--eval-limit", "120"]
    dsure = next(json.loads((d / ".done").read_text(encoding="utf-8"))["sure_sn"] for d in (WS / "runs").glob("*_duman_H01_setfit_emrecan_tsat_k2_s0"))
    plan.append(("duman_" + KALIP.format(s="tsat", k=2), 0, 1,
                 f"H04 duman: {ACIKLAMA} — tsatweets k=2 (kısaltılmış: 10 adım, 120 değerlendirme örneği)",
                 E2[("tsatweets", 2, 0)]["run"], d1, dk, dsure / 60))
    # aşama 1: H01-eşdeğeri kontrol
    jk = S1[("offenseval_tr", 8, 0)]
    kk = turet(jk, None, "ilk_k")
    assert kk[:2] == [jk["komut"][0], BETIK_H04] and kk[2:4] == ["--secim", "ilk_k"] and kk[4:] == jk["komut"][2:]
    plan.append((KONTROL_V, 0, 1, f"H04 H01-eşdeğeri kontrol (--secim ilk_k): gövde emrecan + create_samples örnekleri → {KONTROL_REF} valfs'i bit-bit — offenseval_tr k=8",
                 KONTROL_REF, jk, kk, sure[("offenseval_tr", 8)] / 60))
    # aşama 2 (ebeveynin sırası: seed → k → set)
    for s in (0, 1):
        for k in (2, 8):
            for st in SETLER:
                plan.append((KALIP.format(s=KISA[st], k=k), s, 2, f"H04 {ACIKLAMA} — {st} k={k} (ön-uçuş, tam protokol)",
                             E2[(st, k, s)]["run"], S1[(st, k, s)], turet(S1[(st, k, s)], S2[(st, k, s)], "kmeans"), sure[(st, k)] / 60))
    # aşama 3 (seed-major; ön-uçuş hücreleri atlanır)
    a3 = defaultdict(list)
    for s in SEEDLER:
        for k in KLAR:
            for st in SETLER:
                if (k, s) in ONUCUS:
                    continue
                plan.append((KALIP.format(s=KISA[st], k=k), s, 3, f"H04 {ACIKLAMA} — {st} k={k}",
                             E2[(st, k, s)]["run"], S1[(st, k, s)], turet(S1[(st, k, s)], S2[(st, k, s)], "kmeans"), sure[(st, k)] / 60))
                a3[(st, k)].append(s)
    izgara = [x for x in plan if x[2] in (2, 3)]
    assert len(izgara) == 50 and len({(x[0], x[1]) for x in izgara}) == 50
    asm = defaultdict(int)
    dk_asm = defaultdict(float)
    for x in plan:
        asm[x[2]] += 1
        dk_asm[x[2]] += x[7]
    print(f"{AD}: {len(plan)} satır (aşama {dict(asm)}), tahmini ≈{sum(x[7] for x in plan):.0f} dk "
          f"(aşama başına {', '.join(f'{k}: {v:.1f} dk' for k, v in sorted(dk_asm.items()))}; H01 ölçülen süreleri)")
    jq = WS / "kuyruk" / f"{AD}.jsonl"
    if a.kuru:
        for x in plan:
            print(x[2], x[0], x[1], "eb", x[4], " ".join(x[6][1:]))
        return 0
    if jq.exists():
        if not a.sil:
            raise SystemExit(f"HATA: {jq} var (--sil ile sıfırdan yaz)")
        jq.unlink()
    for (v, s, asama, et, eb, j, kom, _) in plan:
        ekle(v, s, asama, et, eb, j, kom, False)
    B = beklenti(E2, E1, [x[0] for x in plan if x[2] == 1], a3)
    (WS / "kuyruk" / f"{AD}.beklenti.json").write_text(json.dumps(B, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"yazıldı: {jq} ve {AD}.beklenti.json (BAŞLATILMADI)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
