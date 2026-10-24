#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
K5S (E2) OffE/TSAT TEST sarmalayıcısı — kart hipotezler/H06a-K5S.md (keşifsel; ana sistem H04 DEĞİŞMEZ).

Dondurulmuş `varyantlar/H06a_emrecan_emsec/varyant_kos.py`'yi DEĞİŞTİRMEDEN modül olarak yükler ve onun main()'ini çağırır
(K5_H04_ttc_test deseni). Eğitim yolu, seçim dosyaları, gövde pini ve köprü argümanları K4 H06a koşumuyla BİREBİR; kuyruk komutu
K4 referans satırının aynısı + yalnız betik yolu bu dosya + sonda `--k5-test --val-referans <K4 H06a koşumu>/metrics.json`.
Test değerlendirmesi ve koşum-düzeyi bit-bit val denetimi `scripts/rakip_kos.py` (sha 0f7b5bee…) --k5-test bloğundadır:
val/valfs makro-F1 + doğruluk `!=` → k5_test_RED.json + rc=98, test DEĞERLENDİRİLMEZ (kart D1).

Bu dosyanın eklediği (yalnız denetim + metrics.json bilgi alanları; test skoru OKUNMAZ/YAZDIRILMAZ):
  EĞİTİMDEN ÖNCE: --k5-test ve --val-referans şart; --kshot-dizin yasak (K4 dosyaları); referans koşum = K4 H06a koşumu
    (config.varyant == H06a_setfit_emrecan_emsec_<set>_k<k>, aynı seed, kuyruk k4-t3-H06a[-a3], rc=0);
    (D2) seçim dosyası sha256 == referansın secim_sha256'sı; test kilidi açık; kısaltma yok; (D5) E2 bütçesi ≤ 7.5 sa.
  SONRA (rc=0): val_bitbit (4 anahtar, Python ==, bağımsız yeniden denetim), secim_sha_K4_ayni, n_test (metrics_test.json'daki sayım),
    n_test_beklenen_ayni (OffE 3528 / TSAT 593), metrics_test_var, val_referans_run, k5s, e2_kumulatif_sa_once.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import k5s_ortak as ko  # noqa: E402

KAYNAK = HERE.parent / "H06a_emrecan_emsec" / "varyant_kos.py"
REF_KUYRUK = {"k4-t3-H06a", "k4-t3-H06a-a3"}
SET_KISA = {"offenseval_tr": "offe", "tsatweets": "tsat"}
N_TEST = {"offenseval_tr": 3528, "tsatweets": 593}            # kart beklenti taslağı test_n
VAL_ANAHTAR = ("val_macro_f1", "valfs_macro_f1", "val_accuracy", "valfs_accuracy")


def arg(ad):
    a = sys.argv[1:]
    if ad not in a:
        raise SystemExit(f"HATA: {ad} eksik")
    return a[a.index(ad) + 1]


def on_denetim():
    argv = sys.argv[1:]
    if "--k5-test" not in argv or "--val-referans" not in argv:
        raise SystemExit("HATA: K5S OffE/TSAT sarmalayıcısı yalnız --k5-test --val-referans <K4 H06a metrics.json> ile çalışır")
    if any(x.startswith("--kshot-dizin") for x in argv):
        raise SystemExit("HATA: K5S test kipinde --kshot-dizin verilemez (K4 seçim dosyaları kullanılır)")
    ko.kisaltma_yok(argv)
    set_adi, k, seed = arg("--set"), int(arg("--k")), int(arg("--seed"))
    if set_adi not in SET_KISA:
        raise SystemExit(f"HATA: set {set_adi} OffE/TSAT değil")
    ref_m = Path(arg("--val-referans")).resolve()
    ref_d = ref_m.parent
    cfg, done = ko.jload(ref_d / "config.json"), ko.jload(ref_d / ".done")
    beklenen_v = f"H06a_setfit_emrecan_emsec_{SET_KISA[set_adi]}_k{k}"
    if cfg.get("varyant") != beklenen_v or str(cfg.get("seed")) != str(seed) or cfg.get("kuyruk") not in REF_KUYRUK \
            or done.get("rc") != 0 or not done.get("metrics_var"):
        raise SystemExit(f"HATA: --val-referans K4 H06a koşumu değil ({ref_d.name}: varyant {cfg.get('varyant')}, "
                         f"kuyruk {cfg.get('kuyruk')}, rc {done.get('rc')}) — beklenen {beklenen_v} s{seed}")
    ref = ko.jload(ref_m)
    dosya = KAYNAK.parent / "kshot" / f"{set_adi}_k{k}_s{seed}.json"
    sha = ko.sha256(dosya)
    if sha != ref.get("secim_sha256"):
        raise SystemExit(f"HATA (D2): seçim dosyası sha256 {sha[:12]}… ≠ K4 koşumu secim_sha256 "
                         f"{str(ref.get('secim_sha256'))[:12]}… — başlatılmadı")
    kilit = ko.test_kilidi()
    e2 = ko.butce_denetle()
    return {"set": set_adi, "k": k, "seed": seed, "ref_d": ref_d, "ref": ref, "sha": sha, "kilit": kilit, "e2": e2}


def sonrasi(D):
    out = Path(arg("--out")).resolve()
    run_dir = out.parent
    m = ko.jload(out)
    mt_yol = run_dir / "metrics_test.json"
    if not mt_yol.exists():
        raise SystemExit("HATA: rc=0 ama metrics_test.json yok (test kipi devreye girmedi)")
    mt = ko.jload(mt_yol)
    n_test = int(mt.get("n_test", -1))                    # sayım; skor anahtarı okunmaz
    bitbit = int(all(m.get(kk) == D["ref"].get(kk) for kk in VAL_ANAHTAR) and mt.get("val_bitbit") == 1)
    ek = {"k5s": ko.KART, "k5s_kip": "offe_tsat_rakip_kos_k5_test",
          "val_bitbit": bitbit, "val_referans_run": D["ref_d"].name,
          "secim_sha_K4_ayni": int(m.get("secim_sha256") == D["ref"].get("secim_sha256") == D["sha"]),
          "metrics_test_var": 1, "n_test": n_test, "n_test_beklenen_ayni": int(n_test == N_TEST[D["set"]]),
          "kilit_sha256_k5s": D["kilit"], "e2_kumulatif_sa_once": D["e2"]}
    ko.metrics_ekle(out, ek)
    print("[K5S H06a offe/tsat] " + str({kk: ek[kk] for kk in ("val_bitbit", "secim_sha_K4_ayni", "n_test_beklenen_ayni",
                                                                "val_referans_run")}), flush=True)
    if not bitbit:
        raise SystemExit("HATA (D1): val bit-bit denetimi sarmalayıcıda tutmadı — kuyruk durmalı")
    return 0


def main():
    D = on_denetim()
    spec = importlib.util.spec_from_file_location("h06a_varyant_kos_dondurulmus", KAYNAK)
    m = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = m
    spec.loader.exec_module(m)          # __name__ != "__main__" → onun main()'i burada çağrılmaz
    rc = m.main()                        # argv aynen (--k5-test --val-referans köprüye geçer)
    if rc != 0:
        return rc
    return sonrasi(D)


if __name__ == "__main__":
    sys.exit(main())
