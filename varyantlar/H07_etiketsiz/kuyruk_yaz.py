#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H07 (E3) kuyrukları + beklenti dosyaları (kart hipotezler/H07.md D5, "Beklenti dosyası taslağı", Bütçe/kırpma sırası).
Kuyruğu BAŞLATMAZ (kosum-izleme.md K1: yalnız şef). Satırlar `kuyruk.py --kok WS ekle` ile yazılır; beklenti dosyası satırlardan ÖNCE.
runs/ altına YAZMAZ (yalnız H01/kök koşumlarının config/.done/metrics.json ve süre alanlarını okur). test.jsonl/metrics_test.json OKUNMAZ.

  e3-H07-val  (A2): H07 50 + R 50 + H07T (tetiklenen OffE/TSAT üçlüleri)              aşama 2 = k∈{2,8} × s0–1, aşama 3 = kalan
  e3-H07-test (A3): test_H01 50 + test_H07 50 + test_R 50 + test_H07T (tetiklenen)      aşama 1 = 3 satır (zincir), 2 = k∈{2,8}×s0–1, 3 = kalan
                     → H07/R/H07T satırları A2 koşumlarına `--val-referans auto` ile bağlıdır: A2 BİTMEDEN BAŞLATILMAZ.
  e3-H07-ttc  (A4): test_H07 TTC 25 + test_R TTC k∈{2,4,8} 15 + test_H07T TTC (tetiklenen k≤8)
