#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
k5_test_kuyruk_olustur.py — K5 TEST kuyrukları (konu.md ÖN-KAYIT madde 4 + tarihli ek 2026-10-02 "Karar 2: A"): üç Türkçe sette
(offenseval_tr, tsatweets, ttc3600) rakipler (baseline_setfit_mmpnet, baseline_ft_berturk) ve nihai aday H04 (H04_setfit_emrecan_h02sec)
aynı k∈{2,4,8,16,32} × seed 0–4 ızgarasında testte BİR KEZ. Koşumlar model kaydetmediğinden test = yeniden eğitim.

Kuyruğu BAŞLATMAZ (kosum-izleme.md K1: yalnız şef). Test kilidini (sonuclar/test-kilidi.json) YAZMAZ/AÇMAZ. test.jsonl'i AÇMAZ.
Hiçbir metrics_test.json / preds_test.jsonl ARAMAZ. runs/ altına YAZMAZ (yalnız okur: config.json, .done rc/metrics_var, referans
metrics.json'un set/k/seed/val alanları ve süre alanları).

Her satır = TEK val referans koşumunun (runs/, rc=0, metrics.json var, aşama 2/3, varyant adı TAM eşleşme → duman_/kontrol_/tekrar_/test_
önekleri doğal olarak dışarıda) çalıştırdığı komutun BİREBİR aynısı ({RUN_DIR} geri konur; referans kuyruk satırıyla bayt-bayt
karşılaştırılır) + `--k5-test --val-referans <referans>/metrics.json`. Varyant adı `test_<referans varyant>`, ebeveyn = referans run_id.
zaman_siniri_dk, kural, gpu_zorunlu referans kuyruk satırından kopyalanır.

Kuyruklar (her biri ≤ ~6 sa):
  k5-test-offe-tsat-rakip  : baseline_setfit_mmpnet_{offe,tsat} + baseline_ft_berturk_{offe,tsat}   (100)
  k5-test-offe-tsat-H04    : H04_setfit_emrecan_h02sec_{offe,tsat}                                   (50)
  k5-test-ttc-setfit       : baseline_setfit_mmpnet_ttc                                               (25)
  k5-test-ttc-ft           : baseline_ft_berturk_ttc                                                  (25)
  k5-test-ttc-H04          : H04_setfit_emrecan_h02sec_ttc (K5 TTC bitince; runs/kuyruklar/k5-ttc-H04.KUYRUK.done şart)   (25)
Aşamalar (kuyruk.py --kademeli): 1 = her yöntemden bir satır (ilk set, k=2 s0) · 2 = birkaç satır · 3 = kalan (seed-major).

Beklenti (kuyruk/<ad>.beklenti.json; koşumdan ÖNCE): yalnız mekanik/val kuralları — sonlu, min_kosum, ikincil_aralik kisaltilmis [0,0],
gpu_tasma [0,0] ve her varyant için val metriğinin (valfs_macro_f1) referans değerle EŞİTLİĞİ (aralik alt = ust = o aşamadaki seed'lerin
referans ortalaması; statistics.mean → beklenti_kontrol ile aynı tam-kesir ortalama). Koşum-düzeyi bit-bit eşitlik (val/valfs makro-F1 +
doğruluk) zaten rakip_kos.py --k5-test içinde (fark → rc=98, test değerlendirilmez). TEST METRİĞİ HAKKINDA HİÇBİR KURAL YOK.

Kullanım (WS kökü):
  env/.venv/Scripts/python.exe scripts/k5_test_kuyruk_olustur.py yaz  --kuyruk <ad>|hepsi [--kuru] [--sil]
  env/.venv/Scripts/python.exe scripts/k5_test_kuyruk_olustur.py kontrol --kuyruk <ad>|hepsi      (CPU; model yüklemez, GPU'ya dokunmaz)
"""
import argparse
import hashlib
import json
import os
import shutil
import statistics as st
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
SK = WS / "orkestra"  # depo düzeni (README "Dizin haritası")
KLAR = [2, 4, 8, 16, 32]
SEEDLER = [0, 1, 2, 3, 4]
METRIK = "valfs_macro_f1"
BAYRAKLAR = ["--k5-test", "--val-referans"]
ONEKLER_DISLA = ("duman_", "kontrol_", "tekrar_", "test_")
SET_AD = {"offe": "offenseval_tr", "tsat": "tsatweets", "ttc": "ttc3600"}
# test/val boyutları — data/data_manifest.md bölme tablosu (dosya meta verisi; test.jsonl AÇILMAZ). Yalnız süre tahmini için.
N_TEST = {"offe": 3528, "tsat": 593, "ttc": 340}
N_VAL_TOPLAM = {"offe": 3174 + 200, "tsat": 593 + 300, "ttc": 340 + 340}
R_SETFIT = "scripts/rakip_kos.py"
B_H04 = "varyantlar/H04_emrecan_h02sec/varyant_kos.py"
B_H04_TTC = "varyantlar/K5_H04_ttc/varyant_kos.py"
# Kullanıcı onaylı (2026-10-02): dondurulmuş B_H04_TTC'yi değiştirmeden yükleyen, yalnız --k5-test ile test_kilidi_kur'u etkisizleştiren ince sarmalayıcı
B_H04_TTC_TEST = "varyantlar/K5_H04_ttc_test/varyant_kos.py"
# Kullanıcı talimatı (2026-10-02): TTC H04 test kuyruğu ancak K5 TTC karar dosyası yazılıp sha256'sı günlüğe girdikten sonra üretilir
KARAR_K5_TTC = "sonuclar/karar-K5-ttc.md"
GUNLUK = "gunluk/deney-gunlugu.md"

KUYRUKLAR = {
    "k5-test-offe-tsat-rakip": {
        "kollar": [("baseline_setfit_mmpnet", s) for s in ("offe", "tsat")] + [("baseline_ft_berturk", s) for s in ("offe", "tsat")],
        "betik": R_SETFIT, "kaynak_kuyruk": {"k3-baseline", "k3-baseline-r-p01"}, "hipotez": None,
        "aciklama": "rakipler (SetFit mmpnet + FT BERTurk), OffensEval-TR + TSATweets"},
    "k5-test-offe-tsat-H04": {
        "kollar": [("H04_setfit_emrecan_h02sec", s) for s in ("offe", "tsat")],
        "betik": B_H04, "kaynak_kuyruk": {"k4-t2-H04"}, "hipotez": "H04",
        "aciklama": "nihai aday H04 (H02 k-means seçimi + gövde emrecan), OffensEval-TR + TSATweets"},
    # kullanıcı talimatı (2026-10-02): ≈6.1 sa'lik TTC SetFit kuyruğu seed'e göre ikiye bölündü
    "k5-test-ttc-setfit-p1": {
        "kollar": [("baseline_setfit_mmpnet", "ttc")], "betik": R_SETFIT, "kaynak_kuyruk": {"k3-baseline-ttc"}, "hipotez": None,
        "seedler": [0, 1, 2], "aciklama": "rakip SetFit mmpnet, TTC-3600, seed 0–2"},
    "k5-test-ttc-setfit-p2": {
        "kollar": [("baseline_setfit_mmpnet", "ttc")], "betik": R_SETFIT, "kaynak_kuyruk": {"k3-baseline-ttc"}, "hipotez": None,
        "seedler": [3, 4], "aciklama": "rakip SetFit mmpnet, TTC-3600, seed 3–4"},
    "k5-test-ttc-ft": {
        "kollar": [("baseline_ft_berturk", "ttc")], "betik": R_SETFIT, "kaynak_kuyruk": {"k3-baseline-ttc"}, "hipotez": None,
        "aciklama": "rakip FT BERTurk, TTC-3600"},
    "k5-test-ttc-H04": {
        "kollar": [("H04_setfit_emrecan_h02sec", "ttc")], "betik": B_H04_TTC, "kaynak_kuyruk": {"k5-ttc-H04"}, "hipotez": "H04",
        "aciklama": "nihai aday H04, TTC-3600 (K5 TTC val doğrulama koşumları referans)",
        "on_kosul_done": "k5-ttc-H04", "test_betik": B_H04_TTC_TEST, "on_kosul_karar": KARAR_K5_TTC},
}


def jload(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def sha(p: Path):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def on_kosul(ad, K):
    """TTC H04: K5 TTC kuyruğu bitmeden eşleme YAPILMAZ (koşumların dizinine/skoruna bakılmadan reddedilir)."""
    d = K.get("on_kosul_done")
    if d and not (WS / "runs" / "kuyruklar" / f"{d}.KUYRUK.done").exists():
        raise SystemExit(f"RED ({ad}): runs/kuyruklar/{d}.KUYRUK.done yok — K5 TTC kuyruğu bitmeden referans eşlemesi yapılmaz")
    kp = K.get("on_kosul_karar")
    if kp:
        kf = WS / kp
        if not kf.exists():
            raise SystemExit(f"RED ({ad}): {kp} yok — TTC H04 test kuyruğu K5 TTC kararı yazılmadan üretilmez (kullanıcı talimatı)")
        if sha(kf) not in (WS / GUNLUK).read_text(encoding="utf-8"):
            raise SystemExit(f"RED ({ad}): {kp} sha256 {sha(kf)[:16]}… {GUNLUK}'de kayıtlı değil — karar dosyası hash'lenip günlüğe "
                             "yazılmadan üretilmez (kullanıcı talimatı)")
    tb = K.get("test_betik")
    if tb:
        kaynak = (WS / tb).read_text(encoding="utf-8")
        if "test_kilidi_kur = lambda rk: None" not in kaynak or '"--k5-test" not in sys.argv[1:]' not in kaynak:
            raise SystemExit(f"RED ({ad}): {tb} beklenen ince sarmalayıcı değil")
    elif K["betik"] == B_H04_TTC:
        kaynak = (WS / B_H04_TTC).read_text(encoding="utf-8")
        if "def test_kilidi_kur" in kaynak and "test_kilidi_kur(rk)" in kaynak:
            raise SystemExit(
                f"RED ({ad}): {B_H04_TTC} köprünün oku_jsonl'ını sarıp test.jsonl okumasında SystemExit atıyor (test_kilidi_kur, koşulsuz). "
                "--k5-test ile her koşum TAM EĞİTİMDEN SONRA rc≠0 ile düşer, test değerlendirilmez. Dondurulmuş sarmalayıcı değiştirilmeden "
                "çözüm şef/kullanıcı kararıdır (bkz. üretici raporu 'açık sorular').")


def kosum_tara():
    """runs/ → (varyant, seed) → [aday koşum kaydı]. Yalnız config.json + .done(rc, metrics_var) okunur; skor OKUNMAZ."""
    T = {}
    for d in sorted((WS / "runs").iterdir()):
        if not d.is_dir() or d.name == "kuyruklar" or not (d / "config.json").exists():
            continue
        c = jload(d / "config.json")
        dn = jload(d / ".done") if (d / ".done").exists() else {}
        T.setdefault((c["varyant"], str(c["seed"])), []).append(
            {"dir": d, "run_id": c["run_id"], "kuyruk": c.get("kuyruk"), "asama": int(c.get("asama", 3)), "rc": dn.get("rc"),
             "metrics_var": bool(dn.get("metrics_var")), "metrics": (d / "metrics.json").exists(), "cfg": c})
    return T


def kuyruk_satiri(kuyruk, varyant, seed):
    """Referans koşumun kuyruk satırı (kuyruk/<ad>.jsonl ve kuyruk/_bolunmus/<ad>.jsonl; birden çok kopya → hepsi aynı olmalı)."""
    bul = []
    for f in (WS / "kuyruk" / f"{kuyruk}.jsonl", WS / "kuyruk" / "_bolunmus" / f"{kuyruk}.jsonl"):
        if f.exists():
            for l in f.read_text(encoding="utf-8").splitlines():
                if l.strip():
                    j = json.loads(l)
                    if j["varyant"] == varyant and str(j["seed"]) == str(seed):
                        bul.append((f, j))
    if not bul:
        return None, f"kuyruk satırı bulunamadı ({kuyruk} {varyant} s{seed})"
    if any(j != bul[0][1] for _, j in bul[1:]):
        return None, f"kuyruk satırı kopyaları farklı ({[str(f) for f, _ in bul]})"
    return bul[0][1], None


def test_komutu(K, kom):
    """Referans komutu; yalnız `test_betik` tanımlı kuyrukta betik yolu (kom[1]) ince sarmalayıcıyla değişir (kullanıcı onaylı)."""
    kom = list(kom)
    if K.get("test_betik"):
        assert kom[1] == K["betik"]
        kom[1] = K["test_betik"]
    return kom


def beklenen_satir(K):
    return len(K.get("seedler", SEEDLER)) * len(KLAR) * len(K["kollar"])


def esle(ad, K, T):
    """Her (kol, k, seed) için TEK referans. Eksik/çift/uyumsuz → hata listesi (tahmin YOK)."""
    satirlar, hatalar = [], []
    for onek, kisa in K["kollar"]:
        for k in KLAR:
            for s in K.get("seedler", SEEDLER):
                v = f"{onek}_{kisa}_k{k}"
                assert not v.startswith(ONEKLER_DISLA)
                adaylar = [r for r in T.get((v, str(s)), []) if r["rc"] == 0 and r["metrics_var"] and r["metrics"]
                           and r["asama"] in (2, 3) and r["cfg"]["varyant"] == v]
                if len(adaylar) != 1:
                    hatalar.append(f"{'EKSİK' if not adaylar else 'ÇİFT'}: {v} s{s} → {[r['run_id'] for r in adaylar]}")
                    continue
                r = adaylar[0]
                if r["kuyruk"] not in K["kaynak_kuyruk"]:
                    hatalar.append(f"BEKLENMEYEN KAYNAK KUYRUK: {v} s{s} → {r['run_id']} ({r['kuyruk']})")
                    continue
                kom = list(r["cfg"]["komut"])
                rd = str(WS / "runs" / r["run_id"])
                n_rd = sum(x.count(rd) for x in kom)
                kom = [x.replace(rd, "{RUN_DIR}") for x in kom]
                ks, hata = kuyruk_satiri(r["kuyruk"], v, s)
                if hata:
                    hatalar.append(f"{v} s{s}: {hata}")
                    continue
                if n_rd != 1 or kom != ks["komut"]:
                    hatalar.append(f"KOMUT UYUŞMAZ: {v} s{s} config.komut ≠ kuyruk satırı ({r['run_id']})")
                    continue
                if kom[1] != K["betik"] or any(b in kom for b in BAYRAKLAR):
                    hatalar.append(f"BETİK/BAYRAK: {v} s{s} {kom[1]}")
                    continue
                if json.dumps(r["cfg"].get("kural"), sort_keys=True) != json.dumps(json.loads(ks["kural"]), sort_keys=True):
                    hatalar.append(f"KURAL UYUŞMAZ: {v} s{s}")
                    continue
                ref_m = jload(r["dir"] / "metrics.json")
                if (ref_m.get("set"), str(ref_m.get("k")), ref_m.get("seed")) != (SET_AD[kisa], str(k), s) or ref_m.get("kisaltilmis") != 0:
                    hatalar.append(f"REFERANS (set,k,seed)/kisaltilmis UYUŞMAZ: {v} s{s}")
                    continue
                if kom[kom.index("--set") + 1] != SET_AD[kisa] or kom[kom.index("--k") + 1] != str(k) or kom[kom.index("--seed") + 1] != str(s):
                    hatalar.append(f"KOMUT (set,k,seed) UYUŞMAZ: {v} s{s}")
                    continue
                ref_yol = str(r["dir"] / "metrics.json")
                ekstra = (ref_m["toplam_sure_sn"] - ref_m["egitim_sure_sn"]) * N_TEST[kisa] / N_VAL_TOPLAM[kisa]
                satirlar.append({"kol": onek, "kisa": kisa, "k": k, "seed": s, "ref_varyant": v, "varyant": f"test_{v}",
                                 "ref_run": r["run_id"], "ref_kuyruk": r["kuyruk"], "ref_yol": ref_yol, "ref_komut": kom,
                                 "komut": test_komutu(K, kom) + ["--k5-test", "--val-referans", ref_yol],
                                 "zs": ks["zaman_siniri_dk"], "kural": ks["kural"], "gpu": bool(ks["gpu_zorunlu"]),
                                 "ref_val": ref_m[METRIK], "ref_duvar_sn": jload(r["dir"] / ".done")["sure_sn"],
                                 "ref_toplam_sn": ref_m["toplam_sure_sn"], "test_ek_sn": ekstra})
    return satirlar, hatalar


def asamala(K, satirlar):
    """1 = her yöntemden bir satır (ilk set, k=2 s0) · 2 = birkaç satır · 3 = kalan (seed-major)."""
    setler = list(dict.fromkeys(k for _, k in K["kollar"]))
    yontemler = list(dict.fromkeys(o for o, _ in K["kollar"]))
    sd = sorted(K.get("seedler", SEEDLER)); s0, s1 = sd[0], sd[1]   # bölünmüş kuyrukta ilk iki seed (ör. 3, 4)
    a1 = {(o, setler[0], 2, s0) for o in yontemler}
    if len(setler) > 1:
        a2 = {(o, x, kk, s) for o in yontemler for (x, kk, s) in [(setler[1], 2, s0), (setler[0], 8, s1), (setler[1], 8, s1)]}
    else:
        a2 = {(o, setler[0], kk, s) for o in yontemler for (kk, s) in [(2, s1), (8, s1)]}
    for x in satirlar:
        key = (x["kol"], x["kisa"], x["k"], x["seed"])
        x["asama"] = 1 if key in a1 else (2 if key in a2 else 3)
    sira = {o: i for i, o in enumerate(yontemler)}
    sset = {s: i for i, s in enumerate(setler)}
    return sorted(satirlar, key=lambda x: (x["asama"], x["seed"], x["k"], sset[x["kisa"]], sira[x["kol"]]))


def beklenti(ad, K, plan):
    B = {"_aciklama": (
            f"ÖN-KAYIT (K5 TEST, konu.md ÖN-KAYIT madde 4 + tarihli ek 2026-10-02 'Karar 2: A'; {K['aciklama']}). Kuyruk başlatılmadan ÖNCE "
            "yazıldı; koşum sonrası değiştirilmez. YALNIZ MEKANİK/VAL KURALLARI: sonlu, min_kosum, kisaltilmis=0, gpu_tasma=0 ve her varyant "
            f"için {METRIK}'in val referansına EŞİTLİĞİ (alt = ust = o aşamadaki seed'lerin referans koşum değerlerinin statistics.mean "
            "ortalaması — beklenti_kontrol aynı tam-kesir ortalamayı hesaplar). Koşum-düzeyi bit-bit denetim (val/valfs makro-F1 + doğruluk, ==) "
            "rakip_kos.py --k5-test içindedir: fark → k5_test_RED.json + rc=98, test değerlendirilmez (kosum.py'nin rc=98 'zaman' koduyla "
            "aynı sayı → ayırt etmek için k5_test_RED.json'a bakılır). TEST METRİĞİ HAKKINDA HİÇBİR KURAL YOKTUR; test skoru bu kapıda "
            "okunmaz (metrics_test.json ayrı dosyadır, beklenti_kontrol yalnız .done/metrics.json okur). Aşama 1 ve 2 kapıları kuyruk.py "
            f"--kademeli ile otomatik; aşama 3 son aşama → şef elle `beklenti_kontrol.py --kok WS --kuyruk {ad} --asama 3`."),
         "metrik": METRIK, "yon": "max", "asama": {}}
    for a in (1, 2, 3):
        P = [x for x in plan if x["asama"] == a]
        L = [{"tur": "sonlu"}, {"tur": "min_kosum", "n": len(P)},
             {"tur": "ikincil_aralik", "metrik": "kisaltilmis", "alt": 0, "ust": 0},
             {"tur": "ikincil_aralik", "metrik": "gpu_tasma", "alt": 0, "ust": 0}]
        for v in dict.fromkeys(x["varyant"] for x in P):
            Q = [x for x in P if x["varyant"] == v]
            e = st.mean([x["ref_val"] for x in Q])
            L.append({"tur": "aralik", "varyant": v, "alt": e, "ust": e,
                      "kaynak": f"val bit-bit eşitlik: referans koşum(lar) {', '.join(x['ref_run'] for x in Q)} {METRIK} "
                                f"(seed {','.join(str(x['seed']) for x in Q)}; statistics.mean). Test kipi eğitim yolunu değiştirmez → val aynı olmalı."})
        B["asama"][str(a)] = {"aciklama": {1: "DUMAN-YERİNE (tam protokol, her yöntemden bir satır; test kipi zincirinin uçtan uca kanıtı)",
                                           2: "ÖN-UÇUŞ (birkaç satır; ızgaranın parçası)", 3: "TAM (kalan satırlar; ızgaranın parçası)"}[a]
                              + f" — {len(P)} koşum", "kurallar": L}
    B["_referans_esleme"] = [{"varyant": x["varyant"], "seed": x["seed"], "asama": x["asama"], "referans_run": x["ref_run"],
                              "referans_kuyruk": x["ref_kuyruk"]} for x in plan]
    betikler = sorted({x["komut"][1] for x in plan} | {x["ref_komut"][1] for x in plan} | {R_SETFIT})
    if K.get("test_betik"):
        B["_komut_farki"] = (f"Referans komuttan tek fark betik yolu: {K['betik']} → {K['test_betik']} (kullanıcı onaylı ince sarmalayıcı; "
                             "dondurulmuş sarmalayıcıyı değiştirmeden yükler, yalnız --k5-test ile test_kilidi_kur'u etkisizleştirir) "
                             "+ sonda --k5-test --val-referans <ref>.")
    if K.get("on_kosul_karar"):
        B["_karar_k5_ttc"] = {"dosya": K["on_kosul_karar"], "sha256": sha(WS / K["on_kosul_karar"])}
    B["_kod_sha256"] = {b: sha(WS / b) for b in betikler}
    B["_onkayit"] = {"dosya": "konu.md", "sha256": sha(WS / "konu.md"), "madde": "ÖN-KAYIT madde 4 + TARİHLİ EK 2026-10-02 (Karar 2: A)"}
    B["_test_kilidi"] = "sonuclar/test-kilidi.json bu üretici tarafından YAZILMADI/OKUNMADI; açmak şefin işidir (rakip_kos eğitimden önce denetler)."
    B["_yazildi"] = datetime.now().isoformat(timespec="seconds")
    return B


def plan_kur(ad):
    K = KUYRUKLAR[ad]
    on_kosul(ad, K)
    satirlar, hatalar = esle(ad, K, kosum_tara())
    beklenen = beklenen_satir(K)
    if hatalar or len(satirlar) != beklenen:
        raise SystemExit(f"RED ({ad}): referans eşlemesi eksik/çift/uyumsuz ({len(satirlar)}/{beklenen}):\n  " + "\n  ".join(hatalar))
    return K, asamala(K, satirlar)


def ozet(ad, plan):
    asm = {i: sum(1 for x in plan if x["asama"] == i) for i in (1, 2, 3)}
    duvar = sum(x["ref_duvar_sn"] for x in plan)
    toplam = sum(x["ref_toplam_sn"] for x in plan)
    ek = sum(x["test_ek_sn"] for x in plan)
    pay = min(x["zs"] * 60 / (x["ref_duvar_sn"] + x["test_ek_sn"]) for x in plan)
    return {"kuyruk": ad, "satir": len(plan), "asama": asm, "tahmini_sa": round((duvar + ek) / 3600, 2),
            "ref_duvar_sa": round(duvar / 3600, 2), "ref_toplam_sure_sa": round(toplam / 3600, 2), "test_ek_sa": round(ek / 3600, 2),
            "zaman_siniri_toplam_sa": round(sum(x["zs"] for x in plan) / 60, 1), "min_zaman_payi_kat": round(pay, 1)}


def cmd_yaz(a):
    adlar = list(KUYRUKLAR) if a.kuyruk == "hepsi" else [a.kuyruk]
    for ad in adlar:
        if (WS / "runs" / "kuyruklar" / f"{ad}.baslat.json").exists() or (WS / "runs" / "kuyruklar" / f"{ad}.KUYRUK.done").exists():
            raise SystemExit(f"HATA: {ad} başlatılmış; yeniden yazılamaz")
        try:
            K, plan = plan_kur(ad)
        except SystemExit as e:
            if a.kuyruk == "hepsi":
                print(str(e)); continue
            raise
        if any(any((WS / "runs").glob(f"*_test_{x['ref_varyant']}_s{x['seed']}")) for x in plan):
            raise SystemExit(f"HATA: runs/ altında {ad} test koşumu var — beklenti 'koşumdan önce' yazılamaz")
        o = ozet(ad, plan)
        print(json.dumps(o, ensure_ascii=False))
        if a.kuru:
            for x in plan:
                print(x["asama"], x["varyant"], x["seed"], x["zs"], x["ref_run"])
            continue
        jq = WS / "kuyruk" / f"{ad}.jsonl"
        if jq.exists():
            if not a.sil:
                raise SystemExit(f"HATA: {jq} var (--sil ile sıfırdan yaz)")
            jq.unlink()
        for x in plan:
            cmd = [sys.executable, str(SK / "kuyruk.py"), "--kok", str(WS), "ekle", ad, "--varyant", x["varyant"], "--seed", str(x["seed"]),
                   "--asama", str(x["asama"]), "--ebeveyn", x["ref_run"], "--zaman-siniri-dk", str(x["zs"]), "--kural", x["kural"],
                   "--etiket", f"K5 TEST (ön-kayıt madde 4) — {x['ref_varyant']} s{x['seed']}: yeniden eğitim + val bit-bit (ref {x['ref_run']}) + test"]
            if K["hipotez"]:
                cmd += ["--hipotez", K["hipotez"]]
            if x["gpu"]:
                cmd += ["--gpu-zorunlu"]
            r = subprocess.run(cmd + ["--"] + x["komut"], capture_output=True, text=True, encoding="utf-8")
            if r.returncode != 0:
                raise SystemExit(f"ekle başarısız: {r.stdout}\n{r.stderr}")
        B = beklenti(ad, K, plan)
        B["_tahmin"] = {**o, "kaynak": "referans koşumların .done sure_sn (duvar) + test ek süresi ≈ (toplam_sure_sn − egitim_sure_sn) × "
                                       "n_test/(n_val+n_valfs) (data/data_manifest.md boyutları; muhafazakâr)"}
        (WS / "kuyruk" / f"{ad}.beklenti.json").write_text(json.dumps(B, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"yazıldı: {jq} ve {ad}.beklenti.json (BAŞLATILMADI)")
    return 0


# ───────────────────────── CPU kontrolleri ─────────────────────────
def argparse_gecis(kom):
    """Kuyruk komutunu model yüklemeden argparse düzeyinde çözer: sarmalayıcı (varsa) → rakip_kos.argumanlar(). (k5_test, val_referans)."""
    kod = r"""
import sys, json, importlib.util, os
os.environ["CUDA_VISIBLE_DEVICES"] = ""
WS, betik, argv = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
sys.path.insert(0, os.path.join(WS, "varyantlar", "_ortak"))
def yukle(ad, yol):
    sp = importlib.util.spec_from_file_location(ad, yol); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
rk = yukle("rakip_kos", os.path.join(WS, "scripts", "rakip_kos.py"))
if betik.endswith("varyant_kos.py"):
    _argv = sys.argv; sys.argv = ["vk"] + argv          # ince sarmalayıcı yüklenirken --k5-test denetimi argv'ye bakar
    vk = yukle("vk", os.path.join(WS, betik))
    sys.argv = _argv
    vk = getattr(vk, "m", vk)                           # ince sarmalayıcı → içindeki dondurulmuş modül
    ozel, kalan = vk.ortak.argv_ayir(vk.parser(), argv)
else:
    kalan = argv
sys.argv = ["rakip_kos.py"] + kalan
a = rk.argumanlar()
print(json.dumps({"k5_test": a.k5_test, "val_referans": a.val_referans, "set": a.set, "k": a.k, "seed": a.seed,
                  "mods": sorted(m for m in sys.modules if m.split(".")[0] in ("torch", "setfit", "transformers"))}))
"""
    r = subprocess.run([kom[0], "-c", kod, str(WS), kom[1], json.dumps(kom[2:])], capture_output=True, text=True, encoding="utf-8",
                       cwd=str(WS), env={**os.environ, "CUDA_VISIBLE_DEVICES": ""})
    if r.returncode != 0:
        return None, r.stderr[-800:]
    return json.loads(r.stdout.strip().splitlines()[-1]), None


def cmd_kontrol(a):
    adlar = list(KUYRUKLAR) if a.kuyruk == "hepsi" else [a.kuyruk]
    tum = {}
    rc = 0
    for ad in adlar:
        jq, bq = WS / "kuyruk" / f"{ad}.jsonl", WS / "kuyruk" / f"{ad}.beklenti.json"
        if not jq.exists():
            print(f"[{ad}] kuyruk dosyası yok — atlandı"); continue
        K = KUYRUKLAR[ad]
        S = [json.loads(l) for l in jq.read_text(encoding="utf-8").splitlines() if l.strip()]
        B = jload(bq)
        E = {(e["varyant"], str(e["seed"])): e for e in B["_referans_esleme"]}
        H = []
        beklenen = beklenen_satir(K)
        if len(S) != beklenen:
            H.append(f"satır sayısı {len(S)} ≠ {beklenen}")
        anahtar = [(j["varyant"], str(j["seed"])) for j in S]
        if len(set(anahtar)) != len(anahtar):
            H.append("yinelenen (varyant, seed)")
        for x in anahtar:
            if x in tum:
                H.append(f"kuyruklar arası yinelenen {x}")
            tum[x] = ad
        asm = {i: sum(1 for j in S if j["asama"] == i) for i in (1, 2, 3)}
        if not (1 <= asm[1] <= 2 and asm[2] >= 1 and asm[3] >= 1):
            H.append(f"aşama dağılımı {asm}")
        if [j["asama"] for j in S] != sorted(j["asama"] for j in S):
            H.append("aşama sırası monoton değil")
        argp_ornek = []
        for j in S:
            kom, v, s = j["komut"], j["varyant"], str(j["seed"])
            if not v.startswith("test_"):
                H.append(f"{v}: test_ öneki yok")
            e = E.get((v, s))
            if e is None:
                H.append(f"{v} s{s}: beklentide eşleme yok"); continue
            rd = WS / "runs" / e["referans_run"]
            ref_yol = str(rd / "metrics.json")
            if kom[-3:] != ["--k5-test", "--val-referans", ref_yol] or kom.count("--k5-test") != 1 or kom.count("--val-referans") != 1:
                H.append(f"{v} s{s}: son 3 öğe --k5-test --val-referans <ref> değil")
            if not Path(kom[-1]).exists():
                H.append(f"{v} s{s}: --val-referans yolu yok")
            c = jload(rd / "config.json")
            ks, hata = kuyruk_satiri(c["kuyruk"], c["varyant"], s)
            beklenen_kom = test_komutu(K, ks["komut"]) if not hata else None
            if hata or kom[:-3] != beklenen_kom:
                H.append(f"{v} s{s}: komut referans kuyruk satırıyla bayt-bayt aynı değil ({hata})")
            elif json.dumps(kom[:-3], ensure_ascii=False).encode("utf-8") != json.dumps(beklenen_kom, ensure_ascii=False).encode("utf-8"):
                H.append(f"{v} s{s}: bayt düzeyinde fark")
            if v != "test_" + c["varyant"] or j["ebeveyn"] != c["run_id"]:
                H.append(f"{v} s{s}: varyant/ebeveyn referansla uyuşmuyor")
            if (j["zaman_siniri_dk"], j["kural"], j["gpu_zorunlu"]) != (ks["zaman_siniri_dk"], ks["kural"], ks["gpu_zorunlu"]):
                H.append(f"{v} s{s}: zaman/kural/gpu referans satırından farklı")
            m = jload(rd / "metrics.json")
            if (kom[kom.index("--set") + 1], kom[kom.index("--k") + 1], kom[kom.index("--seed") + 1]) != (m["set"], str(m["k"]), str(m["seed"])) \
                    or s != str(m["seed"]):
                H.append(f"{v} s{s}: (set,k,seed) referans metrics ile uyuşmuyor")
            if "test.jsonl" in " ".join(kom):
                H.append(f"{v} s{s}: komutta test.jsonl")
        # argparse geçişi: her betikten her aşama-1 satırı + ilk aşama-2 satırı (model yüklemeden)
        for j in [x for x in S if x["asama"] == 1] + [x for x in S if x["asama"] == 2][:1]:
            g, hata = argparse_gecis(j["komut"])
            ok = g is not None and g["k5_test"] is True and g["val_referans"] == j["komut"][-1] and not g["mods"]
            argp_ornek.append({"varyant": j["varyant"], "seed": j["seed"], "betik": j["komut"][1], "ok": ok, "sonuc": g, "hata": hata})
            if not ok:
                H.append(f"argparse geçişi başarısız: {j['varyant']} s{j['seed']} {hata or g}")
        # beklenti sözdizimi: sahte kökte beklenti_kontrol (pozitif: referans değerleri → GEÇTİ; negatif: 1 ulp bozuk → İHLAL)
        bk = beklenti_sahte(ad, S, E)
        if bk != {"pozitif": [0, 0, 0], "negatif": 2, "test_anahtar_kurali": 0}:
            H.append(f"beklenti_kontrol sahte kök sonucu beklenmedik: {bk}")
        print(json.dumps({"kuyruk": ad, "satir": len(S), "asama": asm, "hata": H, "argparse": argp_ornek, "beklenti_sahte": bk},
                         ensure_ascii=False, indent=1))
        rc |= bool(H)
    return int(rc)


def beklenti_sahte(ad, S, E):
    """Geçici kökte damgalı sahte koşumlar (metrics = referansın val anahtarları + kisaltilmis/gpu_tasma) → beklenti_kontrol rc'leri."""
    sonuc = {"pozitif": [], "negatif": None, "test_anahtar_kurali": None}
    bq = WS / "kuyruk" / f"{ad}.beklenti.json"
    B = jload(bq)
    # test metriği hakkında kural sayısı (0 olmalı): ana metrik ve ikincil_aralik metrikleri test_ ile başlamamalı
    sonuc["test_anahtar_kurali"] = int(B["metrik"].startswith("test")) + sum(
        1 for a in B["asama"].values() for r in a["kurallar"] if str(r.get("metrik", "")).startswith("test"))
    for bozuk in (False, True):
        with tempfile.TemporaryDirectory() as td:
            kok = Path(td)
            (kok / "kuyruk").mkdir()
            shutil.copy(bq, kok / "kuyruk" / bq.name)
            ilk = True
            for j in S:
                e = E[(j["varyant"], str(j["seed"]))]
                m = jload(WS / "runs" / e["referans_run"] / "metrics.json")
                mm = {kk: m[kk] for kk in ("val_macro_f1", "valfs_macro_f1", "val_accuracy", "valfs_accuracy", "set", "k", "seed")}
                mm.update(kisaltilmis=0, gpu_tasma=0)
                if bozuk and ilk and j["asama"] == 1:
                    mm[METRIK] = float(mm[METRIK]) + 1e-12
                    ilk = False
                d = kok / "runs" / f"20990101-000000_{j['varyant']}_s{j['seed']}"
                d.mkdir(parents=True)
                (d / "config.json").write_text(json.dumps({"run_id": d.name, "varyant": j["varyant"], "seed": str(j["seed"]),
                                                           "kuyruk": ad, "asama": j["asama"]}), encoding="utf-8")
                (d / ".done").write_text(json.dumps({"rc": 0, "sure_sn": 1.0, "metrics_var": True, "metrics": mm}), encoding="utf-8")
            asamalar = [1] if bozuk else [1, 2, 3]
            rcs = []
            for a_ in asamalar:
                r = subprocess.run([sys.executable, str(SK / "beklenti_kontrol.py"), "--kok", str(kok), "--kuyruk", ad, "--asama", str(a_)],
                                   capture_output=True, text=True, encoding="utf-8")
                rcs.append(r.returncode)
            if bozuk:
                sonuc["negatif"] = rcs[0]
            else:
                sonuc["pozitif"] = rcs
    return sonuc


def main():
    p = argparse.ArgumentParser(allow_abbrev=False)
    sp = p.add_subparsers(dest="alt", required=True)
    y = sp.add_parser("yaz")
    y.add_argument("--kuyruk", required=True, choices=sorted(KUYRUKLAR) + ["hepsi"])
    y.add_argument("--kuru", action="store_true")
    y.add_argument("--sil", action="store_true", help="henüz başlatılmamış kuyruk dosyasını sıfırdan yaz")
    k = sp.add_parser("kontrol")
    k.add_argument("--kuyruk", required=True, choices=sorted(KUYRUKLAR) + ["hepsi"])
    a = p.parse_args()
    return cmd_yaz(a) if a.alt == "yaz" else cmd_kontrol(a)


if __name__ == "__main__":
    sys.exit(main())
