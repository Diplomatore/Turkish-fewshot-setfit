#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
K5 TTC val doğrulaması — aday (b) H06a (`H06a_setfit_emrecan_emsec`): k-means seçimi emrecan@7e10e2fb uzayında + gövde emrecan@7e10e2fb.
konu.md ÖN-KAYIT madde 3: TTC `val` (= val_fewshot, 340) üzerinde k∈{2,4,8,16,32} × 5 seed, BİR KEZ; karşılaştırma baseline_setfit_mmpnet_ttc_k*.

`varyantlar/H06a_emrecan_emsec/varyant_kos.py`'nin TÜREVİDİR (H06a dosyası değiştirilmez/içe aktarılmaz; ortak parçalar yine
`_ortak/t3_ortak.py`'den salt-okunur içe aktarılır — H06a ile aynı modül). Konfigürasyon H06a ile BİREBİR: gövde pini, köprü argümanları
(num_iterations 20, gövde lr 2e-5, batch 16, max_len 256, LR başlık, donuk sözcük gömmesi, grad ckpt — `scripts/rakip_kos.py` varsayılanı),
seçici yaması (`t3.secim_yamala`, HAVUZ_CARPAN 10), gözlemci (`t3.gozlemci_kur`), seed kullanımı.
H06a'dan farklar YALNIZ şunlar (konfigürasyon değil, set ve mekanik denetim):
  (1) set: yalnız `ttc3600` kabul edilir (H06a yalnız offe/tsat kabul ediyordu; K4 ön-kayıt madde 2).
  (2) seçim dosyaları: bu klasörün `kshot/ttc3600_k<k>_s<seed>.json` (sec_ttc.py: sec_emrecan.py'nin AYNI fonksiyonları, TTC train).
      Eğitimden önce: dosya sha256 = `kshot/_ozet.json` kaydı ve gömme alanı emrecan@7e10e2fb (H06a ile aynı denetim).
  (3) referans koşum: kök baseline `baseline_setfit_mmpnet_ttc_k<k>` (aynı seed) — EĞİTİMDEN ÖNCE bulunur (yoksa koşum başlamaz).
      H06a'daki H02/H04 koşum karşılaştırmaları TTC'de yok (o koşumlar TTC'de koşulmadı).
  (4) kontrol kipi `--secim ilk_k`: H06a'da `--kshot-dizin H02 kshot` → H04 hücresi; TTC'de H04 koşumu olmadığından kontrol kipi gövde mmpnet +
      ilk k (= create_samples(df,k,seed)) ile koşar ve kök baseline'ın aynı hücresini bit-bit üretmelidir (metrik_ayni_EB = 1).
  (5) test kilidi koruması: köprünün okuyucusu sarılır; `test.jsonl` okunmaya kalkılırsa koşum düşer (köprü TTC'de testi zaten okumaz).

Ek metrics alanları: kart, k5, secim, secim_dosyasi, secim_sha256, secim_sha_ozet_ayni, secim_gomme, secim_gomme_emrecan, havuz_boyutu_sinif,
kshot_gecerli, kshot_ayni_ebeveyn, kshot_ebeveynden_farkli_id, kshot_ebeveyn_run, kshot_ort_uzunluk_kar, secim_bos_kume_doldurma,
n_train_tutarli, eb_run; varyant kipinde plasebo_metrik_ayni_EB (tanı); kontrol kipinde metrik_ayni_EB, kshot_ayni_EB; govde_* (t3).

Kullanım (kuyruk satırı; H06a satırından yalnız betik yolu ve --set farklı):
  env/.venv/Scripts/python.exe varyantlar/K5_H06a_ttc/varyant_kos.py --yontem setfit \
      --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set ttc3600 --k 2 --max-len 256 --seed 0 --out {RUN_DIR}/metrics.json
"""
import argparse
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
import ortak  # noqa: E402  (HF ortamı setfit içe aktarılmadan ÖNCE)
import t3_ortak as t3  # noqa: E402
import varyant_kosum as vkos  # noqa: E402

KART = "H06a"
GOVDE = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
GOVDE_SHA = "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"   # H06a ile aynı pin
HAVUZ_CARPAN = 10
KSHOT_DIZIN = HERE / "kshot"
K5_SET = "ttc3600"
EB_KALIP = "baseline_setfit_mmpnet_ttc_k{k}"


def parser():
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)  # kısaltma YOK: "--k" "--kshot-dizin"e yutulmasın
    p.add_argument("--secim", choices=["kmeans", "ilk_k"], default="kmeans")
    p.add_argument("--kshot-dizin", default=str(KSHOT_DIZIN))
    return p


def secim_gomme_adi(kayit):
    """H06a ile AYNI."""
    g = kayit.get("gomme", {})
    ad = "emrecan" if g.get("govde") == GOVDE else ("mmpnet" if "mpnet" in str(g.get("govde")) else str(g.get("govde")))
    return f"{ad}@{str(g.get('sha', ''))[:8]}"


def k5_set_denetle(set_adi):
    if set_adi != K5_SET:
        raise SystemExit(f"HATA: K5 TTC sarmalayıcısı yalnız '{K5_SET}' kabul eder (verilen '{set_adi}')")


def test_kilidi_kur(rk):
    """Köprünün jsonl okuyucusunu sarar: test.jsonl okunmaya kalkılırsa koşum düşer (değer değiştirmez)."""
    asil = rk.oku_jsonl

    def sarili(yol):
        if Path(yol).name == "test.jsonl":
            raise SystemExit("HATA: test bölmesi okunamaz (K5 TTC val doğrulaması; test kilidi)")
        return asil(yol)

    rk.oku_jsonl = sarili


def main():
    t3.stdout_utf8()
    ozel, kalan = ortak.argv_ayir(parser(), sys.argv[1:])
    model = ortak.kopru_arg(kalan, "--model")
    if ozel.secim == "kmeans" and model != GOVDE:
        raise SystemExit(f"HATA: {KART} gövdesi {GOVDE} olmalı")
    if ozel.secim == "ilk_k" and model != ortak.M_MMPNET:
        raise SystemExit(f"HATA: kontrol kipi (ilk_k) kök baseline gövdesiyle ({ortak.M_MMPNET}) koşar")
    if ortak.kopru_arg(kalan, "--yontem") != "setfit":
        raise SystemExit(f"HATA: {KART} yalnız SetFit")
    set_adi = ortak.kopru_arg(kalan, "--set")
    k5_set_denetle(set_adi)
    k, seed = int(ortak.kopru_arg(kalan, "--k")), int(ortak.kopru_arg(kalan, "--seed"))
    out = Path(ortak.kopru_arg(kalan, "--out")).resolve()

    # ── seçim dosyası (EĞİTİMDEN ÖNCE) ──
    dizin = Path(ozel.kshot_dizin)
    if not dizin.is_absolute():
        dizin = ortak.WS / dizin
    dosya = dizin / f"{set_adi}_k{k}_s{seed}.json"
    if ozel.secim == "kmeans":
        sha, secim_kaydi = t3.secim_dosyasi_oku(dosya)
        ozet = {r.get("dosya"): r.get("sha256") for r in json.loads((dizin / "_ozet.json").read_text(encoding="utf-8"))}
        if ozet.get(dosya.name) != sha:
            raise SystemExit(f"HATA: seçim dosyası sha256 {sha[:12]}… ≠ _ozet.json kaydı {str(ozet.get(dosya.name))[:12]}… — başlatılmadı")
        if secim_kaydi.get("gomme", {}).get("govde") != GOVDE or secim_kaydi.get("gomme", {}).get("sha") != GOVDE_SHA:
            raise SystemExit("HATA: seçim dosyasının gömme kaynağı emrecan@7e10e2fb değil — başlatılmadı")
        if secim_kaydi.get("set") != set_adi or secim_kaydi.get("k") != k or secim_kaydi.get("seed") != seed:
            raise SystemExit("HATA: seçim dosyasının (set,k,seed) alanı uyuşmuyor — başlatılmadı")
    else:
        sha, secim_kaydi = "", None
    eb = vkos.kosum_bul(EB_KALIP.format(k=k), seed)                     # kök baseline (aynı k, seed) — yoksa başlamaz

    durum = t3.secim_yamala(set_adi, k, seed, secim_kaydi, HAVUZ_CARPAN)
    rk = ortak.rakip_kos_yukle()
    rk.MODEL_SHA[GOVDE] = GOVDE_SHA
    test_kilidi_kur(rk)
    yak = t3.gozlemci_kur()
    sys.argv = [str(ortak.WS / "scripts" / "rakip_kos.py")] + kalan
    rc = rk.main()
    if rc != 0:
        return rc
    ek = sonrasi(out, durum, set_adi, k, seed, ozel.secim, dosya, secim_kaydi, sha, eb, yak)
    print(f"[K5 {KART}] " + json.dumps(ek, ensure_ascii=False), flush=True)
    return 0


def sonrasi(out, durum, set_adi, k, seed, secim, dosya, secim_kaydi, sha, eb, yak):
    kosum_ids = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    if kosum_ids != durum["ids"]:
        raise SystemExit("HATA: köprünün yazdığı kshot_ids.json seçimle aynı değil")
    eb_ids = vkos.kshot_ids(eb)
    m = json.loads(out.read_text(encoding="utf-8"))
    sg = secim_gomme_adi(secim_kaydi) if secim_kaydi else ""
    ek = {"kart": KART, "k5": "ttc_val_dogrulama", "secim": "kmeans_emrecan" if secim == "kmeans" else "kontrol_ilk_k",
          "secim_dosyasi": os.path.relpath(dosya.resolve(), ortak.WS).replace("\\", "/") if secim_kaydi else "",
          "secim_sha256": sha, "secim_sha_ozet_ayni": int(bool(secim_kaydi)),
          "secim_gomme": sg, "secim_gomme_emrecan": int(sg == f"emrecan@{GOVDE_SHA[:8]}"),
          "havuz_boyutu_sinif": HAVUZ_CARPAN * k, "kshot_gecerli": int(durum["gecerli"]),
          "kshot_ayni_ebeveyn": int(kosum_ids == eb_ids), "kshot_ebeveynden_farkli_id": len(set(kosum_ids) - set(eb_ids)),
          "kshot_ebeveyn_run": eb.name, "kshot_ort_uzunluk_kar": round(t3.ham_ort_uzunluk(set_adi, kosum_ids), 2),
          "secim_bos_kume_doldurma": int((secim_kaydi or {}).get("bos_kume_doldurma", 0)),
          "n_train_tutarli": int(int(m.get("n_train", -1)) == k * durum["n_sinif"] == len(kosum_ids)),
          "eb_run": eb.name}
    ayni = t3.metrik_ayni(m, eb)
    if secim == "kmeans":
        ek["plasebo_metrik_ayni_EB"] = ayni
    else:
        ek.update({"metrik_ayni_EB": ayni, "kshot_ayni_EB": int(kosum_ids == eb_ids)})
    ek.update(t3.govde_ozellikleri(yak["model"]))
    ortak.metrics_guncelle(out, ek)
    return ek


if __name__ == "__main__":
    sys.exit(main())
