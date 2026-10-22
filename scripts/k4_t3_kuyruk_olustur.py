#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
k4_t3_kuyruk_olustur.py — K4 tur-3 kartları (Dal-T: H05a, H06a · Dal-Ö: H05b, H06b) için TEK kademeli kuyruk
(`kuyruk/k4-t3-<KART>.jsonl`) ve ön-kayıtlı beklenti dosyası (`kuyruk/k4-t3-<KART>.beklenti.json`). Kuyruğu BAŞLATMAZ
(kosum-izleme.md K1: yalnız şef başlatır; `scripts/ayrik_baslat.py k4-t3-<KART>`). Örnek: scripts/k4_t2_kuyruk_olustur.py.
  env/.venv/Scripts/python.exe scripts/k4_t3_kuyruk_olustur.py --kart H05b [--sil] [--kuru]

Satırlar ebeveynin kuyruk satırlarından TÜRETİLİR (yalnız betik yolu + kartın bayrakları + gerekiyorsa --model değişir; geri kalan
köprü argümanları, zaman_siniri_dk, kural, gpu_zorunlu birebir — assert):
  H05b ← H02 satırları (k4-t1-H02-p01b/p02): betik → H05b, `--govde e5 --onek "query: "`, --model mmpnet → e5
  H06b ← H02 satırları: betik → H06b (`--secim kmeans` düşer; seçim dosyası varsayılanı varyantın kshot/'u)
  H05a ← H04 satırları (k4-t2-H04): betik → H05a, `--govde e5 --onek "query: "`, --model emrecan → e5
  H06a ← H04 satırları: betik → H06a (`--secim kmeans` düşer)
Aşamalar (kartların "Bütçe"/"Uygulama notu"): 1 = duman (TSAT k=2 s0, --max-steps 10 --eval-limit 120; ebeveynin duman bayrakları)
  + aşama-1 kontrol satırı (OffE k=8 s0, tam protokol; kart: ebeveynin aynı hücresini bit-bit) · 2 = ön-uçuş k∈{2,8} × seed 0–1 × 2 set
  (8; ızgaranın parçası) · 3 = kalan 42 (seed-major). Toplam ızgara 50 + 2.
Dal-T (H05a/H06a) ebeveyni H04'tür: ebeveyn run id'leri ve beklentideki ebeveyn-göreli sınırlar (tavan, k=32 yön/teşhis, kontrol
satırının bit-bit referansı) H04'ün ölçülmüş 5-seed değerlerinden yazılır → bu betik Dal-T için YALNIZ H04 kuyruğu bitmiş
(runs/kuyruklar/k4-t2-H04.KUYRUK.done) ve şef kararı yazılmışken (sonuclar/karar-H04.md) çalışır. (Yazım anında H04 koşuyordu;
hazırlık ajanı H04 sonuçlarına bakmadı.)
Yapı testi: --test-kok <geçici_WS_dışı_dizin> --test-ebeveyn H02 → Dal-T kartı, ebeveyn yerine H02 koşumlarıyla VEKİL olarak kurulur ve
geçici dizine yazılır (gerçek kuyruk/beklenti DEĞİLDİR; yalnız betik yolunun sınanması içindir).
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
SETLER = ["offenseval_tr", "tsatweets"]
KISA = {"offenseval_tr": "offe", "tsatweets": "tsat"}
KLAR = [2, 4, 8, 16, 32]
SEEDLER = [0, 1, 2, 3, 4]
ONUCUS = {(k, s) for k in (2, 8) for s in (0, 1)}
M_MMPNET = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
M_EMRECAN = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
M_E5 = "intfloat/multilingual-e5-base"
ONEK = "query: "
H02_KSHOT_REL = "varyantlar/H02_kmeans/kshot"

EBEVEYNLER = {
    "H02": {"onek": "H02_setfit_mmpnet_kmeans_", "kuyruklar": ["k4-t1-H02-p01b", "k4-t1-H02-p02"],
            "betik": "varyantlar/H02_kmeans/varyant_kos.py", "model": M_MMPNET, "secim_bayrak": ["--secim", "kmeans"]},
    "H04": {"onek": "H04_setfit_emrecan_h02sec_", "kuyruklar": ["k4-t2-H04"],
            "betik": "varyantlar/H04_emrecan_h02sec/varyant_kos.py", "model": M_EMRECAN, "secim_bayrak": ["--secim", "kmeans"]},
}

KARTLAR = {
    "H05a": {"dal": "T", "ebeveyn": "H04", "betik": "varyantlar/H05a_e5_h02sec/varyant_kos.py", "kalip": "H05a_setfit_e5_h02sec_{s}_k{k}",
             "bayrak": ["--govde", "e5", "--onek", ONEK], "model": M_E5,
             "kontrol_v": "kontrol_H05a_emrecan_onekyok_offe_k8", "kontrol_bayrak": ["--govde", "emrecan", "--onek", ""],
             "kontrol_model": M_EMRECAN, "tavan": 0.10, "teshis32": 0.10,
             "aciklama": "gövde emrecan → multilingual-e5-base@d1287505 (+ XLM-R tokenizer, Normalize, \"query: \" öneki); H02 seçimi aynen",
             "esik": "+0.05 (kart H05a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük gövde etkisi +3.8 × 1.3; ebeveyn zaten Türkçe-özel güçlü gövde)",
             "teshis_neden": "önek eksik/çift, yanlış tokenizer, Normalize düşmüş"},
    "H06a": {"dal": "T", "ebeveyn": "H04", "betik": "varyantlar/H06a_emrecan_emsec/varyant_kos.py", "kalip": "H06a_setfit_emrecan_emsec_{s}_k{k}",
             "bayrak": [], "model": M_EMRECAN,
             "kontrol_v": "kontrol_H06a_h02kshot_offe_k8", "kontrol_bayrak": ["--kshot-dizin", H02_KSHOT_REL], "kontrol_model": M_EMRECAN,
             "tavan": 0.10, "teshis32": 0.10,
             "aciklama": "k-means seçim gömmesi mmpnet → emrecan@7e10e2fb (tek-model sistem); gövde emrecan (H04 ile aynı)",
             "esik": "+0.05 (kart H06a İNCELE eşiği Δ_ana > +5.0 puan: bu verideki en büyük seçim etkisi H02 +4.08 × ≈1.2)",
             "teshis_neden": "seçim hatası: sınıf etiketi karışması, yinelenen id, yanlış önbellek"},
    "H05b": {"dal": "Ö", "ebeveyn": "H02", "betik": "varyantlar/H05b_e5_h02sec/varyant_kos.py", "kalip": "H05b_setfit_e5_h02sec_{s}_k{k}",
             "bayrak": ["--govde", "e5", "--onek", ONEK], "model": M_E5,
             "kontrol_v": "kontrol_H05b_mmpnet_onekyok_offe_k8", "kontrol_bayrak": ["--govde", "mmpnet", "--onek", ""], "kontrol_model": M_MMPNET,
             "tavan": 0.14, "teshis32": 0.10,
             "aciklama": "gövde mmpnet → multilingual-e5-base@d1287505 (aynı XLM-R tokenizer; Normalize, \"query: \" öneki); H02 seçimi aynen",
             "esik": "+0.07 (kart H05b İNCELE eşiği Δ_ana > +7.0 puan: H04 ile aynı ebeveyn ve aynı tür değişiklik; tam toplamsallık sınırı +3.8 × ≈2)",
             "teshis_neden": "önek/Normalize/pin hatası (H02 k=32 std ≤ 0.029)"},
    "H06b": {"dal": "Ö", "ebeveyn": "H02", "betik": "varyantlar/H06b_kmeans_kumerast/varyant_kos.py", "kalip": "H06b_setfit_mmpnet_kmrast_{s}_k{k}",
             "bayrak": [], "model": M_MMPNET,
             "kontrol_v": "kontrol_H06b_h02kshot_offe_k8", "kontrol_bayrak": ["--kshot-dizin", H02_KSHOT_REL], "kontrol_model": M_MMPNET,
             "tavan": 0.10, "teshis32": 0.10,
             "aciklama": "k-means temsilci kuralı: merkeze en yakın → küme içinden tekdüze rastgele (aynı kümeler); gövde mmpnet",
             "esik": "+0.05 (kart H06b İNCELE eşiği Δ_ana > +5.0 puan: aynı kümelerden temsilci kuralı değişimi rastgele-vs-k-means farkını (H02 +4.08) aşmamalı, × ≈1.2)",
             "teshis_neden": "seçim hatası: küme dışı id, sınıf karışması"},
}

UST = {"offenseval_tr": (0.80, "OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5)"),
       "tsatweets": (0.70, "TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5)")}
ALT = {("offenseval_tr", True): (0.333, "k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme"),
       ("tsatweets", True): (0.167, "k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme"),
       ("offenseval_tr", False): (0.443, "k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3)"),
       ("tsatweets", False): (0.276, "k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3)")}


def kosumlar(onek, kok=WS):
    """(set,k,seed) → dict(run, valfs, val, sure, sha, param) — config.varyant TAM eşleşme, rc=0 + metrics_var; 50 zorunlu."""
    E = {}
    ters = {v: k for k, v in KISA.items()}
    for d in (kok / "runs").iterdir():
        cfg, done = d / "config.json", d / ".done"
        if not (cfg.exists() and done.exists()):
            continue
        c = json.loads(cfg.read_text(encoding="utf-8"))
        v = c.get("varyant", "")
        if not v.startswith(onek):
            continue
        j = json.loads(done.read_text(encoding="utf-8"))
        if j.get("rc") != 0 or not j.get("metrics_var"):
            continue
        kisa, kk = v[len(onek):].split("_k")
        assert v == onek + f"{kisa}_k{kk}"
        anahtar = (ters[kisa], int(kk), int(c["seed"]))
        assert anahtar not in E, f"birden fazla koşum: {onek} {anahtar}"
        m = j["metrics"]
        E[anahtar] = {"run": c["run_id"], "valfs": float(m["valfs_macro_f1"]), "val": float(m["val_macro_f1"]),
                      "sure": float(j["sure_sn"]), "sha": m.get("secim_sha256"), "param": m.get("param_sayisi")}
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
    assert len(S) == 50 and duman is not None, (onek, len(S))
    return S, duman


def turet(kart, eb, j, kontrol=False):
    """Ebeveyn satırı j → kart komutu. Fark: betik yolu, ebeveynin --secim bayrağı düşer, kartın bayrakları eklenir, --model değişir."""
    K, E = KARTLAR[kart], EBEVEYNLER[eb]
    k1 = list(j["komut"])
    assert k1[1] == E["betik"] and k1[2:4] == E["secim_bayrak"], k1[:4]
    kopru = list(k1[4:])
    hedef_model = K["kontrol_model"] if kontrol else K["model"]
    i = kopru.index("--model")
    assert kopru[i + 1] == E["model"]
    kopru[i + 1] = hedef_model
    yeni = [k1[0], K["betik"]] + (K["kontrol_bayrak"] if kontrol else K["bayrak"]) + kopru
    # denetim: köprü argümanları ebeveynle --model dışında birebir
    a = [x if x != E["model"] else "<GOVDE>" for x in k1[4:]]
    b = [x if x != hedef_model else "<GOVDE>" for x in kopru]
    assert a == b, (a, b)
    return yeni


def ekle(kok, ad, hip, v, seed, asama, etiket, eb_run, j, komut):
    cmd = [sys.executable, str(SK / "kuyruk.py"), "--kok", str(kok), "ekle", ad, "--varyant", v, "--seed", str(seed),
           "--asama", str(asama), "--etiket", etiket, "--hipotez", hip, "--ebeveyn", eb_run,
           "--zaman-siniri-dk", str(j["zaman_siniri_dk"]), "--kural", j["kural"]]
    if j.get("gpu_zorunlu"):
        cmd.append("--gpu-zorunlu")
    cmd += ["--"] + komut
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit(f"ekle başarısız: {r.stdout}\n{r.stderr}")


def ikincil(L):
    return [{"tur": "ikincil_aralik", "metrik": m, "alt": a, "ust": u} for m, a, u in L]


def kart_ikincil(kart, EB):
    """Kartın 'Beklenti dosyası taslağı' ikincil_aralik + Mekanik maddeleri (+ kart öldürme kuralındaki mekanik ön-koşul bayrakları).
    → (aşama 2/3 listesi, aşama 1 listesi [duman + kontrol satırının İKİSİNDE de anlamlı olanlar])."""
    if kart == "H05a":
        a23 = [("param_sayisi", 2.70e8, 2.85e8), ("max_len", 256, 256), ("dondur_gomme", 1, 1), ("govde_max_seq_length", 256, 256),
               ("gpu_tasma", 0, 0), ("egitim_sure_sn", 1, 900), ("val_macro_f1", 0, 1), ("valfs_macro_f1", 0, 1),
               ("kshot_gecerli", 1, 1), ("kshot_ayni_H02", 1, 1), ("secim_sha_H02_ayni", 1, 1), ("onek_uygulandi", 1, 1),
               ("n_train_tutarli", 1, 1), ("govde_normalize", 1, 1)]
        a1 = [("gpu_tasma", 0, 0), ("max_len", 256, 256), ("dondur_gomme", 1, 1), ("govde_max_seq_length", 256, 256),
              ("kshot_gecerli", 1, 1), ("kshot_ayni_H02", 1, 1), ("secim_sha_H02_ayni", 1, 1), ("n_train_tutarli", 1, 1),
              ("metrik_ayni_H04", 1, 1)]
    elif kart == "H05b":
        a23 = [("param_sayisi", 2.70e8, 2.85e8), ("max_len", 256, 256), ("dondur_gomme", 1, 1), ("govde_max_seq_length", 256, 256),
               ("gpu_tasma", 0, 0), ("egitim_sure_sn", 1, 900), ("val_macro_f1", 0, 1), ("valfs_macro_f1", 0, 1),
               ("kshot_gecerli", 1, 1), ("kshot_ayni_H02", 1, 1), ("secim_sha_H02_ayni", 1, 1), ("onek_uygulandi", 1, 1),
               ("govde_normalize", 1, 1), ("govde_sozluk", 250002, 250002)]
        a1 = [("gpu_tasma", 0, 0), ("param_sayisi", 2.70e8, 2.85e8), ("max_len", 256, 256), ("dondur_gomme", 1, 1),
              ("govde_max_seq_length", 256, 256), ("kshot_gecerli", 1, 1), ("kshot_ayni_H02", 1, 1), ("secim_sha_H02_ayni", 1, 1),
              ("govde_sozluk", 250002, 250002), ("metrik_ayni_H02", 1, 1)]
    elif kart == "H06a":
        a23 = [("param_sayisi", 1.10e8, 1.12e8), ("max_len", 256, 256), ("dondur_gomme", 1, 1), ("gpu_tasma", 0, 0),
               ("egitim_sure_sn", 1, 900), ("val_macro_f1", 0, 1),
               ("kshot_gecerli", 1, 1), ("secim_gomme_emrecan", 1, 1), ("n_train_tutarli", 1, 1)]
        a1 = [("gpu_tasma", 0, 0), ("param_sayisi", 1.10e8, 1.12e8), ("max_len", 256, 256), ("dondur_gomme", 1, 1),
              ("kshot_gecerli", 1, 1), ("n_train_tutarli", 1, 1), ("metrik_ayni_H04", 1, 1)]
    else:  # H06b
        p = EB[("offenseval_tr", 8, 0)]["param"]
        assert all(e["param"] == p for e in EB.values()), "H02 param_sayisi hücreler arasında farklı"
        a23 = [("gpu_tasma", 0, 0), ("egitim_sure_sn", 1, 900), ("max_len", 256, 256), ("val_macro_f1", 0, 1),
               ("kshot_gecerli", 1, 1), ("kume_uyesi", 1, 1), ("secim_kural_rastgele", 1, 1), ("param_sayisi", p, p)]
        a1 = [("gpu_tasma", 0, 0), ("max_len", 256, 256), ("kshot_gecerli", 1, 1), ("kume_uyesi", 1, 1), ("param_sayisi", p, p),
              ("metrik_ayni_H02", 1, 1)]
    return ikincil(a23), ikincil(a1)


def beklenti(kart, eb, EB, a1v, a3_hucreler, kontrol_ref):
    K = KARTLAR[kart]
    hucre = lambda st, k: K["kalip"].format(s=KISA[st], k=k)  # noqa: E731
    eb_hucre = lambda st, k: EBEVEYNLER[eb]["onek"] + f"{KISA[st]}_k{k}"  # noqa: E731
    eb_ort = lambda st, k: mean(EB[(st, k, s)]["valfs"] for s in SEEDLER)  # noqa: E731
    eb_ids = lambda st, k: ", ".join(EB[(st, k, s)]["run"] for s in SEEDLER)  # noqa: E731
    T, D = K["tavan"], K["teshis32"]

    def hucre_kurallari(hucreler):
        L = []
        for (st, k), seeds in sorted(hucreler.items()):
            alt, alt_k = ALT[(st, k == 2)]
            ust, ust_k = UST[st]
            L.append({"tur": "aralik", "varyant": hucre(st, k), "alt": alt, "ust": ust,
                      "kaynak": f"alt: {alt_k}; üst: {ust_k} (kart {kart} beklenti taslağı 'aralik' — H01–H04 ile aynı)"})
            e = eb_ort(st, k)
            kismi = sorted(seeds) != SEEDLER
            L.append({"tur": "aralik", "varyant": hucre(st, k), "alt": 0.0, "ust": round(e + T, 6),
                      "kaynak": f"TAVAN (ebeveyn-göreli, kart {kart} 'tavan' en_cok +{T:.2f} = kart hücre tavanı, İNCELE eşiği {K['esik']} × 2): "
                                f"{kart} hücre ort. − {eb_hucre(st, k)} hücre ort. ≤ +{T:.2f}. {eb} referansı = 5 seed'lik hücre ortalaması {e:.6f} "
                                f"({eb_ids(st, k)}); beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra "
                                "çevrildi (tur-2 ile aynı). "
                                + (f"Bu aşamada {kart} seed'leri {sorted(seeds)} (KISMİ): kartın tanımı 5 seed'lik hücredir — kısmi-seed İHLAL'i "
                                   "teşhis edilir, karar 5 seed'le verilir (k4_karar.py)." if kismi else "Bu aşamada 5 seed'in hepsi var.")})
            if k == 32:
                L.append({"tur": "aralik", "varyant": hucre(st, k), "alt": round(e - D, 6), "ust": 1.0,
                          "kaynak": f"YÖN/TEŞHİS (kart {kart}, k=32): varyant − {eb} ≥ −{D:.2f} (daha büyük düşüş ≈ {K['teshis_neden']}) "
                                    f"→ İHLAL = teşhis, ÖLDÜR değil. {eb} 5-seed ort {e:.6f}."})
        return L

    i23, i1 = kart_ikincil(kart, EB)
    kv = kontrol_ref["valfs"]
    B = {"_aciklama": f"ÖN-KAYIT (kart {kart}: {K['aciklama']}; hipotezler/{kart}.md 'Beklenti dosyası taslağı'; kartta önerilen dosya adı "
                      f"kuyruk/k4-{kart}.beklenti.json — kuyruk adı k4-t3-{kart} olduğundan beklenti_kontrol.py'nin varsayılan yolu "
                      f"kuyruk/k4-t3-{kart}.beklenti.json kullanıldı). Kuyruk başlatılmadan ÖNCE yazıldı, koşum sonrası değiştirilmez. Metrik "
                      f"valfs_macro_f1 (ön-kayıt madde 1), yön max. Ebeveyn {eb} ({EBEVEYNLER[eb]['onek']}*; aynı (set,k,seed); run id'leri "
                      "_ebeveyn_runlari). TEK kuyruk: aşama 1 ve 2 kapıları kuyruk.py --kademeli tarafından otomatik koşar; aşama 3 son aşama → şef "
                      f"elle `beklenti_kontrol.py --kok WS --kuyruk k4-t3-{kart} --asama 3`. Ebeveyn-göreli kurallar (tavan, k=32 yön/teşhis) "
                      f"{eb}'nin ölçülmüş 5-seed hücre ortalamalarından mutlak sınırlara çevrildi; aşama 3'te k∈{{2,8}} hücreleri yalnız seed 2–4'ü "
                      "görür → kısmi-seed tavan İHLAL'i teşhis edilir, karar kartın 50-üçlü Wilcoxon kuralı + 5-seed hücre tavanıyla (k4_karar.py). "
                      "Kartın dizgi eşitlikleri (secim_sha256 = H02'ninki, secim_gomme = emrecan@7e10e2fb, secim_kural = kume_ici_rastgele, "
                      "govde_moduller ∋ Normalize, govde_tokenizer = XLM-R) ikincil_aralik ile sınanamadığından sarmalayıcı bayraklara çevirir "
                      "(secim_sha_H02_ayni, secim_gomme_emrecan, secim_kural_rastgele, govde_normalize, govde_sozluk). Kartın 'en az bir k≥4 "
                      "hücresinde kshot_ayni_H02 = 0' maddesi koşum başına sınanamaz → seçim dosyalarından koşumdan ÖNCE doğrulandı "
                      "(kontrol_cpu.py) ve koşum sonrası kshot_ayni_H02 alanından k4_karar öncesi okunur. ikincil_aralik metriği olmayan koşumu "
                      "atlar: metrik_ayni_<ref> yalnız kontrol satırında, kume_uyesi yalnız varyant kipinde yazılır. Aşama 1'de yalnız duman ve "
                      "kontrol satırının İKİSİNDE de anlamlı olan mekanik maddeler var (kontrol satırı ebeveyn gövdesi/öneksiz/ebeveyn seçimiyle "
                      "koşar); kartın varyanta özgü maddeleri aşama 2/3'te. Kartta OLMAYAN karar kuralı eklenmedi (tanı alanı "
                      "plasebo_metrik_ayni_<ebeveyn> yazılır, kural değildir).",
         "metrik": "valfs_macro_f1", "yon": "max", "asama": {}}
    k1 = [{"tur": "sonlu"}, {"tur": "min_kosum", "n": len(a1v)},
          {"tur": "aralik", "varyant": a1v[0], "alt": 0.0, "ust": 1.0, "kaynak": "metrik tanımı gereği [0,1] (duman, kısaltılmış)"},
          {"tur": "aralik", "varyant": K["kontrol_v"], "alt": kv, "ust": kv,
           "kaynak": f"EBEVEYN-EŞDEĞERİ KONTROL (kart {kart} 'Aşama-1 kontrol satırı': {' '.join(repr(x) if x == '' else x for x in K['kontrol_bayrak'])}, "
                     f"OffE k=8 s0 → {kontrol_ref['run']} valfs_macro_f1 = {kv!r} bit-bit; rakip/KURULUM.md §6: aynı seed → bit-bit aynı metrik). "
                     "Sarmalayıcı zincirinin ebeveyn yolunu bozmadığının kanıtı. Farklı → DUR, teşhis."}] + i1
    B["asama"]["1"] = {"aciklama": f"DUMAN — TSAT k=2 s0 kısaltılmış (--max-steps 10 --eval-limit 120; ebeveynin duman bayrakları) + kontrol satırı "
                                   f"{K['kontrol_v']} (OffE k=8 s0, tam protokol)", "kurallar": k1}
    a2 = defaultdict(list)
    for (k, s) in sorted(ONUCUS):
        for st in SETLER:
            a2[(st, k)].append(s)
    B["asama"]["2"] = {"aciklama": "ÖN-UÇUŞ — tam protokol, iki set × k∈{2, 8} × seed 0–1 (aşama 3 ızgarasının parçası; 8 koşum)",
                       "kurallar": [{"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}] + hucre_kurallari(a2) + i23}
    B["asama"]["3"] = {"aciklama": f"TAM — kalan {sum(len(v) for v in a3_hucreler.values())} koşum (k∈{{4,16,32}} × 5 seed, k∈{{2,8}} × seed 2–4). "
                                   "Kuyruğun son aşaması → otomatik kapı YOK; şef elle koşar.",
                       "kurallar": [{"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}, {"tur": "min_kosum", "n": 5}]
                       + hucre_kurallari(a3_hucreler) + i23}
    B["_ebeveyn_runlari"] = {f"{st}_k{k}_s{s}": EB[(st, k, s)]["run"] for st in SETLER for k in KLAR for s in SEEDLER}
    B[f"_{eb.lower()}_hucre_ort_5seed"] = {eb_hucre(st, k): round(eb_ort(st, k), 6) for st in SETLER for k in KLAR}
    B["_kontrol_referansi"] = {"varyant": K["kontrol_v"], "run": kontrol_ref["run"], "valfs_macro_f1": kv, "val_macro_f1": kontrol_ref["val"]}
    if kart in ("H05a", "H05b"):
        B["_h02_secim_sha256"] = {f"{st}_k{k}_s{s}": H02E[(st, k, s)]["sha"] for st in SETLER for k in KLAR for s in SEEDLER}
    if kart in ("H06a", "H06b"):
        d = WS / "varyantlar" / K["betik"].split("/")[1] / "kshot"
        B["_secim_dosyalari_sha256"] = {r["dosya"]: r["sha256"] for r in json.loads((d / "_ozet.json").read_text(encoding="utf-8"))}
    B["_kart"] = {"dosya": f"hipotezler/{kart}.md", "sha256": hashlib.sha256((WS / "hipotezler" / f"{kart}.md").read_bytes()).hexdigest()}
    B["_yazildi"] = datetime.now().isoformat(timespec="seconds")
    return B


H02E = {}


def main():
    p = argparse.ArgumentParser(allow_abbrev=False)
    p.add_argument("--kart", choices=sorted(KARTLAR), required=True)
    p.add_argument("--sil", action="store_true", help="henüz başlatılmamış kuyruk dosyasını sıfırdan yaz")
    p.add_argument("--kuru", action="store_true", help="yalnız planı yazdır")
    p.add_argument("--test-kok", default=None, help="YAPI TESTİ: çıktıyı bu dizine yaz (WS dışı geçici dizin)")
    p.add_argument("--test-ebeveyn", choices=["H02"], default=None, help="YAPI TESTİ: Dal-T kartını H02 koşumlarıyla vekil kur")
    a = p.parse_args()
    kart = a.kart
    K = KARTLAR[kart]
    AD = f"k4-t3-{kart}"
    eb = K["ebeveyn"]
    test = a.test_kok is not None
    if a.test_ebeveyn and not test:
        raise SystemExit("HATA: --test-ebeveyn yalnız --test-kok ile")
    kok = Path(a.test_kok).resolve() if test else WS
    if test:
        assert WS not in kok.parents and kok != WS, "test kökü WS dışında olmalı"
        (kok / "kuyruk").mkdir(parents=True, exist_ok=True)
    if not test:
        if (WS / "runs" / "kuyruklar" / f"{AD}.baslat.json").exists() or (WS / "runs" / "kuyruklar" / f"{AD}.KUYRUK.done").exists():
            raise SystemExit(f"HATA: {AD} başlatılmış; yeniden yazılamaz (yeni ad: {AD}-v2)")
        if any((WS / "runs").glob(f"*_{kart}_*")) or any((WS / "runs").glob(f"*_kontrol_{kart}_*")):
            raise SystemExit(f"HATA: runs/ altında {kart} koşumu var — beklenti 'koşumdan önce' yazılamaz")
    if K["dal"] == "T" and a.test_ebeveyn is None:
        if not (WS / "runs" / "kuyruklar" / "k4-t2-H04.KUYRUK.done").exists() or not (WS / "sonuclar" / "karar-H04.md").exists():
            raise SystemExit("HATA: Dal-T kartının ebeveyni H04 — H04 kuyruğu bitmeden ve sonuclar/karar-H04.md yazılmadan "
                             "kuyruk/beklenti yazılamaz (ebeveyn run id'leri + ebeveyn-göreli sınırlar H04'ün ölçümlerinden)")
    eb_satir = "H02" if a.test_ebeveyn else eb                       # satırların türetildiği ebeveyn kuyruğu
    H02E.update(kosumlar(EBEVEYNLER["H02"]["onek"]))
    EB = H02E if eb_satir == "H02" else kosumlar(EBEVEYNLER[eb]["onek"])
    S, duman = satirlar(EBEVEYNLER[eb_satir]["kuyruklar"], EBEVEYNLER[eb_satir]["onek"])
    # H02 seçim dosyaları donmuş mu (H05a/H05b/H06b hepsi H02 dosyalarına veya koşumlarına dayanır)
    for (st, k, s), e in H02E.items():
        f = WS / H02_KSHOT_REL / f"{st}_k{k}_s{s}.json"
        assert hashlib.sha256(f.read_bytes()).hexdigest() == e["sha"], f"H02 seçim dosyası değişmiş: {f}"
    if kart in ("H06a", "H06b"):                                     # varyant seçim dosyaları _ozet ile tutarlı
        d = WS / "varyantlar" / K["betik"].split("/")[1] / "kshot"
        oz = {r["dosya"]: r["sha256"] for r in json.loads((d / "_ozet.json").read_text(encoding="utf-8"))}
        assert len(oz) == 50 and all(hashlib.sha256((d / n).read_bytes()).hexdigest() == h for n, h in oz.items())
    dsure = [j_["sure_sn"] for j_ in (json.loads((d / ".done").read_text(encoding="utf-8"))
                                      for d in (WS / "runs").glob(f"*_duman_{EBEVEYNLER[eb_satir]['onek']}tsat_k2_s0") if (d / ".done").exists())
             if j_.get("rc") == 0]
    # süre tahmini gövdeye göre: e5 ve mmpnet aynı mimari/sözlük (XLM-R base) → H02 süreleri; H06a gövdesi emrecan → ebeveyn (H04) süreleri
    SR = EB if kart == "H06a" else H02E
    sure = {(st, k): mean(SR[(st, k, s)]["sure"] for s in SEEDLER) for st in SETLER for k in KLAR}
    plan = []   # (varyant, seed, asama, etiket, ebeveyn_run, kaynak_satir, komut, tahmini_dk)
    dk = turet(kart, eb_satir, duman)
    assert duman["seed"] == "0" and duman["varyant"].endswith("_tsat_k2")
    assert dk[dk.index("--max-len") + 2:dk.index("--seed")] == ["--max-steps", "10", "--eval-limit", "120"]
    plan.append(("duman_" + K["kalip"].format(s="tsat", k=2), 0, 1,
                 f"{kart} duman: {K['aciklama']} — tsatweets k=2 (kısaltılmış: 10 adım, 120 değerlendirme örneği)",
                 EB[("tsatweets", 2, 0)]["run"], duman, dk, (max(dsure) if dsure else 60.0) / 60))
    jk = S[("offenseval_tr", 8, 0)]
    kk = turet(kart, eb_satir, jk, kontrol=True)
    kref = EB[("offenseval_tr", 8, 0)]
    plan.append((K["kontrol_v"], 0, 1, f"{kart} ebeveyn-eşdeğeri kontrol ({' '.join(repr(x) if x == '' else x for x in K['kontrol_bayrak'])}) → "
                 f"{kref['run']} valfs'i bit-bit — offenseval_tr k=8", kref["run"], jk, kk, sure[("offenseval_tr", 8)] / 60))
    for s in (0, 1):
        for k in (2, 8):
            for st in SETLER:
                plan.append((K["kalip"].format(s=KISA[st], k=k), s, 2, f"{kart} {K['aciklama']} — {st} k={k} (ön-uçuş, tam protokol)",
                             EB[(st, k, s)]["run"], S[(st, k, s)], turet(kart, eb_satir, S[(st, k, s)]), sure[(st, k)] / 60))
    a3 = defaultdict(list)
    for s in SEEDLER:
        for k in KLAR:
            for st in SETLER:
                if (k, s) in ONUCUS:
                    continue
                plan.append((K["kalip"].format(s=KISA[st], k=k), s, 3, f"{kart} {K['aciklama']} — {st} k={k}",
                             EB[(st, k, s)]["run"], S[(st, k, s)], turet(kart, eb_satir, S[(st, k, s)]), sure[(st, k)] / 60))
                a3[(st, k)].append(s)
    izgara = [x for x in plan if x[2] in (2, 3)]
    assert len(izgara) == 50 and len({(x[0], x[1]) for x in izgara}) == 50
    for x in plan:                                                   # zaman/kural/gpu ebeveyn satırıyla aynı (kopyalanıyor)
        assert x[5]["gpu_zorunlu"] is True and x[5]["zaman_siniri_dk"] and x[5]["kural"]
    asm, dk_asm = defaultdict(int), defaultdict(float)
    for x in plan:
        asm[x[2]] += 1
        dk_asm[x[2]] += x[7]
    toplam = sum(x[7] for x in plan)
    print(f"{AD}{' [YAPI TESTİ: ebeveyn vekili ' + eb_satir + ']' if test else ''}: {len(plan)} satır (aşama {dict(asm)}), "
          f"tahmini ≈{toplam:.0f} dk (aşama başına {', '.join(f'{k}: {v:.1f} dk' for k, v in sorted(dk_asm.items()))}; "
          f"{eb_satir} ölçülen hücre süreleri)")
    jq = kok / "kuyruk" / f"{AD}.jsonl"
    if a.kuru:
        for x in plan:
            print(x[2], x[0], x[1], "eb", x[4], " ".join(repr(c) if (c == "" or " " in c) else c for c in x[6][1:]))
        return 0
    if jq.exists():
        if not a.sil:
            raise SystemExit(f"HATA: {jq} var (--sil ile sıfırdan yaz)")
        jq.unlink()
    for (v, s, asama, et, ebr, j, kom, _) in plan:
        ekle(kok, AD, kart, v, s, asama, et, ebr, j, kom)
    B = beklenti(kart, eb_satir, EB, [x[0] for x in plan if x[2] == 1], a3, kref)
    B["_tahmini_dk"] = round(toplam, 1)
    if test:
        B["_YAPI_TESTI"] = f"GEÇERSİZ — ebeveyn vekili {eb_satir}; gerçek beklenti değildir"
    (kok / "kuyruk" / f"{AD}.beklenti.json").write_text(json.dumps(B, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"yazıldı: {jq} ve {AD}.beklenti.json (BAŞLATILMADI)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
