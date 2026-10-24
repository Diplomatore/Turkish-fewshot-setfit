#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
k5s_h06a_kuyruk_olustur.py — E2 (kart hipotezler/H06a-K5S.md; konu.md TARİHLİ EK 2026-10-22) keşifsel TEST kuyrukları + beklentileri.
`scripts/k5_test_kuyruk_olustur.py` (H04 test kuyruklarının üreticisi) DEĞİŞTİRİLMEDEN modül olarak içe aktarılır; referans eşlemesi
(kosum_tara, esle, kuyruk_satiri, test_komutu) ve aşamalama (asamala) onunkiyle aynıdır.

Kuyrukları BAŞLATMAZ (kosum-izleme.md K1: yalnız şef). Test kilidini yazmaz. test.jsonl'i AÇMAZ. Hiçbir metrics_test.json / preds_test
dosyasını OKUMAZ (yalnız config.json, .done rc/sure_sn, referans metrics.json'un set/k/seed/val/secim_sha256 alanları).

  k5s-test-H06a-offe-tsat (50): H06a_setfit_emrecan_emsec_{offe,tsat}_k{2..32} × s0–4. Satır = K4 referans koşumun (kuyruk k4-t3-H06a[-a3])
      kuyruk komutu, betik yolu → varyantlar/K5S_H06a_test/varyant_kos_offe_tsat.py, + `--k5-test --val-referans <ref>/metrics.json`.
      Varyant `test_<K4 adı>` (H04 test kuyruğuyla aynı adlandırma; `test_` öneki çıkarılınca K4 adıyla TAM eşleşme), ebeveyn = K4 ref.
      Aşama 1 = offe k2 s0 · 2 = tsat k2 s0, offe k8 s1, tsat k8 s1 · 3 = kalan 46 (seed-major) — H04 kuyruğuyla aynı.
  k5s-test-H06a-ttc (26): kuyruk/k5-ttc-H06a.jsonl'deki (koşulmadı, KAPANDI) dondurulmuş TTC satırlarının komutu, betik yolu →
      varyantlar/K5S_H06a_test/varyant_kos_ttc.py, + `--k5s-test`. Aşama 1 = D3 kontrol satırı (ilk_k + mmpnet, k2 s0) ·
      2 = k2 s0, k2 s1, k8 s1 · 3 = kalan 22 (seed-major). Ebeveyn: H06a satırlarında aynı (k, seed) H04 TTC test koşumu
      (karşılaştırma kolu); kontrol satırında test_baseline_setfit_mmpnet_ttc_k2_s0.

Beklenti (kuyruk/<ad>.beklenti.json; koşumdan ÖNCE): kartın "Beklenti dosyası taslağı" + D1–D4 mekanik kuralları. TEST METRİĞİ HAKKINDA
KURAL YOK (tavan kuralları yalnız 5 seed'lik hücrede, analiz betiğinde; kapıda hesaplanmaz).

Kullanım (WS kökü):
  env/.venv/Scripts/python.exe scripts/k5s_h06a_kuyruk_olustur.py yaz --kuyruk k5s-test-H06a-offe-tsat|k5s-test-H06a-ttc|hepsi [--kuru] [--sil]
  env/.venv/Scripts/python.exe scripts/k5s_h06a_kuyruk_olustur.py kontrol --kuyruk ...|hepsi     (CPU; model yüklemez, GPU'ya dokunmaz)
"""
import argparse
import importlib.util
import json
import os
import shutil
import statistics as st
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
_sp = importlib.util.spec_from_file_location("k5_test_kuyruk_olustur", WS / "scripts" / "k5_test_kuyruk_olustur.py")
kt = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(kt)
SK = kt.SK
KART = "hipotezler/H06a-K5S.md"
KART_SHA = "aa191464f56838e29fe4448c4a49e04321e3b18eb48c7bfcaf28d7f8042953d7"
METRIK = "valfs_macro_f1"
KLAR, SEEDLER = kt.KLAR, kt.SEEDLER
B_OT = "varyantlar/K5S_H06a_test/varyant_kos_offe_tsat.py"
B_TTC = "varyantlar/K5S_H06a_test/varyant_kos_ttc.py"
B_H06A = "varyantlar/H06a_emrecan_emsec/varyant_kos.py"
B_H06A_TTC = "varyantlar/K5_H06a_ttc/varyant_kos.py"
TTC_KAYNAK = "kuyruk/k5-ttc-H06a.jsonl"
KONTROL_V = "kontrol_K5S_H06a_ilkk_mmpnet_ttc_k2"
PARAM_EMRECAN = [1.10e8, 1.12e8]                 # kart: param_sayisi
N_TEST = {"offe": 3528, "tsat": 593, "ttc": 340}

K_OT = {"kollar": [("H06a_setfit_emrecan_emsec", s) for s in ("offe", "tsat")], "betik": B_H06A,
        "kaynak_kuyruk": {"k4-t3-H06a", "k4-t3-H06a-a3"}, "hipotez": "H06a-K5S", "test_betik": B_OT}
KUYRUKLAR = ("k5s-test-H06a-offe-tsat", "k5s-test-H06a-ttc")


def jload(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def tek_run(T, v, s):
    a = [r for r in T.get((v, str(s)), []) if r["rc"] == 0 and r["metrics_var"] and r["cfg"]["varyant"] == v]
    if len(a) != 1:
        raise SystemExit(f"RED: {v} s{s} için {len(a)} başarılı koşum (1 bekleniyordu)")
    return a[0]


# ───────────────────────── plan ─────────────────────────
def plan_ot(T):
    satirlar, hatalar = kt.esle("k5s-test-H06a-offe-tsat", K_OT, T)
    if hatalar or len(satirlar) != 50:
        raise SystemExit("RED (offe-tsat): referans eşlemesi " + f"{len(satirlar)}/50\n  " + "\n  ".join(hatalar))
    for x in satirlar:                                       # (D2) koşumdan ÖNCE: seçim dosyası sha = K4 koşumu secim_sha256
        set_adi = kt.SET_AD[x["kisa"]]
        f = WS / "varyantlar" / "H06a_emrecan_emsec" / "kshot" / f"{set_adi}_k{x['k']}_s{x['seed']}.json"
        ref = jload(x["ref_yol"])
        if kt.sha(f) != ref.get("secim_sha256") or ref.get("secim_gomme") != "emrecan@7e10e2fb":
            raise SystemExit(f"RED (D2): {f.name} sha ≠ {x['ref_run']} secim_sha256 — kuyruk yazılmadı")
        h04 = tek_run(T, f"test_H04_setfit_emrecan_h02sec_{x['kisa']}_k{x['k']}", x["seed"])
        x["tahmin_sn"] = jload(h04["dir"] / ".done")["sure_sn"]     # aynı hücrenin H04 test koşumu süresi (yalnız süre)
        x["h04_test_run"] = h04["run_id"]
        x["etiket"] = (f"E2 K5S TEST (kart H06a-K5S; keşifsel) — {x['ref_varyant']} s{x['seed']}: yeniden eğitim + val bit-bit "
                       f"(ref {x['ref_run']}) + test")
    return kt.asamala(K_OT, satirlar)


def plan_ttc(T):
    S = [json.loads(l) for l in (WS / TTC_KAYNAK).read_text(encoding="utf-8").splitlines() if l.strip()]
    if (WS / "runs" / "kuyruklar" / "k5-ttc-H06a.baslat.json").exists():
        raise SystemExit("RED: k5-ttc-H06a başlatılmış görünüyor (kart: hiç koşulmadı) — dur, teşhis et")
    plan = []
    for j in S:
        v = j["varyant"]
        if not (v.startswith("H06a_setfit_emrecan_emsec_ttc_k") or v == "kontrol_K5_H06a_ilkk_mmpnet_ttc_k2"):
            continue
        kom = list(j["komut"])
        if kom[1] != B_H06A_TTC or any(b in kom for b in kt.BAYRAKLAR + ["--k5s-test"]) or any(b in kom for b in
                                                                                           ("--max-steps", "--eval-limit", "--train-limit", "--num-iterations", "--epochs")):
            raise SystemExit(f"RED: {v} s{j['seed']} kaynak satır beklenen biçimde değil")
        k, s = int(kom[kom.index("--k") + 1]), int(kom[kom.index("--seed") + 1])
        if str(s) != str(j["seed"]) or kom[kom.index("--set") + 1] != "ttc3600":
            raise SystemExit(f"RED: {v} (k,seed,set) uyuşmazlığı")
        kontrol = v.startswith("kontrol_")
        yeni = [kom[0], B_TTC] + kom[2:] + ["--k5s-test"]
        if kontrol:
            eb = tek_run(T, "test_baseline_setfit_mmpnet_ttc_k2", 0)
            sure = jload(tek_run(T, "kontrol_K5_H04_ilkk_mmpnet_ttc_k2", 0)["dir"] / ".done")["sure_sn"] + 20.0
            x = {"varyant": KONTROL_V, "kisa": "ttc", "k": k, "seed": s, "asama": 1, "ebeveyn": eb["run_id"], "tahmin_sn": sure,
                 "etiket": "E2 K5S TTC kontrol (D3): K5S TTC sarmalayıcısı --secim ilk_k + gövde mmpnet → K3 baseline_setfit_mmpnet_ttc_k2_s0 "
                           "val'i ve K5 test_baseline_setfit_mmpnet_ttc_k2_s0 test tahmin vektörü bit-bit (betikle ==)"}
        else:
            eb = tek_run(T, f"test_H04_setfit_emrecan_h02sec_ttc_k{k}", s)
            x = {"varyant": "test_" + v, "kisa": "ttc", "k": k, "seed": s, "ebeveyn": eb["run_id"],
                 "tahmin_sn": jload(eb["dir"] / ".done")["sure_sn"],
                 "asama": 2 if (k, s) in {(2, 0), (2, 1), (8, 1)} else 3,
                 "etiket": f"E2 K5S TTC TEST (kart H06a-K5S; keşifsel) — {v} s{s}: H06a TTC (val referansı yok; val + test aynı koşumdan)"}
        x.update({"komut": yeni, "kaynak_komut": kom, "zs": j["zaman_siniri_dk"], "kural": j["kural"], "gpu": bool(j["gpu_zorunlu"])})
        plan.append(x)
    if len(plan) != 26 or sum(x["varyant"] == KONTROL_V for x in plan) != 1:
        raise SystemExit(f"RED: TTC plan {len(plan)}/26")
    if sorted((x["k"], x["seed"]) for x in plan if x["varyant"] != KONTROL_V) != sorted((k, s) for k in KLAR for s in SEEDLER):
        raise SystemExit("RED: TTC ızgarası eksik/çift")
    return sorted(plan, key=lambda x: (x["asama"], x["seed"], x["k"]))


# ───────────────────────── beklenti ─────────────────────────
def ik(metrik, alt, ust, kaynak):
    return {"tur": "ikincil_aralik", "metrik": metrik, "alt": alt, "ust": ust, "kaynak": kaynak}


def ortak_kurallar():
    return [ik("gpu_tasma", 0, 0, "kart D4"), ik("kisaltilmis", 0, 0, "test kipi yalnız kısaltılmamış koşum"),
            ik("max_len", 256, 256, "kart beklenti taslağı max_len [256,256]"), ik("metrics_test_var", 1, 1, "test kipi devrede")]


def beklenti_ot(plan):
    B = {"_aciklama": (
            "ÖN-KAYIT (E2, kart hipotezler/H06a-K5S.md, keşifsel; konu.md TARİHLİ EK 2026-10-22). Koşumdan ÖNCE yazıldı; değiştirilmez. "
            f"YALNIZ MEKANİK/VAL KURALLARI. Ana kapı metriği {METRIK} (val) — her varyant için K4 H06a referans koşum(lar)ının değerine EŞİTLİK "
            "(alt = ust = statistics.mean; beklenti_kontrol aynı tam-kesir ortalamayı hesaplar). Koşum-düzeyi D1 bit-bit (val/valfs makro-F1 + "
            "doğruluk, Python ==) rakip_kos.py --k5-test içinde: fark → k5_test_RED.json + rc=98, test değerlendirilmez; sarmalayıcı ayrıca "
            "bağımsız yeniden denetler (val_bitbit) ve fark varsa rc≠0. D2: secim_sha_K4_ayni (eğitimden önce de denetlenir). D4: gpu_tasma=0. "
            "Kuyruk --ilk-hatada-dur ile koşulur (ilk rc≠0'da DUR). TEST METRİĞİ HAKKINDA HİÇBİR KURAL YOK; tavan kuralları (H06a−H04 test, "
            "OffE k=2 +0.20, diğer +0.10) YALNIZ 5 seed'lik hücrede analiz betiğinde değerlendirilir, kapıda hesaplanmaz (kart). Aşama 3 son "
            "aşama → şef elle `beklenti_kontrol.py --kok WS --kuyruk k5s-test-H06a-offe-tsat --asama 3`."),
         "metrik": METRIK, "yon": "max", "asama": {}}
    for a in (1, 2, 3):
        P = [x for x in plan if x["asama"] == a]
        L = [{"tur": "sonlu"}, {"tur": "min_kosum", "n": len(P)}]
        if a == 3:
            L.append({"tur": "farkli_seedler_farkli"})
        L += ortak_kurallar() + [
            ik("val_bitbit", 1, 1, "kart D1: val/valfs makro-F1 + doğruluk == K4 H06a koşumu (50/50)"),
            ik("secim_sha_K4_ayni", 1, 1, "kart D2: secim_sha256 == K4 koşumu (50/50)"),
            ik("n_test_beklenen_ayni", 1, 1, "kart test_n: OffE 3528 / TSAT 593 (data/data_manifest.md)"),
            ik("secim_gomme_emrecan", 1, 1, "H06a seçim uzayı emrecan@7e10e2fb"),
            ik("kshot_gecerli", 1, 1, "H06a K4 mekanik alanı"),
            ik("param_sayisi", PARAM_EMRECAN[0], PARAM_EMRECAN[1], "kart param_sayisi [1.10e8, 1.12e8] (emrecan BERT 110,617,344)")]
        for v in dict.fromkeys(x["varyant"] for x in P):
            Q = [x for x in P if x["varyant"] == v]
            e = st.mean([jload(x["ref_yol"])[METRIK] for x in Q])
            L.append({"tur": "aralik", "varyant": v, "alt": e, "ust": e,
                      "kaynak": f"kart D1 val bit-bit: K4 referans {', '.join(x['ref_run'] for x in Q)} {METRIK} (seed "
                                f"{','.join(str(x['seed']) for x in Q)}; statistics.mean). Test kipi eğitim yolunu değiştirmez."})
        B["asama"][str(a)] = {"aciklama": {1: "DUMAN-YERİNE (tam protokol; OffE k=2 s0 — test kipi zincirinin uçtan uca kanıtı)",
                                           2: "ÖN-UÇUŞ (ızgaranın parçası)", 3: "TAM (kalan; ızgaranın parçası)"}[a] + f" — {len(P)} koşum",
                              "kurallar": L}
    B["_referans_esleme"] = [{"varyant": x["varyant"], "seed": x["seed"], "asama": x["asama"], "referans_run": x["ref_run"],
                              "referans_kuyruk": x["ref_kuyruk"], "h04_test_run": x["h04_test_run"]} for x in plan]
    B["_komut_farki"] = (f"K4 referans komuttan tek fark betik yolu: {B_H06A} → {B_OT} (dondurulmuş H06a sarmalayıcısını değiştirmeden "
                         "yükleyen ince sarmalayıcı; eğitimden önce D2/test kilidi/D5 denetimi, sonra bilgi alanları) + sonda --k5-test --val-referans <ref>.")
    return B


def beklenti_ttc(plan, T):
    vref = jload(tek_run(T, "baseline_setfit_mmpnet_ttc_k2", 0)["dir"] / "metrics.json")
    kx = [x for x in plan if x["varyant"] == KONTROL_V][0]
    B = {"_aciklama": (
            "ÖN-KAYIT (E2, kart hipotezler/H06a-K5S.md, keşifsel). Koşumdan ÖNCE yazıldı; değiştirilmez. YALNIZ MEKANİK KURALLAR. "
            "Aşama 1 = kart D3 kontrol satırı: K5S TTC sarmalayıcısının test yolu (kanca; rakip_kos --k5-test bloğunun aynısı) --secim ilk_k + "
            "mmpnet ile K3 baseline_setfit_mmpnet_ttc_k2_s0 val'ini (4 anahtar ==; aralik eşitliği) ve K5 test_baseline_setfit_mmpnet_ttc_k2_s0 "
            "test tahmin + olasılık vektörünü ve test metriklerini (betikle ==; değer okunmaz) bit-bit üretmeli → değilse aşama 2'ye GEÇİLMEZ. "
            "Aşama 2/3 = H06a TTC (25): val referansı YOK (k5-ttc-H06a hiç koşulmadı) → D1 yok; D2 secim_sha_ozet_ayni + koşumdan önce "
            "d2_ttc_secim.json 25/25; n_test = n_val = 340; D4 gpu_tasma 0. TTC val değerleri hakkında gate kuralı YOK (kart: öngörülerin "
            "tutmaması hiçbir şeyi durdurmaz). TEST METRİĞİ HAKKINDA KURAL YOK. Kuyruk --ilk-hatada-dur ile koşulur. Aşama 3 → şef elle "
            "`beklenti_kontrol.py --kok WS --kuyruk k5s-test-H06a-ttc --asama 3`."),
         "metrik": METRIK, "yon": "max", "asama": {}}
    L1 = [{"tur": "sonlu"}, {"tur": "min_kosum", "n": 1}] + ortak_kurallar() + [
        {"tur": "aralik", "varyant": KONTROL_V, "alt": vref[METRIK], "ust": vref[METRIK],
         "kaynak": f"kart D3: K3 {tek_run(T, 'baseline_setfit_mmpnet_ttc_k2', 0)['run_id']} {METRIK} (bit-bit)"},
        ik("val_bitbit", 1, 1, "kart D3: val 4 anahtar == K3 baseline"),
        ik("metrik_ayni_EB", 1, 1, "K5_H06a_ttc kontrol alanı (val/valfs makro-F1 == kök)"),
        ik("kshot_ayni_EB", 1, 1, "ilk_k = create_samples(df,k,seed) = kök baseline k-shot"),
        ik("kontrol_test_tahmin_ayni", 1, 1, f"kart D3: preds_test tahmin vektörü == {kx['ebeveyn']}"),
        ik("kontrol_test_olasilik_ayni", 1, 1, f"kart D3: preds_test olasılıkları == {kx['ebeveyn']}"),
        ik("kontrol_test_metrik_ayni", 1, 1, f"kart D3: test_* metrikleri == {kx['ebeveyn']} (betik ==)"),
        ik("n_test", N_TEST["ttc"], N_TEST["ttc"], "kart test_n 340"), ik("n_val", 340, 340, "kart val_n 340"),
        ik("param_sayisi", vref["param_sayisi"], vref["param_sayisi"], "K3 baseline mmpnet param_sayisi")]
    B["asama"]["1"] = {"aciklama": "D3 KONTROL (TTC test yolu doğrulaması) — 1 koşum", "kurallar": L1}
    for a in (2, 3):
        P = [x for x in plan if x["asama"] == a]
        L = [{"tur": "sonlu"}, {"tur": "min_kosum", "n": len(P)}]
        if a == 3:
            L.append({"tur": "farkli_seedler_farkli"})
        L += ortak_kurallar() + [
            ik("secim_sha_ozet_ayni", 1, 1, "kart D2 (TTC): sha = K5_H06a_ttc/kshot/_ozet.json"),
            ik("secim_gomme_emrecan", 1, 1, "seçim uzayı emrecan@7e10e2fb"), ik("kshot_gecerli", 1, 1, "K5_H06a_ttc mekanik alanı"),
            ik("n_test", N_TEST["ttc"], N_TEST["ttc"], "kart test_n 340"), ik("n_val", 340, 340, "kart val_n 340"),
            ik("param_sayisi", PARAM_EMRECAN[0], PARAM_EMRECAN[1], "kart param_sayisi [1.10e8, 1.12e8]")]
        B["asama"][str(a)] = {"aciklama": {2: "ÖN-UÇUŞ (ızgaranın parçası: k2 s0, k2 s1, k8 s1)", 3: "TAM (kalan 22; seed-major)"}[a]
                              + f" — {len(P)} koşum", "kurallar": L}
    B["_satirlar"] = [{"varyant": x["varyant"], "seed": x["seed"], "asama": x["asama"], "ebeveyn": x["ebeveyn"]} for x in plan]
    B["_komut_farki"] = (f"{TTC_KAYNAK} (dondurulmuş, hiç koşulmamış K5 TTC H06a satırları) komutundan tek fark betik yolu: {B_H06A_TTC} → "
                         f"{B_TTC} + sonda --k5s-test (sarmalayıcı tüketir, köprüye geçmez). Varyant test_<ad>; kontrol {KONTROL_V}.")
    B["_d2_dogrulama"] = {"dosya": "varyantlar/K5S_H06a_test/d2_ttc_secim.json",
                          "sha256": kt.sha(WS / "varyantlar/K5S_H06a_test/d2_ttc_secim.json"),
                          "sonuc": jload(WS / "varyantlar/K5S_H06a_test/d2_ttc_secim.json")["SONUC"]}
    return B


def kunye(B, plan, ad):
    betikler = sorted({x["komut"][1] for x in plan} | {B_H06A, B_H06A_TTC, kt.R_SETFIT, "varyantlar/K5S_H06a_test/k5s_ortak.py",
                                                       "varyantlar/_ortak/t3_ortak.py", "varyantlar/_ortak/ortak.py"})
    B["_kod_sha256"] = {b: kt.sha(WS / b) for b in betikler}
    B["_kart"] = {"dosya": KART, "sha256": kt.sha(WS / KART), "mtime": datetime.fromtimestamp((WS / KART).stat().st_mtime).isoformat()}
    B["_onkayit"] = {"dosya": "konu.md", "sha256": kt.sha(WS / "konu.md"), "madde": "TARİHLİ EK 2026-10-22 (E2)"}
    B["_durdurma"] = {"D1": "rc=98 (rakip_kos) / sarmalayıcı rc≠0 → --ilk-hatada-dur", "D2": "eğitimden önce SystemExit",
                      "D3": "aşama-1 kapısı (TTC)", "D4": "gpu_tasma kuralı", "D5": "sarmalayıcı: E2 kümülatif > 7.5 sa → başlatmaz (rc≠0)",
                      "kuyruk_kos": "--kademeli --ilk-hatada-dur"}
    B["_test_kilidi"] = "sonuclar/test-kilidi.json bu üretici tarafından YAZILMADI; sarmalayıcı/rakip_kos eğitimden önce acik=true denetler."
    sn = sum(x["tahmin_sn"] for x in plan)
    B["_tahmin"] = {"satir": len(plan), "asama": {i: sum(1 for x in plan if x["asama"] == i) for i in (1, 2, 3)},
                    "tahmini_sa": round(sn / 3600, 2), "zaman_siniri_toplam_sa": round(sum(x["zs"] for x in plan) / 60, 1),
                    "kaynak": "aynı (set,k,seed) H04 test koşumunun .done sure_sn'si (aynı konfigürasyon, yalnız seçim farklı); TTC kontrol = "
                              "kontrol_K5_H04_ilkk_mmpnet_ttc_k2_s0 süresi + 20 sn test çıkarımı"}
    B["_yazildi"] = datetime.now().isoformat(timespec="seconds")
    return B


# ───────────────────────── yaz ─────────────────────────
def planla(ad, T):
    return plan_ot(T) if ad.endswith("offe-tsat") else plan_ttc(T)


def cmd_yaz(a):
    adlar = list(KUYRUKLAR) if a.kuyruk == "hepsi" else [a.kuyruk]
    if kt.sha(WS / KART) != KART_SHA:
        raise SystemExit("RED: kart sha256 onaylı damgayla aynı değil")
    T = kt.kosum_tara()
    for ad in adlar:
        kd = WS / "runs" / "kuyruklar"
        if (kd / f"{ad}.baslat.json").exists() or (kd / f"{ad}.KUYRUK.done").exists():
            raise SystemExit(f"HATA: {ad} başlatılmış; yeniden yazılamaz")
        if any(str(r["cfg"].get("kuyruk")) == ad for L in T.values() for r in L):
            raise SystemExit(f"HATA: runs/ altında {ad} koşumu var — beklenti 'koşumdan önce' yazılamaz")
        plan = planla(ad, T)
        B = kunye(beklenti_ot(plan) if ad.endswith("offe-tsat") else beklenti_ttc(plan, T), plan, ad)
        print(json.dumps({"kuyruk": ad, **B["_tahmin"]}, ensure_ascii=False))
        if a.kuru:
            for x in plan:
                print(x["asama"], x["varyant"], x["seed"], x["zs"], x.get("ref_run", x.get("ebeveyn")))
            continue
        jq = WS / "kuyruk" / f"{ad}.jsonl"
        bq = WS / "kuyruk" / f"{ad}.beklenti.json"
        if jq.exists() or bq.exists():
            if not a.sil:
                raise SystemExit(f"HATA: {jq} / beklenti var (--sil ile sıfırdan yaz)")
            jq.unlink(missing_ok=True); bq.unlink(missing_ok=True)
        # beklenti ÖNCE (koşumdan önce ön-kayıt), sonra satırlar
        bq.write_text(json.dumps(B, ensure_ascii=False, indent=1), encoding="utf-8")
        for x in plan:
            cmd = [sys.executable, str(SK / "kuyruk.py"), "--kok", str(WS), "ekle", ad, "--varyant", x["varyant"], "--seed", str(x["seed"]),
                   "--asama", str(x["asama"]), "--ebeveyn", x.get("ref_run") or x["ebeveyn"], "--zaman-siniri-dk", str(x["zs"]),
                   "--kural", x["kural"], "--etiket", x["etiket"], "--hipotez", "H06a-K5S"]
            if x["gpu"]:
                cmd += ["--gpu-zorunlu"]
            r = subprocess.run(cmd + ["--"] + x["komut"], capture_output=True, text=True, encoding="utf-8")
            if r.returncode != 0:
                raise SystemExit(f"ekle başarısız: {r.stdout}\n{r.stderr}")
        print(f"yazıldı: {jq} ({len(plan)} satır) ve {bq.name} (BAŞLATILMADI)")
    return 0


# ───────────────────────── kontrol (CPU) ─────────────────────────
ON_DENETIM_KOD = r"""
import sys, json, os, importlib.util
os.environ["CUDA_VISIBLE_DEVICES"] = ""
WS, betik, argv = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
sys.argv = [betik] + argv
sp = importlib.util.spec_from_file_location("vk", os.path.join(WS, betik)); vk = importlib.util.module_from_spec(sp); sp.loader.exec_module(vk)
D = vk.on_denetim()
# köprü argparse (model yüklemeden): dondurulmuş sarmalayıcının parser'ı + rakip_kos.argumanlar
sys.path.insert(0, os.path.join(WS, "varyantlar", "_ortak"))
def yukle(ad, yol):
    s = importlib.util.spec_from_file_location(ad, yol); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
dm = yukle("dm", str(vk.KAYNAK))
ozel, kalan = dm.ortak.argv_ayir(dm.parser(), sys.argv[1:])
rk = yukle("rakip_kos", os.path.join(WS, "scripts", "rakip_kos.py"))
sys.argv = ["rakip_kos.py"] + kalan
a = rk.argumanlar()
print(json.dumps({"ok": True, "k5_test": a.k5_test, "val_referans": a.val_referans, "set": a.set, "k": a.k, "seed": a.seed,
                  "secim": getattr(ozel, "secim", None), "kontrol": D.get("kontrol"),
                  "mods": sorted(m for m in sys.modules if m.split(".")[0] in ("torch", "setfit", "transformers"))}))
"""


def on_denetim_gecis(kom):
    r = subprocess.run([kom[0], "-c", ON_DENETIM_KOD, str(WS), kom[1], json.dumps(kom[2:])], capture_output=True, text=True,
                       encoding="utf-8", cwd=str(WS), env={**os.environ, "CUDA_VISIBLE_DEVICES": "", "PYTHONIOENCODING": "utf-8"})
    if r.returncode != 0:
        return None, (r.stdout + r.stderr)[-600:]
    return json.loads(r.stdout.strip().splitlines()[-1]), None


def sahte_kontrol(ad, S, T):
    """Geçici kökte damgalı sahte koşumlar → beklenti_kontrol rc (pozitif: beklenen alanlar → 0; negatif: tek alan bozuk → 2)."""
    B = jload(WS / "kuyruk" / f"{ad}.beklenti.json")
    test_kural = int(B["metrik"].startswith("test")) + sum(1 for x in B["asama"].values() for r in x["kurallar"]
                                                           if str(r.get("metrik", "")).startswith("test"))
    vref = jload(tek_run(T, "baseline_setfit_mmpnet_ttc_k2", 0)["dir"] / "metrics.json")

    def mm(j):
        m = {"kisaltilmis": 0, "gpu_tasma": 0, "max_len": 256, "metrics_test_var": 1}
        if j["varyant"] == KONTROL_V:
            m.update({kk: vref[kk] for kk in ("val_macro_f1", "valfs_macro_f1")}, val_bitbit=1, metrik_ayni_EB=1, kshot_ayni_EB=1,
                     kontrol_test_tahmin_ayni=1, kontrol_test_olasilik_ayni=1, kontrol_test_metrik_ayni=1, n_test=340, n_val=340,
                     param_sayisi=vref["param_sayisi"])
        elif ad.endswith("ttc"):
            m.update(valfs_macro_f1=0.5 + 0.01 * int(j["seed"]) + 0.001 * int(j["komut"][j["komut"].index("--k") + 1]),
                     secim_sha_ozet_ayni=1, secim_gomme_emrecan=1, kshot_gecerli=1, n_test=340, n_val=340, param_sayisi=110617344)
        else:
            r = jload(j["komut"][-1])
            m.update({kk: r[kk] for kk in ("val_macro_f1", "valfs_macro_f1")}, val_bitbit=1, secim_sha_K4_ayni=1, n_test_beklenen_ayni=1,
                     secim_gomme_emrecan=1, kshot_gecerli=1, param_sayisi=110617344)
        return m
    sonuc = {}
    for bozuk in (False, True):
        with tempfile.TemporaryDirectory() as td:
            kok = Path(td)
            (kok / "kuyruk").mkdir()
            shutil.copy(WS / "kuyruk" / f"{ad}.beklenti.json", kok / "kuyruk" / f"{ad}.beklenti.json")
            ilk = True
            for j in S:
                m = mm(j)
                if bozuk and ilk and j["asama"] == 1:
                    m["val_bitbit" if "val_bitbit" in m else "valfs_macro_f1"] = 0
                    ilk = False
                d = kok / "runs" / f"20990101-000000_{j['varyant']}_s{j['seed']}"
                d.mkdir(parents=True)
                (d / "config.json").write_text(json.dumps({"run_id": d.name, "varyant": j["varyant"], "seed": str(j["seed"]), "kuyruk": ad,
                                                           "asama": j["asama"]}), encoding="utf-8")
                (d / ".done").write_text(json.dumps({"rc": 0, "sure_sn": 1.0, "metrics_var": True, "metrics": m}), encoding="utf-8")
            rcs = []
            for a_ in ([1] if bozuk else [1, 2, 3]):
                r = subprocess.run([sys.executable, str(SK / "beklenti_kontrol.py"), "--kok", str(kok), "--kuyruk", ad, "--asama", str(a_)],
                                   capture_output=True, text=True, encoding="utf-8")
                rcs.append(r.returncode)
            sonuc["negatif" if bozuk else "pozitif"] = rcs
    sonuc["test_anahtar_kurali"] = test_kural
    return sonuc


def cmd_kontrol(a):
    adlar = list(KUYRUKLAR) if a.kuyruk == "hepsi" else [a.kuyruk]
    T = kt.kosum_tara()
    rc = 0
    for ad in adlar:
        S = [json.loads(l) for l in (WS / "kuyruk" / f"{ad}.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        plan = planla(ad, T)
        H = []
        beklenen = 50 if ad.endswith("offe-tsat") else 26
        if len(S) != beklenen or len(S) != len(plan):
            H.append(f"satır sayısı {len(S)} ≠ {beklenen}")
        if [j["asama"] for j in S] != sorted(j["asama"] for j in S):
            H.append("aşama sırası monoton değil")
        for j, x in zip(S, plan):
            if (j["varyant"], str(j["seed"]), j["asama"], j["komut"], j["ebeveyn"]) != (x["varyant"], str(x["seed"]), x["asama"], x["komut"],
                                                                                    x.get("ref_run") or x["ebeveyn"]):
                H.append(f"{j['varyant']} s{j['seed']}: satır plana bayt-bayt eşit değil")
            if ad.endswith("offe-tsat"):
                ks, hata = kt.kuyruk_satiri(x["ref_kuyruk"], x["ref_varyant"], x["seed"])
                if hata or j["komut"][:-3] != kt.test_komutu(K_OT, ks["komut"]) or j["komut"][-3:] != ["--k5-test", "--val-referans", x["ref_yol"]]:
                    H.append(f"{j['varyant']} s{j['seed']}: komut K4 referans satırı + test bayrakları değil ({hata})")
                if (j["zaman_siniri_dk"], j["kural"], j["gpu_zorunlu"]) != (ks["zaman_siniri_dk"], ks["kural"], ks["gpu_zorunlu"]):
                    H.append(f"{j['varyant']} s{j['seed']}: zaman/kural/gpu referanstan farklı")
            else:
                if j["komut"][:1] + j["komut"][2:-1] != x["kaynak_komut"][:1] + x["kaynak_komut"][2:] or j["komut"][-1] != "--k5s-test":
                    H.append(f"{j['varyant']} s{j['seed']}: komut kaynak TTC satırı + --k5s-test değil")
            if "test.jsonl" in " ".join(j["komut"]):
                H.append("komutta test.jsonl")
        # ön-denetim geçişi: HER satır (D2/test kilidi/D5/argparse; model yüklemeden, CUDA gizli)
        ok_n, ornek = 0, []
        for j in S:
            g, hata = on_denetim_gecis(j["komut"])
            ok = g is not None and not g["mods"] and (g["k5_test"] is ad.endswith("offe-tsat"))
            if ad.endswith("offe-tsat") and ok:
                ok = g["val_referans"] == j["komut"][-1]
            ok_n += ok
            if not ok:
                H.append(f"ön-denetim geçişi başarısız: {j['varyant']} s{j['seed']} {hata or g}")
            if len(ornek) < 2:
                ornek.append(g)
        bk = sahte_kontrol(ad, S, T)
        if not (all(x == 0 for x in bk["pozitif"]) and bk["negatif"] == [2] and bk["test_anahtar_kurali"] == 0):
            H.append(f"beklenti sahte kök sonucu beklenmedik: {bk}")
        print(json.dumps({"kuyruk": ad, "satir": len(S), "asama": {i: sum(1 for j in S if j["asama"] == i) for i in (1, 2, 3)},
                          "on_denetim_gecti": f"{ok_n}/{len(S)}", "ornek": ornek, "beklenti_sahte": bk, "hata": H}, ensure_ascii=False, indent=1))
        rc |= bool(H)
    return int(rc)


def main():
    p = argparse.ArgumentParser(allow_abbrev=False)
    sp = p.add_subparsers(dest="alt", required=True)
    y = sp.add_parser("yaz")
    y.add_argument("--kuyruk", required=True, choices=list(KUYRUKLAR) + ["hepsi"])
    y.add_argument("--kuru", action="store_true")
    y.add_argument("--sil", action="store_true")
    k = sp.add_parser("kontrol")
    k.add_argument("--kuyruk", required=True, choices=list(KUYRUKLAR) + ["hepsi"])
    a = p.parse_args()
    return cmd_yaz(a) if a.alt == "yaz" else cmd_kontrol(a)


if __name__ == "__main__":
    sys.exit(main())
