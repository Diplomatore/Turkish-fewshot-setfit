#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H05a — [Dal-T] SetFit gövdesi emrecan → intfloat/multilingual-e5-base@d1287505 (+ checkpoint sözleşmesi: XLM-R tokenizer,
Transformer → mean Pooling → Normalize, "query: " öneki); H02'nin dondurulmuş seçimi korunur (kart: hipotezler/H05a.md).

Ebeveyn H04 (`H04_setfit_emrecan_h02sec_*`). Ebeveynden tek fark: gövde checkpoint'i ve onun belgelenmiş girdi/çıktı sözleşmesi.
k-shot örnekleri H04 ile (= H02 ile) BİREBİR aynı: `varyantlar/H02_kmeans/kshot/<set>_k<k>_s<seed>.json` SALT-OKUNUR.
H04 sarmalayıcısının TÜREVİDİR; H01–H04 dosyaları değiştirilmez/içe aktarılmaz (ortak parçalar `_ortak/t3_ortak.py`'de kopya).

Zincir (sırası H04 ile aynı):
  (1) EĞİTİMDEN ÖNCE seçim dosyasının sha256'sı = aynı (set,k,seed)'deki H02 koşumunun `secim_sha256`'sı; değilse BAŞLAMAZ.
  (2) H02 `create_samples` yaması (t3_ortak.secim_yamala = H04 kopyası).
  (3) rk.MODEL_SHA[gövde] = pin → köprü pinli YEREL anlık görüntüyü çözer (çevrimdışı; e5 önceden indirildi).
  (4) Önek: `rk.oku_jsonl` sarılır (H03 deseni) — train / val / val_fewshot metnine `onek_uygula` (saf, etiketsiz). --onek
      varsayılanı "" → metin bit-bit aynı. preds_val.jsonl `uzunluk_kar` koşum sonunda ÖZGÜN uzunluğa döndürülür (+ uzunluk_kar_girdi).
  (5) Gözlemciler (yalnız kayıt): from_pretrained (model), setfit.Trainer train_dataset["text"], predict_proba girdileri →
      `onek_uygulandi` modele GERÇEKTEN giden metinlerden hesaplanır.
Koşum sonrası (rc=0) metrics.json ek alanları: kart, govde, govde_pin, onek, onek_uygulandi (+ onek_n_*), secim, secim_dosyasi,
secim_sha256, havuz_boyutu_sinif, kshot_gecerli, kshot_ayni_ebeveyn (kök), kshot_ebeveynden_farkli_id, kshot_ebeveyn_run,
kshot_ort_uzunluk_kar (özgün metin), secim_bos_kume_doldurma, n_train_tutarli, h02_run, h02_secim_sha256, secim_sha_H02_ayni,
kshot_ayni_H02, kshot_H02den_farkli_id, h04_run, kshot_ayni_H04, govde_* (govde_moduller, govde_normalize dahil);
varyant kipinde plasebo_metrik_ayni_H04 (tanı alanı), kontrol kipinde metrik_ayni_H04 (beklenen 1).

--govde e5      : (varsayılan) kartın varyantı; kuyrukta --onek "query: " ile.
--govde emrecan : KONTROL (kart "Aşama-1 kontrol satırı": --govde emrecan --onek "", OffE k=8 s0 → H04'ün aynı hücresini bit-bit).

Kullanım (kuyruk satırı):
  env/.venv/Scripts/python.exe varyantlar/H05a_e5_h02sec/varyant_kos.py --govde e5 --onek "query: " --yontem setfit \
      --model intfloat/multilingual-e5-base --set tsatweets --k 2 --max-len 256 --seed 0 --out {RUN_DIR}/metrics.json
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

KART = "H05a"
GOVDELER = {"e5": ("intfloat/multilingual-e5-base", "d128750597153bb5987e10b1c3493a34e5a4502a"),
            "emrecan": ("emrecan/bert-base-turkish-cased-mean-nli-stsb-tr", "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe")}
VARYANT_GOVDE = "e5"
HAVUZ_CARPAN = 10                                         # H02 ile aynı
KSHOT_DIZIN = HERE.parent / "H02_kmeans" / "kshot"        # SALT-OKUNUR
H02_KALIP = "H02_setfit_mmpnet_kmeans_{kisa}_k{k}"
EBEVEYN = "H04"
EBEVEYN_KALIP = "H04_setfit_emrecan_h02sec_{kisa}_k{k}"


def parser():
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)  # kısaltma YOK: "--k" başka bayrağa yutulmasın
    p.add_argument("--govde", choices=sorted(GOVDELER), default=VARYANT_GOVDE)
    p.add_argument("--onek", default="")
    return p


def main():
    t3.stdout_utf8()
    ozel, kalan = ortak.argv_ayir(parser(), sys.argv[1:])
    model_id, pin = GOVDELER[ozel.govde]
    if ortak.kopru_arg(kalan, "--model") != model_id:
        raise SystemExit(f"HATA: --govde {ozel.govde} için köprü --model {model_id} olmalı")
    if ortak.kopru_arg(kalan, "--yontem") != "setfit":
        raise SystemExit(f"HATA: {KART} yalnız SetFit")
    set_adi = ortak.kopru_arg(kalan, "--set")
    ortak.k4_set_denetle(set_adi)
    kisa = ortak.SET_KISA[set_adi]
    k, seed = int(ortak.kopru_arg(kalan, "--k")), int(ortak.kopru_arg(kalan, "--seed"))
    out = Path(ortak.kopru_arg(kalan, "--out")).resolve()

    # ── seçim dosyası + H02 referansı (EĞİTİMDEN ÖNCE) ──
    dosya = KSHOT_DIZIN / f"{set_adi}_k{k}_s{seed}.json"
    sha, secim_kaydi = t3.secim_dosyasi_oku(dosya)
    h02 = vkos.kosum_bul(H02_KALIP.format(kisa=kisa, k=k), seed)
    h02_sha = vkos.metrics(h02).get("secim_sha256", "")
    if sha != h02_sha:
        raise SystemExit(f"HATA: seçim dosyası sha256 {sha[:12]}… ≠ H02 koşumu {h02.name} secim_sha256 {str(h02_sha)[:12]}… "
                         "(kart mekanik ön koşulu: örnekler H02 ile birebir) — koşum başlatılmadı")

    durum = t3.secim_yamala(set_adi, k, seed, secim_kaydi, HAVUZ_CARPAN)
    rk = ortak.rakip_kos_yukle()
    rk.MODEL_SHA[model_id] = pin
    metin_kaydi = t3.onek_okuyucu_kur(rk, set_adi, ozel.onek)
    yak = t3.gozlemci_kur()
    sys.argv = [str(ortak.WS / "scripts" / "rakip_kos.py")] + kalan
    rc = rk.main()
    if rc != 0:
        return rc
    ek = sonrasi(out, durum, set_adi, kisa, k, seed, ozel, dosya, sha, h02, h02_sha, yak, metin_kaydi, pin)
    print(f"[{KART}] " + json.dumps(ek, ensure_ascii=False), flush=True)
    return 0


def sonrasi(out, durum, set_adi, kisa, k, seed, ozel, dosya, sha, h02, h02_sha, yak, metin_kaydi, pin):
    run_dir = out.parent
    kosum_ids = json.loads((run_dir / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    if kosum_ids != durum["ids"]:
        raise SystemExit("HATA: köprünün yazdığı kshot_ids.json seçimle aynı değil")
    n_pred = sum(1 for l in (run_dir / "preds_val.jsonl").read_text(encoding="utf-8").splitlines() if l.strip())
    t3.preds_uzunluk_ham(run_dir, metin_kaydi, ozel.onek)
    eb_run, eb_ids = ortak.ebeveyn_kshot_ids(set_adi, k, seed)            # kök baseline (rastgele örnekler)
    m = json.loads(out.read_text(encoding="utf-8"))
    kontrol = ozel.govde != VARYANT_GOVDE
    ek = {"kart": KART, "govde": ozel.govde, "govde_pin": pin, "secim": "kmeans_h02",
          "secim_dosyasi": os.path.relpath(dosya.resolve(), ortak.WS).replace("\\", "/"),
          "secim_sha256": sha, "havuz_boyutu_sinif": HAVUZ_CARPAN * k, "kshot_gecerli": int(durum["gecerli"]),
          "kshot_ayni_ebeveyn": int(kosum_ids == eb_ids), "kshot_ebeveynden_farkli_id": len(set(kosum_ids) - set(eb_ids)),
          "kshot_ebeveyn_run": eb_run, "kshot_ort_uzunluk_kar": round(t3.ham_ort_uzunluk(set_adi, kosum_ids), 2),
          "secim_bos_kume_doldurma": int(json.loads(dosya.read_text(encoding="utf-8"))["bos_kume_doldurma"]),
          "n_train_tutarli": int(int(m.get("n_train", -1)) == k * durum["n_sinif"] == len(kosum_ids))}
    ek.update(t3.onek_ozeti(yak, ozel.onek, len(kosum_ids), n_pred))
    a2, f2 = t3.kshot_karsilastir(kosum_ids, h02)
    ek.update({"h02_run": h02.name, "h02_secim_sha256": h02_sha, "secim_sha_H02_ayni": int(sha == h02_sha),
               "kshot_ayni_H02": a2, "kshot_H02den_farkli_id": f2})
    eb = vkos.kosum_bul(EBEVEYN_KALIP.format(kisa=kisa, k=k), seed)
    a4, _ = t3.kshot_karsilastir(kosum_ids, eb)
    ek.update({"h04_run": eb.name, "kshot_ayni_H04": a4,
               ("metrik_ayni_H04" if kontrol else "plasebo_metrik_ayni_H04"): t3.metrik_ayni(m, eb)})
    ek.update(t3.govde_ozellikleri(yak["model"]))
    ortak.metrics_guncelle(out, ek)
    return ek


if __name__ == "__main__":
    sys.exit(main())
