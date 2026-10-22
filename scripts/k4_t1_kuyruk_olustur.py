#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
k4_t1_kuyruk_olustur.py — K4 tur-1 kartları (H01, H02, H03) için kademeli kuyrukları ve ön-kayıtlı beklenti
dosyalarını yazar. Kuyrukları BAŞLATMAZ (kosum-izleme.md K1: yalnız şef başlatır). Orkestra Python'u ile:
  $PY scripts/k4_t1_kuyruk_olustur.py [--sil] [--kuru]

Satırlar ebeveyn satırlarından TÜRETİLİR: kuyruk/_bolunmus/k3-baseline.jsonl içindeki `baseline_setfit_mmpnet_*`
satırları alınır; komutta yalnız (i) betik yolu (scripts/rakip_kos.py → varyantlar/<ad>/varyant_kos.py) ve
(ii) kartın değişkeni değişir (H01: --model; H02: --secim kmeans; H03: --onisleme metasil). Geri kalan her argüman,
zaman sınırı, kural ve gpu_zorunlu ebeveynle birebir aynı olduğu assert edilir (tek değişken kuralı, M5 aynı seed'ler).

Aşamalar (kartlar "Bütçe"): 1 duman TSAT k=2 s0 kısaltılmış (ebeveyn dumanının bayrakları: --max-steps 10
--eval-limit 120) [+ H02/H03: ebeveyn-eşdeğeri kontrol satırı OffE k=8 s0 — kart "Uygulama notu": varsayılan yol
ebeveyni bit-bit üretmeli]; 2 ön-uçuş k∈{2,8} × seed 0–1 × 2 set (tam protokol, ızgaranın parçası); 3 kalan 42.
Bölme (2 sa arka plan sınırı; hedef parça ≤ ~75 dk): süre tahmini = ebeveyn koşumlarının ölçülen hücre süreleri
(.done sure_sn ortalaması). kuyruk_bol.py'nin zaman_siniri/3 tahmini tweet setlerinde ≈3× fazla (15 dk sınır → 5 dk
tahmin; ölçülen 0.4–4.2 dk) → burada ölçülen süre kullanılır. p01 = a1 + a2 + seed 0–2'nin kalanı; p02 = seed 3–4.
Her parçanın beklentisi aynı ön-kayıtlı kurallardır; ebeveyn-göreli eşikler o parçanın aşama-3 seed'leriyle eşleşir.
"""
import argparse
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
KAYNAK = WS / "kuyruk" / "_bolunmus" / "k3-baseline.jsonl"
SETLER = ["offenseval_tr", "tsatweets"]
KISA = {"offenseval_tr": "offe", "tsatweets": "tsat"}
KLAR = [2, 4, 8, 16, 32]
SEEDLER = [0, 1, 2, 3, 4]
ONUCUS = {(k, s) for k in (2, 8) for s in (0, 1)}
PARCA = {"p01": [0, 1, 2], "p02": [3, 4]}
M_MMPNET = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
M_EMRECAN = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"

KARTLAR = {
    "H01": {"ad": "H01_setfit_emrecan", "dizin": "H01_setfit_emrecan", "kalip": "H01_setfit_emrecan_{s}_k{k}",
            "degis": ("model", M_EMRECAN), "kontrol": None, "tavan": 0.20, "teshis32": 0.10,
            "aciklama": "SetFit gövdesi mmpnet → emrecan/bert-base-turkish-cased-mean-nli-stsb-tr@7e10e2fb",
            "esik": "+0.10 (İNCELE eşiği; kart 'Literatürde görülmemiş kadar iyi': çıpa §5 satır 2 ve kütüphane A4 üst sınırı 10)"},
    "H02": {"ad": "H02_kmeans", "dizin": "H02_kmeans", "kalip": "H02_setfit_mmpnet_kmeans_{s}_k{k}",
            "degis": ("bayrak", ["--secim", "kmeans"]), "kontrol": ("kontrol_H02_ilkk_offe_k8", ["--secim", "ilk_k"]),
            "tavan": 0.14, "teshis32": 0.10,
            "aciklama": "k-shot seçimi rastgele → sınıf-içi k-means temsilci (seed'in 10·k havuzu)",
            "esik": "+0.07 (İNCELE eşiği; kart: Pecher ve ark. arXiv:2402.03038 ACSESS 1-shot metin +7 puan)"},
    "H03": {"ad": "H03_metasil", "dizin": "H03_metasil", "kalip": "H03_setfit_mmpnet_metasil_{s}_k{k}",
            "degis": ("bayrak", ["--onisleme", "metasil"]), "kontrol": ("kontrol_H03_onislemeyok_offe_k8", ["--onisleme", "yok"]),
            "tavan": 0.10, "teshis32": 0.08,
            "aciklama": "URL/@USER/check-in meta-belirteç silme (train + çıkarım)",
            "esik": "+0.05 (İNCELE eşiği; kart: çıpa §5 satır 3 '> +5 puan'; en yüksek bildirilen artırma kazancı +3.0, Wei & Zou 2019)"},
}

UST = {"offenseval_tr": (0.80, "OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5)"),
       "tsatweets": (0.70, "TSATweets tam-veri BERTurk-LoRA 0.706±0.010 wF1 (TurkishBERTweet Tab.6) → k-shot ≥0.70 sızıntı şüphesi (literatur-cipa §5)")}
ALT = {("offenseval_tr", True): (0.333, "k=2: dengeli valfs'te (100/100) en kötü sabit tahmincinin makro-F1'i 0.333; altı = anti-öğrenme"),
       ("tsatweets", True): (0.167, "k=2: dengeli valfs'te (100/100/100) en kötü sabit tahmincinin makro-F1'i 0.167; altı = anti-öğrenme"),
       ("offenseval_tr", False): (0.443, "k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.500 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3)"),
       ("tsatweets", False): (0.276, "k≥4: tek-biçimli rastgele tahminin dengeli valfs makro-F1'i 0.333 − seed marjı 2σ/√n = 0.057 (σ = 0.049 Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std, n=3)")}


def ebeveyn():
    """(set, k, seed) → (run_id, valfs, sure_sn) — yalnız rc=0 + metrics_var; duman/yetim hariç."""
    E = {}
    for d in (WS / "runs").iterdir():
        cfg, done = d / "config.json", d / ".done"
        if not (cfg.exists() and done.exists()):
            continue
        c = json.loads(cfg.read_text(encoding="utf-8"))
        j = json.loads(done.read_text(encoding="utf-8"))
        v = c.get("varyant", "")
        if not v.startswith("baseline_setfit_mmpnet_") or j.get("rc") != 0 or not j.get("metrics_var"):
            continue
        kisa, kk = v.split("_")[-2], int(v.split("_k")[-1])
        st = {"offe": "offenseval_tr", "tsat": "tsatweets"}.get(kisa)
        if st is None:
            continue
        anahtar = (st, kk, int(c["seed"]))
        assert anahtar not in E, f"birden fazla ebeveyn: {anahtar}"
        E[anahtar] = (c["run_id"], float(j["metrics"]["valfs_macro_f1"]), float(j["sure_sn"]))
    assert len(E) == 50, f"ebeveyn 50 koşum değil: {len(E)}"
    return E


def kaynak_satirlar():
    S = {}
    duman = None
    for l in KAYNAK.read_text(encoding="utf-8").splitlines():
        if not l.strip():
            continue
        j = json.loads(l)
        if j["varyant"] == "duman_setfit_mmpnet_offe_k2":
            duman = j
        if j["varyant"].startswith("baseline_setfit_mmpnet_"):
            kom = j["komut"]
            st = kom[kom.index("--set") + 1]
            S[(st, int(kom[kom.index("--k") + 1]), int(j["seed"]))] = j
    assert len(S) == 50 and duman is not None
    return S, duman


def turet(kart, j):
    """Ebeveyn satırının komutundan varyant komutu; yalnız betik yolu + kart değişkeni değişir."""
    kom = list(j["komut"])
    assert kom[1] == "scripts/rakip_kos.py"
    yeni = list(kom)
    yeni[1] = f"varyantlar/{kart['dizin']}/varyant_kos.py"
    tur, deger = kart["degis"]
    if tur == "model":
        i = yeni.index("--model") + 1
        assert yeni[i] == M_MMPNET
        yeni[i] = deger
    else:
        yeni = yeni[:2] + list(deger) + yeni[2:]
    # tek-değişken denetimi: farklar yalnız beklenen yerlerde
    a = [x for x in kom[2:] if x != M_MMPNET]
    b = [x for x in yeni[2:] if x not in (M_EMRECAN, M_MMPNET) and x not in (deger if tur == "bayrak" else [])]
    assert a == b, (a, b)
    return yeni


def ekle(ad, varyant, seed, asama, etiket, hip, eb_run, j, komut, kuru):
    cmd = [sys.executable, str(SK / "kuyruk.py"), "--kok", str(WS), "ekle", ad, "--varyant", varyant, "--seed", str(seed),
           "--asama", str(asama), "--etiket", etiket, "--hipotez", hip, "--ebeveyn", eb_run,
           "--zaman-siniri-dk", str(j["zaman_siniri_dk"]), "--kural", j["kural"]]
    if j.get("gpu_zorunlu"):
        cmd.append("--gpu-zorunlu")
    cmd += ["--"] + komut
    if kuru:
        return
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit(f"ekle başarısız: {r.stdout}\n{r.stderr}")


def beklenti(hip, kart, E, satirlar_a3, a1_varyantlar, kontrol_deger):
    """satirlar_a3: bu parçanın aşama-3 (set,k,seed) listesi. → beklenti sözlüğü."""
    ad = kart["kalip"]
    hucre = lambda st, k: ad.format(s=KISA[st], k=k)  # noqa: E731

    def eb_ort(st, k, seeds):
        return mean(E[(st, k, s)][1] for s in seeds)

    def eb_ids(st, k, seeds):
        return ", ".join(E[(st, k, s)][0] for s in seeds)

    def hucre_kurallari(hucreler):
        K = []
        for (st, k), seeds in sorted(hucreler.items(), key=lambda x: (x[0][0], x[0][1])):
            alt, alt_k = ALT[(st, k == 2)]
            ust, ust_k = UST[st]
            K.append({"tur": "aralik", "varyant": hucre(st, k), "alt": alt, "ust": ust, "kaynak": f"alt: {alt_k}; üst: {ust_k} (kart {hip} beklenti taslağı)"})
            e = eb_ort(st, k, seeds)
            K.append({"tur": "aralik", "varyant": hucre(st, k), "alt": 0.0, "ust": round(e + kart["tavan"], 6),
                      "kaynak": f"TAVAN (ebeveyn-göreli): hücre ort. − ebeveyn hücre ort. ≤ +{kart['tavan']:.2f} = kart eşiği {kart['esik']} × 2 "
                                f"(hücre gürültüsü payı, hata-analizi §5). Ebeveyn aynı seed'ler {seeds}: ort {e:.6f} ({eb_ids(st, k, seeds)}). "
                                "beklenti_kontrol 'tavan' türü yalnız aynı kuyruktaki referansı okuduğu için mutlak üst sınıra çevrildi."})
            if k == 32:
                K.append({"tur": "aralik", "varyant": hucre(st, k), "alt": round(e - kart["teshis32"], 6), "ust": 1.0,
                          "kaynak": f"YÖN/TEŞHİS (kart, k=32): varyant − ebeveyn ≥ −{kart['teshis32']:.2f} (ebeveyn k=32 std 0.016–0.018; "
                                    f"daha büyük düşüş = kurulum/uygulama hatası → teşhis, ÖLDÜR değil). Ebeveyn seed {seeds}: ort {e:.6f}."})
        return K

    ikincil = [("gpu_tasma", 0, 0), ("egitim_sure_sn", 1, 900), ("max_len", 256, 256), ("val_macro_f1", 0, 1), ("valfs_macro_f1", 0, 1)]
    if hip == "H01":
        ikincil += [("param_sayisi", 1.10e8, 1.12e8), ("dondur_gomme", 1, 1), ("grad_ckpt", 1, 1), ("govde_max_seq_length", 256, 256),
                    ("govde_sozluk", 32000, 32000)]
        mek = []
    elif hip == "H02":
        mek = [("kshot_gecerli", 1, 1), ("kshot_ayni_ebeveyn", 0, 0), ("secim_bos_kume_doldurma", 0, 0)]
    else:
        mek = [("onisleme_silinen_belirtec_val", 1, 1e9), ("onisleme_bos_kalan_oran_val", 0, 0.02), ("kshot_ayni_ebeveyn", 1, 1)]
    ik = lambda L: [{"tur": "ikincil_aralik", "metrik": m, "alt": a, "ust": u} for m, a, u in L]  # noqa: E731

    a2 = defaultdict(list)
    for (k, s) in sorted(ONUCUS):
        for st in SETLER:
            a2[(st, k)].append(s)
    a3 = defaultdict(list)
    for (st, k, s) in satirlar_a3:
        a3[(st, k)].append(s)
    B = {"_aciklama": f"ÖN-KAYIT (kart {hip}: {kart['aciklama']}; hipotezler/{hip}.md 'Beklenti dosyası taslağı'). Kuyruk başlatılmadan "
                      "ÖNCE yazıldı, koşum sonrası değiştirilmez. Metrik valfs_macro_f1 (ön-kayıt madde 1). Ebeveyn baseline_setfit_mmpnet "
                      "(K3 k3-baseline koşumları; aynı (set,k,seed)). beklenti_kontrol.py yalnız aynı kuyruğun koşumlarını okuduğundan "
                      "ebeveyn-göreli kurallar (tavan, k=32 yön/teşhis) ebeveynin ölçülmüş, eşleşen-seed hücre ortalamalarından mutlak "
                      "sınırlara çevrildi (kaynak alanlarında run id'leri). Son aşama kuyrukta kapılanmaz; aşama-3 kuralları şefin "
                      "elle `beklenti_kontrol.py --asama 3` koşumu içindir. Karar (TUT/ÖLDÜR/İNCELE) bu dosyadan DEĞİL, kartın "
                      "50-üçlü Wilcoxon kuralından verilir (deney-tahlilci).",
         "metrik": "valfs_macro_f1", "yon": "max", "asama": {}}
    if a1_varyantlar:
        k1 = [{"tur": "sonlu"}, {"tur": "min_kosum", "n": len(a1_varyantlar)},
              {"tur": "aralik", "varyant": a1_varyantlar[0], "alt": 0.0, "ust": 1.0, "kaynak": "metrik tanımı gereği [0,1] (duman, kısaltılmış)"}]
        if kontrol_deger is not None:
            kv, deger, run = kontrol_deger
            k1.append({"tur": "aralik", "varyant": kv, "alt": deger, "ust": deger,
                       "kaynak": f"EBEVEYN-EŞDEĞERİ KONTROL: sarmalayıcı yolu, manipülasyon kapalı → ebeveyni bit-bit üretmeli "
                                 f"({run} valfs_macro_f1 = {deger!r}; rakip/KURULUM.md §6: aynı seed → bit-bit aynı metrik; kart {hip} 'Uygulama notu')"})
        k1 += ik([("gpu_tasma", 0, 0)] + ([("param_sayisi", 1.10e8, 1.12e8), ("dondur_gomme", 1, 1), ("grad_ckpt", 1, 1),
                                             ("govde_max_seq_length", 256, 256), ("govde_sozluk", 32000, 32000)] if hip == "H01" else [])
                 + ([("kshot_gecerli", 1, 1)] if hip == "H02" else []) + ([("kshot_ayni_ebeveyn", 1, 1)] if hip == "H03" else []))
        B["asama"]["1"] = {"aciklama": "DUMAN — TSAT k=2 s0 kısaltılmış (--max-steps 10 --eval-limit 120; ebeveyn dumanıyla aynı bayraklar)"
                                       + (" + ebeveyn-eşdeğeri kontrol satırı (OffE k=8 s0, tam protokol)" if kontrol_deger else ""),
                           "kurallar": k1}
        B["asama"]["2"] = {"aciklama": "ÖN-UÇUŞ — tam protokol, iki set × k∈{2 (en zor), 8} × seed 0–1 (aşama 3 ızgarasının parçası)",
                           "kurallar": [{"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}]
                           + hucre_kurallari(a2) + ik(ikincil + mek)}
    B["asama"]["3"] = {"aciklama": f"TAM — bu parçanın aşama-3 koşumları ({len(satirlar_a3)}); ebeveyn-göreli eşikler bu parçanın seed'leriyle eşleşir",
                       "kurallar": [{"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}, {"tur": "min_kosum", "n": 5}]
                       + hucre_kurallari(a3) + ik(ikincil + mek)}
    B["_ebeveyn_runlari"] = {f"{st}_k{k}_s{s}": E[(st, k, s)][0] for st in SETLER for k in KLAR for s in SEEDLER}
    B["_yazildi"] = datetime.now().isoformat(timespec="seconds")
    return B


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sil", action="store_true", help="henüz başlatılmamış k4-t1-* kuyruk dosyalarını sıfırdan yaz")
    p.add_argument("--kuru", action="store_true", help="yalnız planı yazdır")
    p.add_argument("--yalniz", nargs="*", default=list(KARTLAR))
    a = p.parse_args()
    E = ebeveyn()
    S, duman = kaynak_satirlar()
    sure = {(st, k): mean(E[(st, k, s)][2] for s in SEEDLER) for st in SETLER for k in KLAR}
    for hip in a.yalniz:
        kart = KARTLAR[hip]
        plan = {"p01": [], "p02": []}
        # aşama 1
        jt = S[("tsatweets", 2, 0)]
        dk = turet(kart, jt)
        i = dk.index("--seed")
        dk = dk[:i] + ["--max-steps", "10", "--eval-limit", "120"] + dk[i:]
        assert duman["komut"][duman["komut"].index("--max-steps"):duman["komut"].index("--seed")] == ["--max-steps", "10", "--eval-limit", "120"]
        dv = "duman_" + kart["kalip"].format(s="tsat", k=2)
        plan["p01"].append((dv, 0, 1, f"{hip} duman: {kart['aciklama']} — tsatweets k=2 (kısaltılmış: 10 adım, 120 değerlendirme örneği)",
                            E[("tsatweets", 2, 0)][0], jt, dk, 0.5))
        kontrol_deger = None
        if kart["kontrol"]:
            kv, bay = kart["kontrol"]
            jk = S[("offenseval_tr", 8, 0)]
            kk = list(jk["komut"])
            kk[1] = f"varyantlar/{kart['dizin']}/varyant_kos.py"
            kk = kk[:2] + bay + kk[2:]
            plan["p01"].append((kv, 0, 1, f"{hip} ebeveyn-eşdeğeri kontrol ({' '.join(bay)}): sarmalayıcı yolu ebeveyni bit-bit üretmeli — offenseval_tr k=8",
                                E[("offenseval_tr", 8, 0)][0], jk, kk, sure[("offenseval_tr", 8)] / 60))
            kontrol_deger = (kv, E[("offenseval_tr", 8, 0)][1], E[("offenseval_tr", 8, 0)][0])
        # aşama 2 (ebeveynin sırası: seed → k → set)
        for s in (0, 1):
            for k in (2, 8):
                for st in SETLER:
                    j = S[(st, k, s)]
                    plan["p01"].append((kart["kalip"].format(s=KISA[st], k=k), s, 2,
                                        f"{hip} {kart['aciklama']} — {st} k={k} (ön-uçuş, tam protokol)", E[(st, k, s)][0], j, turet(kart, j),
                                        sure[(st, k)] / 60))
        # aşama 3 (seed-major; ön-uçuş hücreleri atlanır)
        a3 = {"p01": [], "p02": []}
        for s in SEEDLER:
            parca = "p01" if s in PARCA["p01"] else "p02"
            for k in KLAR:
                for st in SETLER:
                    if (k, s) in ONUCUS:
                        continue
                    j = S[(st, k, s)]
                    plan[parca].append((kart["kalip"].format(s=KISA[st], k=k), s, 3, f"{hip} {kart['aciklama']} — {st} k={k}",
                                        E[(st, k, s)][0], j, turet(kart, j), sure[(st, k)] / 60))
                    a3[parca].append((st, k, s))
        for parca, satirlar in plan.items():
            ad = f"k4-t1-{hip}-{parca}"
            jq = WS / "kuyruk" / f"{ad}.jsonl"
            if (WS / "runs" / "kuyruklar" / f"{ad}.baslat.json").exists():
                raise SystemExit(f"HATA: {ad} başlatılmış; yeniden yazılamaz (yeni ad: {ad}-v2)")
            if jq.exists() and not a.kuru:
                if not a.sil:
                    raise SystemExit(f"HATA: {jq} var (--sil ile sıfırdan yaz)")
                jq.unlink()
            toplam = sum(x[7] for x in satirlar)
            asm = defaultdict(int)
            for x in satirlar:
                asm[x[2]] += 1
            print(f"{ad}: {len(satirlar)} satır (aşama {dict(asm)}), tahmini ≈{toplam:.0f} dk (ebeveyn ölçülen süreleri)")
            for (v, s, asama, et, eb, j, kom, _) in satirlar:
                ekle(ad, v, s, asama, et, hip, eb, j, kom, a.kuru)
            a1v = [x[0] for x in satirlar if x[2] == 1]
            B = beklenti(hip, kart, E, a3[parca], a1v if parca == "p01" else [], kontrol_deger if parca == "p01" else None)
            if not a.kuru:
                (WS / "kuyruk" / f"{ad}.beklenti.json").write_text(json.dumps(B, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
