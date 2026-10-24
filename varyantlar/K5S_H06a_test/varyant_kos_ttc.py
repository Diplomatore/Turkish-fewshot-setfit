#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
K5S (E2) TTC TEST sarmalayıcısı — kart hipotezler/H06a-K5S.md (keşifsel; ana sistem H04 DEĞİŞMEZ).

Dondurulmuş `varyantlar/K5_H06a_ttc/varyant_kos.py`'yi DEĞİŞTİRMEDEN modül olarak yükler ve onun main()'ini çağırır.
Konfigürasyon (gövde emrecan@7e10e2fb, seçim dosyaları K5_H06a_ttc/kshot, num_iterations 20, max_len 256, ...) K5 TTC H06a
satırlarıyla BİREBİR; kuyruk komutu kuyruk/k5-ttc-H06a.jsonl satırının aynısı + yalnız betik yolu bu dosya + `--k5s-test`.

NEDEN rakip_kos --k5-test DEĞİL: o yol val referans koşumu ister (bit-bit). H06a TTC'de hiç koşulmadı (k5-ttc-H06a KAPANDI) →
referans YOK (kart: TTC'de D1 yok; "aynı koşum TTC val değerini de üretir"). Bu yüzden test değerlendirmesi burada, rakip_kos'un
--k5-test bloğunun AYNISI olarak ve AYNI NOKTADA yapılır: köprü `karisiklik.json`'ı yazdığı anda (val tahminlerinden hemen sonra,
metrics.json'dan önce — rakip_kos test bloğunun yeri) kanca: test.jsonl → model.predict_proba(texts, batch_size=32, as_numpy=True)
→ float64 → argmax → rk.metrikler → metrics_test.json (+ val anahtarları) ve preds_test.jsonl (aynı biçim).
Bu yolun doğruluğu (kart D3) kontrol satırıyla sınanır: `--secim ilk_k` + gövde mmpnet → K3 `baseline_setfit_mmpnet_ttc_k2_s0`
val'ini (4 anahtar ==) VE K5 `test_baseline_setfit_mmpnet_ttc_k2_s0` test tahmin vektörünü (preds_test.jsonl tahmin + olasılık ==)
bit-bit üretmeli; karşılaştırma betikle yapılır, test değeri yazdırılmaz.

Dondurulmuş sarmalayıcının `test_kilidi_kur`'u (test.jsonl okunursa düşür) yalnız --k5s-test ile bu kanca kurucusuyla değiştirilir;
test kilidi bunun yerine: sonuclar/test-kilidi.json acik=true şartı + test yalnız eğitim ve val tahmini bittikten sonra okunur.
EĞİTİMDEN ÖNCE ayrıca: kısaltma yok; --k5-test/--val-referans yok; (D2) seçim doğrulaması d2_ttc_secim.json 25/25 ve _ozet.json
sha'sı o doğrulamadaki ile aynı; (D5) E2 bütçesi ≤ 7.5 sa.
metrics.json'a eklenen bilgi alanları (test_ öneki YOK): k5s, k5s_kip, n_test, n_val, metrics_test_var, kilit_sha256_k5s,
e2_kumulatif_sa_once, d2_dogrulama_sha256; kontrol kipinde val_bitbit, kontrol_test_tahmin_ayni, kontrol_test_olasilik_ayni,
kontrol_test_metrik_ayni, kontrol_test_ref_run.
"""
import importlib.util
import json
import sys
from pathlib import Path

if "--k5s-test" not in sys.argv[1:]:
    raise SystemExit("HATA: K5S TTC sarmalayıcısı yalnız --k5s-test ile çalışır")
sys.argv = [x for x in sys.argv if x != "--k5s-test"]       # köprüye gitmez

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import k5s_ortak as ko  # noqa: E402

KAYNAK = HERE.parent / "K5_H06a_ttc" / "varyant_kos.py"
KSHOT_OZET = HERE.parent / "K5_H06a_ttc" / "kshot" / "_ozet.json"
D2_DOSYA = HERE / "d2_ttc_secim.json"
SET = "ttc3600"
N_BEKLENEN = 340                                              # kart: test_n 340, val_n 340
VAL_ANAHTAR = ("val_macro_f1", "valfs_macro_f1", "val_accuracy", "valfs_accuracy")
KONTROL_VAL_REF = "baseline_setfit_mmpnet_ttc_k{k}"           # K3 val koşumu
KONTROL_TEST_REF = "test_baseline_setfit_mmpnet_ttc_k{k}"     # K5 test koşumu (rakip_kos --k5-test)
DURUM = {}


def arg(ad, zorunlu=True):
    a = sys.argv[1:]
    if ad in a:
        return a[a.index(ad) + 1]
    if zorunlu:
        raise SystemExit(f"HATA: {ad} eksik")
    return None


def on_denetim():
    argv = sys.argv[1:]
    if "--k5-test" in argv or "--val-referans" in argv:
        raise SystemExit("HATA: K5S TTC yolu rakip_kos --k5-test kullanmaz (val referansı yok); bayrakları kaldır")
    if any(x.startswith("--kshot-dizin") for x in argv):
        raise SystemExit("HATA: K5S test kipinde --kshot-dizin verilemez")
    ko.kisaltma_yok(argv)
    if arg("--set") != SET:
        raise SystemExit(f"HATA: yalnız {SET}")
    kontrol = arg("--secim", zorunlu=False) == "ilk_k"
    if not kontrol:                                           # (D2) koşumdan ÖNCE
        d2 = ko.jload(D2_DOSYA)
        if not (d2.get("SONUC") == "GEÇTİ" and d2.get("birebir") == 25 == d2.get("n") and d2.get("sha_ozet") == 25
                and d2.get("ozet_sha256") == ko.sha256(KSHOT_OZET)):
            raise SystemExit("HATA (D2): TTC seçim doğrulaması (d2_ttc_secim.json) 25/25 değil ya da _ozet.json sonradan değişti — başlatılmadı")
    kilit = ko.test_kilidi()
    e2 = ko.butce_denetle()
    return {"kontrol": kontrol, "kilit": kilit, "e2": e2, "k": int(arg("--k")), "seed": int(arg("--seed")),
            "d2_sha": ko.sha256(D2_DOSYA) if not kontrol else ""}


def test_degerlendir(rk, run_dir):
    """rakip_kos.py --k5-test bloğunun aynısı (SetFit `tahmin`: predict_proba(batch 32, as_numpy) → float64 → argmax)."""
    import numpy as np
    model = DURUM["yak"]["model"]
    dd = rk.WS / "data" / SET
    C = rk.SETLER[SET]["C"]
    etiket_adi = {}
    for r in rk.oku_jsonl(dd / "train.jsonl"):
        etiket_adi[int(r["label"])] = r["label_text"]
    assert sorted(etiket_adi) == list(range(C))
    test = rk.oku_jsonl(dd / "test.jsonl")
    pr = model.predict_proba([r["text"] for r in test], batch_size=32, as_numpy=True)
    pr = np.asarray(pr, dtype=np.float64)
    p = pr.argmax(1)
    y = [int(r["label"]) for r in test]
    m = rk.metrikler(y, p.tolist(), C)
    DURUM["mt"] = {"test_accuracy": m["accuracy"], "test_macro_f1": m["macro_f1"],
                   **{f"test_f1_{etiket_adi[i]}": f for i, f in enumerate(m["sinif_f1"])},
                   "test_karisiklik": m["karisiklik"], "n_test": len(test),
                   "val_bitbit": None, "val_referans": None,
                   "val_referans_yok": "H06a TTC val koşumu yok (k5-ttc-H06a KAPANDI); val bu koşumun kendi çıktısı (kart H06a-K5S)",
                   "test_kilidi_sha256": DURUM["kilit"], "test_kipi": "K5S sarmalayıcı kancası (rakip_kos --k5-test bloğunun aynısı)"}
    with open(run_dir / "preds_test.jsonl", "w", encoding="utf-8") as f:
        for r, pi, pri in zip(test, p.tolist(), pr.tolist()):
            f.write(json.dumps({"bolme": "test", "id": r["id"], "y": int(r["label"]), "tahmin": int(pi),
                                "olasilik": [round(x, 6) for x in pri]}, ensure_ascii=False) + "\n")


def kanca_kur(run_dir):
    def test_kipi_kur(rk):               # dondurulmuş test_kilidi_kur'un yerine (yalnız --k5s-test)
        asil = rk.atomik_yaz

        def kanca(yol, veri):
            asil(yol, veri)
            if Path(yol).name == "karisiklik.json" and Path(yol).resolve().parent == run_dir:
                test_degerlendir(rk, run_dir)
        rk.atomik_yaz = kanca
        DURUM["rk_atomik"] = asil
    return test_kipi_kur


def preds_oku(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def sonrasi(D, run_dir, out, vkos):
    if "mt" not in DURUM:
        raise SystemExit("HATA: test değerlendirmesi kancası çalışmadı (karisiklik.json yazılmadı mı?)")
    m = ko.jload(out)
    if m.get("kisaltilmis") != 0:
        raise SystemExit("HATA: kisaltilmis ≠ 0")
    mt = dict(DURUM["mt"], **{kk: m[kk] for kk in VAL_ANAHTAR if kk in m})
    DURUM["rk_atomik"](run_dir / "metrics_test.json", mt)
    n_val = len({r["id"] for r in preds_oku(run_dir / "preds_val.jsonl") if r["bolme"] == "val"})
    ek = {"k5s": ko.KART, "k5s_kip": "ttc_sarmalayici_kancasi" + ("_kontrol_D3" if D["kontrol"] else ""),
          "n_test": int(mt["n_test"]), "n_val": n_val, "metrics_test_var": 1,
          "kilit_sha256_k5s": D["kilit"], "e2_kumulatif_sa_once": D["e2"]}
    if not D["kontrol"]:
        ek["d2_dogrulama_sha256"] = D["d2_sha"]
    else:                                                     # (D3) betikle ==; test değeri yazdırılmaz
        vref = vkos.kosum_bul(KONTROL_VAL_REF.format(k=D["k"]), D["seed"])
        tref = vkos.kosum_bul(KONTROL_TEST_REF.format(k=D["k"]), D["seed"])
        vr = ko.jload(vref / "metrics.json")
        a = preds_oku(run_dir / "preds_test.jsonl")
        b = preds_oku(tref / "preds_test.jsonl")
        tr_mt = ko.jload(tref / "metrics_test.json")
        ek.update({"val_bitbit": int(all(m.get(kk) == vr.get(kk) for kk in VAL_ANAHTAR)), "val_referans_run": vref.name,
                   "kontrol_test_ref_run": tref.name,
                   "kontrol_test_tahmin_ayni": int([(r["id"], r["y"], r["tahmin"]) for r in a] == [(r["id"], r["y"], r["tahmin"]) for r in b]),
                   "kontrol_test_olasilik_ayni": int([r["olasilik"] for r in a] == [r["olasilik"] for r in b]),
                   "kontrol_test_metrik_ayni": int(all(mt.get(kk) == tr_mt.get(kk) for kk in tr_mt if kk.startswith("test_")
                                                       and kk != "test_kilidi_sha256"))})
    ko.metrics_ekle(out, ek)
    goster = {kk: v for kk, v in ek.items() if not kk.startswith(("kilit_", "d2_"))}
    print("[K5S H06a ttc] " + json.dumps(goster, ensure_ascii=False), flush=True)
    if D["kontrol"] and not all(ek[kk] == 1 for kk in ("val_bitbit", "kontrol_test_tahmin_ayni", "kontrol_test_olasilik_ayni",
                                                       "kontrol_test_metrik_ayni")):
        raise SystemExit("HATA (D3): kontrol satırı bit-bit üretmedi — DUR")
    return 0


def main():
    D = on_denetim()
    DURUM["kilit"] = D["kilit"]
    out = Path(arg("--out")).resolve()
    run_dir = out.parent
    spec = importlib.util.spec_from_file_location("k5_h06a_ttc_dondurulmus", KAYNAK)
    m = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = m
    spec.loader.exec_module(m)           # __name__ != "__main__" → onun main()'i burada çağrılmaz
    m.test_kilidi_kur = kanca_kur(run_dir)   # main() bu adı çağrı anında modül globalinden okur
    asil_gk = m.t3.gozlemci_kur

    def gk():
        y = asil_gk()
        DURUM["yak"] = y
        return y
    m.t3.gozlemci_kur = gk
    rc = m.main()
    if rc != 0:
        return rc
    return sonrasi(D, run_dir, out, m.vkos)


if __name__ == "__main__":
    sys.exit(main())