Kırpma sırası (kart Bütçe; kümülatif E3 > 10 sa öngörülürse sırayla düşer): (1) H07T test + TTC, (2) R TTC k=8, (3) R TTC k=4.
Satırlar kuyruk SONUNA bu sıranın TERSİYLE konur → kuyruğun sonundan kesmek kırpma sırasını uygular.
Kullanım (WS kökü): env/.venv/Scripts/python.exe varyantlar/H07_etiketsiz/kuyruk_yaz.py [--kuru]
"""
import json
import statistics as st
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
sys.path.insert(0, str(WS / "varyantlar" / "_ortak"))
import varyant_kosum as vkos  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
KUYRUK = WS / "orkestra"  # depo düzeni / "kuyruk.py"
PY = str(WS / "env" / ".venv" / "Scripts" / "python.exe")
BETIK = "varyantlar/H07_etiketsiz/varyant_kos.py"
H01_BETIK = "varyantlar/H01_setfit_emrecan/varyant_kos.py"
EMRECAN = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
SETLER = {"offenseval_tr": "offe", "tsatweets": "tsat", "ttc3600": "ttc"}
C = {"offenseval_tr": 2, "tsatweets": 3, "ttc3600": 6}
KLAR, SEEDLER = [2, 4, 8, 16, 32], [0, 1, 2, 3, 4]
KOL_AD = {"h07": "H07_setfit_emrecan_etksiz", "r": "H07R_setfit_emrecan_etkrast", "h07t": "H07T_setfit_emrecan_etksiz_tamam"}
KURAL = json.dumps({"nan_kes": True, "sabit_sn": 900, "ilerleme_zorunlu_sn": 900})
ZAMAN = {"offenseval_tr": 15.0, "tsatweets": 15.0}
ZAMAN_TTC = {2: 15.0, 4: 20.0, 8: 30.0, 16: 55.0, 32: 110.0}      # k5-test-ttc-H04 satırlarıyla aynı
KART_SHA = "167f9a5fb77765b56e14cf20605445ad5df9230b8145194706d9b1b8199d2ce7"
KUYRUKLAR = ("e3-H07-val", "e3-H07-test", "e3-H07-ttc")

ARALIK_KAYNAK = {
    "offenseval_tr": (0.333, 0.80, "alt: en kötü sabit tahmincinin dengeli valfs (100/100) makro-F1'i 0.333 — kart H07 beklenti taslağı: "
                      "eksik sınıf/tek sınıf bu kartta MEŞRU sonuç olduğundan tüm k için bu alt sınır (H01'in k≥4 alt sınırı 0.443 "
                      "kullanılmaz); altı = anti-öğrenme. üst: OffensEval-TR tam-veri SOTA makro-F1 0.8258 (Zampieri 2020 Tab.11), "
                      "BERTurk 0.823 (Mukayese Tab.8) → k-shot ≥0.80 sızıntı şüphesi (literatur-cipa §5; kart 'SOTA tavanı' KIRMIZI)"),
    "tsatweets": (0.167, 0.70, "alt: en kötü sabit tahmincinin dengeli valfs (100/100/100) makro-F1'i 0.167 — kart H07 beklenti taslağı "
                  "(tüm k; H01'in k≥4 alt sınırı 0.276 kullanılmaz, eksik sınıf meşru). üst: kart 'SOTA tavanı' TSAT ≥ 0.70 → KIRMIZI "
                  "(H01–H06a beklentileriyle aynı çıpa)"),
    "ttc3600": (0.0427, 0.98, "alt: en kötü sabit tahmincinin TTC val makro-F1'i 0.0427 (val dağılımı 58/50/56/59/59/58; tüm k — kart "
                "taslağı: eksik sınıf meşru). üst: k5-ttc-H04 / k3-baseline-ttc ile aynı (EK 2026-10-02: 0.92 → 0.98; "
                "sonuclar/teshis-k3-ttc-tavan.md)"),
}


def kosum_varsa(v, s):
    try:
        return vkos.kosum_bul(v, s)
    except SystemExit:
        return None


def m(d, a="valfs_macro_f1"):
    return json.loads((d / "metrics.json").read_text(encoding="utf-8"))[a]


def sure(d):
    return float(json.loads((d / ".done").read_text(encoding="utf-8"))["sure_sn"])


def kopru(set_adi, k, s):
    return ["--yontem", "setfit", "--model", EMRECAN, "--set", set_adi, "--k", str(k), "--max-len", "256",
            "--seed", str(s), "--out", "{RUN_DIR}/metrics.json"]


def main():
    kuru = "--kuru" in sys.argv
    for q in KUYRUKLAR:
        if (WS / "kuyruk" / f"{q}.jsonl").exists() and not kuru:
            raise SystemExit(f"HATA: kuyruk/{q}.jsonl zaten var — üzerine yazılmaz (yeni ad: {q}-v2)")
    kontrol = json.loads((HERE / "kshot" / "_kontrol.json").read_text(encoding="utf-8"))
    if not all(kontrol.get(k) for k in ("M1_gecti", "M2_gecti", "M3_gecti", "on_denetim_gecti")):
        raise SystemExit("HATA: A0 denetimleri geçmemiş — kuyruk yazılmaz")
    ozet = json.loads((HERE / "kshot" / "_ozet.json").read_text(encoding="utf-8"))
    oz = {(r["set"], r["k"], r["seed"], r["kol"]): r for r in ozet}
    kisa2set = {v: k for k, v in SETLER.items()}

    # ── referanslar: H01 val koşumları (OffE/TSAT), kök TTC; süre tahminleri ölçülmüş koşumlardan ──
    H01, KOK, SURE_VAL, SURE_TEST = {}, {}, {}, {}
    for set_adi, kisa in SETLER.items():
        for k in KLAR:
            for s in SEEDLER:
                if kisa != "ttc":
                    H01[(set_adi, k, s)] = vkos.kosum_bul(f"H01_setfit_emrecan_{kisa}_k{k}", s)
                else:
                    KOK[(set_adi, k, s)] = vkos.kosum_bul(f"baseline_setfit_mmpnet_ttc_k{k}", s)
            if kisa != "ttc":
                SURE_VAL[(set_adi, k)] = st.mean(sure(H01[(set_adi, k, s)]) for s in SEEDLER)
                t = [kosum_varsa(f"test_H04_setfit_emrecan_h02sec_{kisa}_k{k}", s) for s in SEEDLER]
                SURE_TEST[(set_adi, k)] = st.mean(sure(d) for d in t if d) if any(t) else SURE_VAL[(set_adi, k)] * 1.2
            else:
                import glob
                ds = [Path(p).parent for p in glob.glob(str(WS / "runs" / f"*_test_H04_setfit_emrecan_h02sec_ttc_k{k}_s*" / ".done"))]
                ok = [d for d in ds if json.loads((d / ".done").read_text(encoding="utf-8")).get("rc") == 0]
                SURE_TEST[(set_adi, k)] = st.mean(sure(d) for d in ok)
    SABIT_SN = 25.0

    def tahmini(set_adi, k, s, kol, test):
        r = oz[(SETLER[set_adi], k, s, kol)]
        if r["egitilemedi"]:
            return SABIT_SN
        taban = (SURE_TEST if test else SURE_VAL)[(set_adi, k)]
        return taban * r["n"] / (k * C[set_adi])

    satirlar = {q: [] for q in KUYRUKLAR}

    def ekle(q, asama, varyant, s, etiket, ebeveyn, komut, set_adi, k, sn, kirp=None):
        satirlar[q].append(dict(asama=asama, varyant=varyant, seed=s, etiket=etiket, ebeveyn=ebeveyn, komut=komut,
                                zaman=(ZAMAN.get(set_adi) or ZAMAN_TTC[k]), sn=sn, kirp=kirp, set=set_adi, k=k))

    def tetik(set_adi, k, s):
        return bool(oz[(SETLER[set_adi], k, s, "h07t")]["tetik"])

    on_ucus = lambda k, s: k in (2, 8) and s in (0, 1)  # noqa: E731
    MMPNET = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"

    # ── A1 (aşama 1; GPU E2 ile paylaşımlı olduğundan foreground yerine kuyrukta — H06a/K5 deseni) ──
    q = "e3-H07-val"
    ref_k8 = H01[("tsatweets", 2, 0)]
    ekle(q, 1, "duman_H07_setfit_emrecan_etksiz_tsat_k2", 0,
         "H07 A1 duman (kısaltılmış: 10 adım, 120 değerlendirme örneği) — H07 seçimi bu üçlüde notr'u içermez → P0 sütun genişletmesi — tsatweets k=2",
         ref_k8.name, [PY, BETIK, "--kol", "h07"] + kopru("tsatweets", 2, 0)[:-2] + ["--max-steps", "10", "--eval-limit", "120", "--out", "{RUN_DIR}/metrics.json"],
         "tsatweets", 2, 40.0)
    ekle(q, 1, "duman_H07R_setfit_emrecan_etkrast_offe_k2", 1,
         "H07 A1 duman (kısaltılmış) — R seçimi bu üçlüde tek sınıf [4,0] → sabit tahminci yolu (egitilemedi=1) — offenseval_tr k=2",
         H01[("offenseval_tr", 2, 1)].name,
         [PY, BETIK, "--kol", "r"] + kopru("offenseval_tr", 2, 1)[:-2] + ["--max-steps", "10", "--eval-limit", "120", "--out", "{RUN_DIR}/metrics.json"],
         "offenseval_tr", 2, 30.0)
    ref = WS / "runs" / "20261001-181515_H01_setfit_emrecan_offe_k8_s0"
    assert ref == H01[("offenseval_tr", 8, 0)], "M4 referansı kosum_bul ile uyuşmuyor"
    ekle(q, 1, "kontrol_H07_tabakali_offe_k8", 0,
         f"H07 A1 M4 kontrol: --secim tabakali + emrecan → {ref.name} valfs/val/doğruluk + tahmin vektörü bit-bit — offenseval_tr k=8",
         ref.name, [PY, BETIK, "--secim", "tabakali", "--ref-val", f"runs/{ref.name}"] + kopru("offenseval_tr", 8, 0),
         "offenseval_tr", 8, SURE_VAL[("offenseval_tr", 8)])
    q = "e3-H07-ttc"
    kok_v = KOK[("ttc3600", 2, 0)]
    kok_t = kosum_varsa("test_baseline_setfit_mmpnet_ttc_k2", 0)
    ekle(q, 1, "kontrol_H07_tabakali_mmpnet_ttc_k2", 0,
         f"H07 A1 M4 kontrol (TTC): --secim tabakali + mmpnet + test kipi → {kok_v.name} val/tahmin ve {kok_t.name} test tahmin vektörü (==) — ttc3600 k=2",
         kok_v.name, [PY, BETIK, "--secim", "tabakali", "--test-kipi", "--ref-val", f"runs/{kok_v.name}", "--ref-test", f"runs/{kok_t.name}",
                      "--yontem", "setfit", "--model", MMPNET, "--set", "ttc3600", "--k", "2", "--max-len", "256", "--seed", "0",
                      "--out", "{RUN_DIR}/metrics.json"],
         "ttc3600", 2, SURE_TEST[("ttc3600", 2)])

    # ── A2 val ──
    q = "e3-H07-val"
    for asama in (2, 3):
        for s in SEEDLER:
            for set_adi in ("offenseval_tr", "tsatweets"):
                kisa = SETLER[set_adi]
                for k in KLAR:
                    if on_ucus(k, s) != (asama == 2):
                        continue
                    for kol in ("h07", "r", "h07t"):
                        if kol == "h07t" and not tetik(set_adi, k, s):
                            continue
                        r = oz[(kisa, k, s, kol)]
                        ek = f"; sabit tahminci (P0, egitilemedi)" if r["egitilemedi"] else (f"; eksik sınıf {r['eksik_sinif']}" if r["eksik_sinif"] else "")
                        ekle(q, asama, f"{KOL_AD[kol]}_{kisa}_k{k}", s,
                             f"H07 A2 val — kol {kol.upper()} ({'global k-means emrecan' if kol == 'h07' else ('havuz öneki/rastgele' if kol == 'r' else 'P1 tamamlama, e=' + str(r['ek_etiket']))}), "
                             f"etiket bütçesi {r['n']}, sınıf sayımı {r['sinif_sayim']}{ek} — {set_adi} k={k}",
                             H01[(set_adi, k, s)].name, [PY, BETIK, "--kol", kol] + kopru(set_adi, k, s), set_adi, k,
                             tahmini(set_adi, k, s, kol, False))
    # ── A3 test (OffE+TSAT) ──
    q = "e3-H07-test"
    asama1 = {("h01", "offenseval_tr", 2, 0), ("h07", "tsatweets", 2, 0), ("r", "offenseval_tr", 2, 1)}
    sonra = []
    for asama in (1, 2, 3):
        for s in SEEDLER:
            for set_adi in ("offenseval_tr", "tsatweets"):
                kisa = SETLER[set_adi]
                for k in KLAR:
                    for kol in ("h01", "h07", "r", "h07t"):
                        a_ = 1 if (kol, set_adi, k, s) in asama1 else (2 if on_ucus(k, s) and kol != "h07t" else 3)
                        if a_ != asama:
                            continue
                        if kol == "h07t":
                            if not tetik(set_adi, k, s):
                                continue
                        ref = H01[(set_adi, k, s)]
                        if kol == "h01":
                            kom = [PY, H01_BETIK] + kopru(set_adi, k, s) + ["--k5-test", "--val-referans", str(ref / "metrics.json")]
                            sat = (q, asama, f"test_H01_setfit_emrecan_{kisa}_k{k}", s,
                                   f"H07 A3 TEST — H01 (ebeveyn) test kipi: yeniden eğitim + val bit-bit (ref {ref.name}) + test — {set_adi} k={k}",
                                   ref.name, kom, set_adi, k, SURE_TEST[(set_adi, k)])
                        else:
                            r = oz[(kisa, k, s, kol)]
                            kom = [PY, BETIK, "--kol", kol] + kopru(set_adi, k, s) + ["--test-kipi", "--val-referans", "auto"]
                            sat = (q, asama, f"test_{KOL_AD[kol]}_{kisa}_k{k}", s,
                                   f"H07 A3 TEST — kol {kol.upper()} test kipi: yeniden eğitim + val bit-bit (A2 koşumu {KOL_AD[kol]}_{kisa}_k{k} s{s}, auto) + test"
                                   f"{' [sabit tahminci]' if r['egitilemedi'] else ''} — {set_adi} k={k}",
                                   ref.name, kom, set_adi, k, tahmini(set_adi, k, s, kol, True))
                        if kol == "h07t":
                            sonra.append(sat + ("1: H07T test",))
                        else:
                            ekle(*sat)
    for sat in sonra:                                    # kırpma (1): H07T test — kuyruk sonunda
        ekle(*sat[:-1], kirp=sat[-1])
    # ── A4 TTC test kipi ──
    q = "e3-H07-ttc"
    set_adi, kisa = "ttc3600", "ttc"
    sira = []
    for s in SEEDLER:
        for k in KLAR:
            for kol in ("h07", "r"):
                if kol == "r" and k > 8:
                    continue
                a_ = 1 if (k == 2 and s == 0) else (2 if (k == 2 and s == 1) else 3)
                kirp = None
                if kol == "r" and k == 8:
                    kirp = "2: R TTC k=8"
                if kol == "r" and k == 4:
                    kirp = "3: R TTC k=4"
                sira.append((a_, kol, k, s, kirp))
    for s in SEEDLER:
        for k in KLAR:
            if k <= 8 and tetik(set_adi, k, s):
                sira.append((3, "h07t", k, s, "1: H07T TTC"))
    oncelik = {None: 0, "3: R TTC k=4": 1, "2: R TTC k=8": 2, "1: H07T TTC": 3}
    sira.sort(key=lambda x: (x[0], oncelik[x[4]], x[3], x[2]))
    for a_, kol, k, s, kirp in sira:
        r = oz[(kisa, k, s, kol)]
        kok = KOK[(set_adi, k, s)]
        ekle(q, a_, f"test_{KOL_AD[kol]}_{kisa}_k{k}", s,
             f"H07 A4 TTC test kipi (val aynı koşumdan; referans yok) — kol {kol.upper()}, etiket bütçesi {r['n']}, sınıf sayımı {r['sinif_sayim']}"
             f" — ttc3600 k={k}{' [kırpılabilir ' + kirp + ']' if kirp else ''}",
             kok.name, [PY, BETIK, "--kol", kol] + kopru(set_adi, k, s) + ["--test-kipi"], set_adi, k,
             tahmini(set_adi, k, s, kol, True), kirp)

    # ── bütçe ──
    toplam = {q_: sum(x["sn"] for x in L) / 3600 for q_, L in satirlar.items()}
    kirp_sn = {}
    for q_, L in satirlar.items():
        for x in L:
            if x["kirp"]:
                kirp_sn[x["kirp"][:1]] = kirp_sn.get(x["kirp"][:1], 0) + x["sn"] / 3600
    A01 = 0.15
    butce = {"A0_A1_sa": A01, **{f"{q_}_sa": round(v, 2) for q_, v in toplam.items()},
             "toplam_sa": round(A01 + sum(toplam.values()), 2),
             "kirpilabilir_sa": {k_: round(v, 2) for k_, v in sorted(kirp_sn.items())},
             "kirpma_sonrasi_sa": round(A01 + sum(toplam.values()) - sum(kirp_sn.values()), 2),
             "tavan_sa": 10.0, "dur_sa": 11.0,
             "kaynak": "ölçülmüş yerel süreler (.done sure_sn): val = H01 hücre ortalaması; OffE/TSAT test = test_H04 hücre ortalaması; "
                       "TTC = test_H04 TTC hücre ortalaması; sabit tahminci 25 sn; H07T × n/(k·C)"}
    print(json.dumps(butce, ensure_ascii=False, indent=1))

    # ── beklenti dosyaları ──
    mek = [("kshot_gecerli_etiketsiz", 1, 1), ("etiket_kor_test", 1, 1), ("metrik_sinif_tam", 1, 1), ("secim_sha_ozet_ayni", 1, 1),
           ("secim_gomme_dogru", 1, 1), ("n_train_tutarli", 1, 1), ("param_sayisi", 1.10e8, 1.12e8), ("max_len", 256, 256),
           ("gpu_tasma", 0, 0), ("kisaltilmis", 0, 0), ("val_macro_f1", 0, 1), ("valfs_macro_f1", 0, 1)]

    def mekanik(ttc=False, test=False):
        L = [{"tur": "ikincil_aralik", "metrik": a, "alt": b, "ust": c} for a, b, c in mek]
        L.append({"tur": "ikincil_aralik", "metrik": "egitim_sure_sn", "alt": 0, "ust": 6600.0 if ttc else 900})
        if test and not ttc:
            L.append({"tur": "ikincil_aralik", "metrik": "val_bitbit", "alt": 1, "ust": 1})
        return L

    def aralik_kurallari(L, asama):
        out, gorulen = [], set()
        for x in L:
            if x["asama"] != asama or x["varyant"].startswith("test_H01") or x["varyant"] in gorulen:
                continue
            gorulen.add(x["varyant"])
            if x["varyant"].startswith(("duman_", "kontrol_")):
                out.append({"tur": "aralik", "varyant": x["varyant"], "alt": 0.0, "ust": 1.0,
                            "kaynak": "metrik tanımı gereği [0,1] (duman kısaltılmış; kontrol satırının kesin eşitliği bayraklarla)"})
                continue
            a, b, kay = ARALIK_KAYNAK[x["set"]]
            out.append({"tur": "aralik", "varyant": x["varyant"], "alt": a, "ust": b, "kaynak": kay})
        return out

    def h01_esitlik(L, asama):
        """test_H01: alt = ust = referans koşumların o aşamadaki seed'lerinin statistics.mean'i (k5-test deseni)."""
        out = {}
        for x in L:
            if x["asama"] == asama and x["varyant"].startswith("test_H01"):
                out.setdefault(x["varyant"], []).append(x)
        R = []
        for v, xs in out.items():
            refs = [H01[(xs[0]["set"], xs[0]["k"], int(x["seed"]))] for x in xs]
            d = st.mean(m(r) for r in refs)
            R.append({"tur": "aralik", "varyant": v, "alt": d, "ust": d,
                      "kaynak": f"val bit-bit eşitlik (kart M5): referans {', '.join(r.name for r in refs)} valfs_macro_f1 "
                                f"(seed {', '.join(str(x['seed']) for x in xs)}; statistics.mean). Test kipi eğitim yolunu değiştirmez."})
        return R

    def tavan_kurallari(L, asama):
        """Yalnız aşama 3 ve 5 seed'lik hücreler (kart M8): H07 − H01 ≤ +0.10 (H01 ölçülmüş 5-seed hücre ort.tan mutlak sınır);
        k=32: H07 − H01 ≥ −0.12 (yön/teşhis); H07 − R ≤ +0.15 yalnız k ≥ 8 (aynı kuyrukta → tavan kuralı)."""
        R = []
        for set_adi, kisa in (("offenseval_tr", "offe"), ("tsatweets", "tsat")):
            for k in KLAR:
                v = f"{KOL_AD['h07']}_{kisa}_k{k}"
                seeds = sorted({int(x["seed"]) for x in L if x["asama"] == asama and x["varyant"] == v})
                if seeds != SEEDLER:
                    continue
                h = st.mean(m(H01[(set_adi, k, s)]) for s in SEEDLER)
                R.append({"tur": "aralik", "varyant": v, "alt": 0.0, "ust": h + 0.10,
                          "kaynak": f"kart 'görülmemiş kadar iyi' hücre tavanı H07 − H01 > +0.10 → İNCELE; H01 {kisa} k={k} 5-seed ort "
                                    f"{h:.6f} + 0.10 (runs {', '.join(H01[(set_adi, k, s)].name for s in SEEDLER)}). Uyarı/teşhis, karar k4_karar.py'de."})
                if k == 32:
                    R.append({"tur": "aralik", "varyant": v, "alt": h - 0.12, "ust": 1.0,
                              "kaynak": f"kart yön/teşhis (k=32): H07 − H01 ≥ −0.12; daha büyük düşüş seçim/etiket eşleme hatası olabilir → "
                                        f"İHLAL = teşhis, ÖLDÜR değil. H01 {kisa} k=32 5-seed ort {h:.6f} − 0.12"})
                if k >= 8:
                    R.append({"tur": "tavan", "varyant": v, "referans": f"{KOL_AD['r']}_{kisa}_k{k}", "en_cok": 0.15,
                              "kaynak": "kart K2 hücre tavanı H07 − R > +0.15 yalnız k ≥ 8 → İNCELE (Pecher ACSESS 1-shot metin +7 puan; "
                                        "k ≤ 4'te açıklama denetimi — tahlilcide)"})
        return R

    aciklama_ortak = (f"ÖN-KAYIT (kart hipotezler/H07.md sha256 {KART_SHA[:16]}…, 'Beklenti dosyası taslağı'; E3, K5 sonrası keşifsel). "
                      "Kuyruk başlatılmadan ÖNCE yazıldı; koşum sonrası değiştirilmez. Metrik valfs_macro_f1, yön max. "
                      "farkli_seedler_farkli: kartta egitilemedi=1 (sabit tahminci) koşumlar muaftır; beklenti_kontrol.py muafiyet desteklemez → "
                      "A0 bileşiminden (kshot/_ozet.json) DOĞRULANDI: hiçbir aşamada bir hücrenin TÜM seed'leri sabit tahminci değil, "
                      "kollar_farkli için de aynı (sabit tahminciler yalnız offe k2 s0/k8 s1 [H07], offe k2 s1–2/k4 s1–2 [R]); "
                      "yine de bu kurallardan biri yalnız sabit tahminci eşitliği yüzünden İHLAL verirse teşhis = meşru (kart). "
                      "Kartın dizgi eşitlikleri bayraklara çevrildi: secim_gomme = emrecan@7e10e2fb → secim_gomme_dogru (R: gömme yok), "
                      "metrik_sinif_listesi = C → metrik_sinif_tam, kshot sha = _ozet.json → secim_sha_ozet_ayni. "
                      "'kshot_ayni_H01 = 0 en az bir k ≥ 4 hücresinde' koşumdan ÖNCE seçim dosyalarından doğrulandı (40/40; sonuclar/h07_bilesim.md). "
                      "M7 bütçe: kümülatif E3 > 10 sa → kırpma sırası (1) H07T test+TTC, (2) R TTC k=8, (3) R TTC k=4; > 11 sa → DUR. "
                      f"Öngörü (ölçülmüş yerel sürelerle): {json.dumps(butce, ensure_ascii=False)}")
    for q_, L in satirlar.items():
        ttc = q_ == "e3-H07-ttc"
        test = q_ != "e3-H07-val"
        B = {"_aciklama": aciklama_ortak + {
                "e3-H07-val": " A1 = aşama 1 (GPU E2 ile paylaşımlı olduğundan foreground yerine kuyrukta; ilk foreground deneme "
                              "e3-H07-a1 kontrol satırı E2 kuyruğuyla eşzamanlı GPU kullanımında 5 dk sınırına takıldı, rc=98, metrik yok): "
                              "duman H07 TSAT k2 s0 (P0 sütun genişletmesi), duman R OffE k2 s1 (sabit tahminci), M4 kontrol OffE k8 s0 "
                              "(metrik_ayni_ref/metrik4_ayni_ref/tahmin_ayni_ref/kshot_ayni_ref = 1). A2: aşama 2 = k∈{2,8} × s0–1 (H07, R, tetiklenen H07T; otomatik kapı), aşama 3 = kalan (son aşama → şef elle "
                              "`beklenti_kontrol.py --kok WS --kuyruk e3-H07-val --asama 3`; karar `scripts/k4_karar.py --kart H07 ...`). "
                              "Tavan/yön kuralları H01'in ölçülmüş 5-seed hücre ortalamalarından mutlak sınırlara çevrildi, yalnız aşama 3 ve 5 seed'lik hücreler.",
                "e3-H07-test": " A3 (OffE+TSAT test kipi): H07/R/H07T satırları A2 koşumlarına `--val-referans auto` ile bağlı — A2 BİTMEDEN BAŞLATILMAZ. "
                               "Koşum-düzeyi bit-bit (4 val anahtarı + tahmin vektörü, ==) sarmalayıcıda/rakip_kos --k5-test'te: fark → k5_test_RED.json + rc=98. "
                               "TEST METRİĞİ HAKKINDA KURAL YOK (metrics_test.json bu kapıda okunmaz). test_H01 için val eşitliği (alt=ust) yazıldı; "
                               "H07/R/H07T için val değeri A2'den gelir (önceden bilinmez) → val_bitbit=1 bayrağı + aralık.",
                "e3-H07-ttc": " A4 (TTC test kipi): val aynı koşumdan üretilir, referans yok (kart D5). Aşama 1 = M4 TTC kontrol satırı "
                              "(tabakali + mmpnet + test kipi; ...ayni_ref ve tahmin_testte_ayni_ref = 1; param_sayisi kuralı aşama 1'de yok: mmpnet ≈ 278M) "
                              "+ test_H07/test_R k2 s0. Kuyruk sonu kırpma sırasının tersidir: R k=4, R k=8, H07T."}[q_],
             "metrik": "valfs_macro_f1", "yon": "max", "_butce": butce, "asama": {}}
        for asama in sorted({x["asama"] for x in L}):
            n = sum(1 for x in L if x["asama"] == asama)
            kur = [{"tur": "sonlu"}, {"tur": "min_kosum", "n": min(n, 5) if asama == 3 else n}]
            if asama >= 2:
                kur += [{"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}]
            mk = mekanik(ttc, test)
            if asama == 1 and q_ in ("e3-H07-val", "e3-H07-ttc"):   # A1: duman (kisaltilmis=1) + kontrol (TTC: mmpnet gövdesi ≈ 278M param)
                mk = [r_ for r_ in mk if r_["metrik"] != "kisaltilmis" and not (ttc and r_["metrik"] == "param_sayisi")]
                mk += [{"tur": "ikincil_aralik", "metrik": f, "alt": 1, "ust": 1} for f in
                       ("metrik_ayni_ref", "metrik4_ayni_ref", "tahmin_ayni_ref", "kshot_ayni_ref") + (("tahmin_testte_ayni_ref",) if ttc else ())]
            kur += aralik_kurallari(L, asama) + h01_esitlik(L, asama) + mk
            if q_ == "e3-H07-val" and asama == 3:
                kur += tavan_kurallari(L, asama)
            B["asama"][str(asama)] = {"aciklama": f"aşama {asama}: {n} koşum", "kurallar": kur}
        yol = WS / "kuyruk" / f"{q_}.beklenti.json"
        if kuru:
            print(f"[kuru] {q_}: {len(L)} satır; aşamalar " + ", ".join(f"{a}:{sum(1 for x in L if x['asama'] == a)}" for a in sorted({x['asama'] for x in L})))
            continue
        yol.write_text(json.dumps(B, ensure_ascii=False, indent=1), encoding="utf-8")
        for x in L:
            cmd = [PY, str(KUYRUK), "--kok", str(WS), "ekle", q_, "--asama", str(x["asama"]), "--varyant", x["varyant"],
                   "--seed", str(x["seed"]), "--hipotez", "H07", "--ebeveyn", x["ebeveyn"], "--etiket", x["etiket"],
                   "--gpu-zorunlu", "--zaman-siniri-dk", str(x["zaman"]), "--kural", KURAL, "--"] + x["komut"]
            r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
            if r.returncode != 0:
                raise SystemExit(f"HATA: kuyruk.py ekle: {r.stdout}{r.stderr}")
        print(f"[yazıldı] kuyruk/{q_}.jsonl ({len(L)} satır) + {yol.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
