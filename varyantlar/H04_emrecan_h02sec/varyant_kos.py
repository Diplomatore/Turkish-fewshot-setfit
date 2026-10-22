#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H04 — birleşim (Seçenek A): H02'nin dondurulmuş k-means seçimi + SetFit gövdesi mmpnet → emrecan (kart: hipotezler/H04.md).

Ebeveyn H02 (`H02_setfit_mmpnet_kmeans_*`); ebeveynden tek fark: gövde checkpoint'i (H01'in gövdesi, aynı pinli anlık
görüntü `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr@7e10e2fb…`). k-shot örnekleri H02 ile BİREBİR aynı: her
(set,k,seed) için `varyantlar/H02_kmeans/kshot/<set>_k<k>_s<seed>.json` SALT-OKUNUR okunur (kopyalanmaz, yeniden seçim yok).

Bu dosya tur-1'in iki donmuş sarmalayıcısının mantığını DEĞİŞTİRMEDEN birleştirir (H01/H02 dosyaları değiştirilmez,
içe de aktarılmaz — H02'ninki --model'i mmpnet'e zorluyor; kart "Uygulama notu"):
  (1) H01 yolu: --model = emrecan + --yontem setfit denetimi; rk.MODEL_SHA[GOVDE] = pin (çevrimdışı yerel anlık görüntü);
      SetFitModel.from_pretrained yalnız SARILIR (aynı nesne) → koşum sonunda gövdenin gerçek özellikleri metrics'e.
  (2) H02 yolu: setfit.data.create_samples yaması aynen — havuz create_samples(df,10·k,seed), seçim dosyadan; aynı mekanik
      denetimler (havuz içinde, train'de, sınıf başına tam k, yinelenen yok); --secim ilk_k kontrol yolu.
  (3) H04'e özgü: EĞİTİMDEN ÖNCE seçim dosyasının sha256'sı aynı (set,k,seed)'deki H02 koşumunun `secim_sha256`'sıyla
      karşılaştırılır — farklıysa koşum BAŞLAMAZ (rc≠0; kartın mekanik ön koşulu, GPU boşa harcanmaz). Koşum sonrası
      kshot_ids.json H02 koşumununkiyle (sıra dahil) karşılaştırılır → kshot_ayni_H02; kök baseline'a göre kshot_ayni_ebeveyn.

--secim kmeans : (varsayılan) kartın varyantı.
--secim ilk_k  : havuzun sınıf başına ilk k'sı = create_samples(df,k,seed) = H01'in örnekleri → H01 koşumunu bit-bit
                 üretmeli (aşama-1 kontrol satırı kontrol_H04_ilkk_offe_k8 → 20261001-181515_H01_setfit_emrecan_offe_k8_s0).

Ek metrics alanları: kart, secim, secim_dosyasi, secim_sha256, havuz_boyutu_sinif, kshot_gecerli, kshot_ayni_ebeveyn,
kshot_ebeveynden_farkli_id, kshot_ebeveyn_run, kshot_ort_uzunluk_kar, secim_bos_kume_doldurma, n_train_tutarli;
kmeans: h02_run, h02_secim_sha256, secim_sha_H02_ayni, kshot_ayni_H02, kshot_H02den_farkli_id, metrik_ayni_H02;
ilk_k: h01_run, kshot_ayni_H01, metrik_ayni_H01; H01'in govde_* alanları.

Kullanım (kuyruk satırı; H01 satırıyla aynı köprü argümanları, betik yolu + --secim farklı):
  env/.venv/Scripts/python.exe varyantlar/H04_emrecan_h02sec/varyant_kos.py --secim kmeans --yontem setfit \
      --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set tsatweets --k 2 --max-len 256 \
      --seed 0 --out {RUN_DIR}/metrics.json
"""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
import ortak  # noqa: E402  (HF ortamı setfit içe aktarılmadan ÖNCE)
import varyant_kosum as vkos  # noqa: E402

GOVDE = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
GOVDE_SHA = "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"   # H01 ile aynı pin (kart H04 "Değişen tek şey")
HAVUZ_CARPAN = 10                                         # H02 ile aynı
KSHOT_DIZIN = HERE.parent / "H02_kmeans" / "kshot"        # SALT-OKUNUR
H02_KALIP = "H02_setfit_mmpnet_kmeans_{kisa}_k{k}"
H01_KALIP = "H01_setfit_emrecan_{kisa}_k{k}"


def parser():
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)  # kısaltma YOK: "--k" "--kshot-dizin"e yutulmasın
    p.add_argument("--secim", choices=["kmeans", "ilk_k"], default="kmeans")
    p.add_argument("--kshot-dizin", default=str(KSHOT_DIZIN))
    return p


def main():
    ozel, kalan = ortak.argv_ayir(parser(), sys.argv[1:])
    if ortak.kopru_arg(kalan, "--model") != GOVDE:
        raise SystemExit(f"HATA: H04 gövdesi {GOVDE} olmalı")
    if ortak.kopru_arg(kalan, "--yontem") != "setfit":
        raise SystemExit("HATA: H04 yalnız SetFit")
    set_adi = ortak.kopru_arg(kalan, "--set")
    ortak.k4_set_denetle(set_adi)
    kisa = ortak.SET_KISA[set_adi]
    k, seed = int(ortak.kopru_arg(kalan, "--k")), int(ortak.kopru_arg(kalan, "--seed"))
    out = Path(ortak.kopru_arg(kalan, "--out")).resolve()

    # ── seçim dosyası + referans koşum (EĞİTİMDEN ÖNCE) ──
    dosya = Path(ozel.kshot_dizin) / f"{set_adi}_k{k}_s{seed}.json"
    ref = {}
    if ozel.secim == "kmeans":
        ham = dosya.read_bytes()                         # salt-okunur; sha ve içerik AYNI baytlardan
        sha = hashlib.sha256(ham).hexdigest()
        secim_kaydi = json.loads(ham.decode("utf-8"))
        h02 = vkos.kosum_bul(H02_KALIP.format(kisa=kisa, k=k), seed)
        h02_sha = vkos.metrics(h02).get("secim_sha256", "")
        if sha != h02_sha:
            raise SystemExit(f"HATA: seçim dosyası sha256 {sha[:12]}… ≠ H02 koşumu {h02.name} secim_sha256 {str(h02_sha)[:12]}… "
                             "(kart mekanik ön koşulu: örnekler H02 ile birebir) — koşum başlatılmadı")
        ref = {"tur": "H02", "run": h02, "sha": h02_sha}
    else:
        secim_kaydi, sha = None, ""
        ref = {"tur": "H01", "run": vkos.kosum_bul(H01_KALIP.format(kisa=kisa, k=k), seed)}

    durum = create_samples_yamala(set_adi, k, seed, secim_kaydi)        # H02 yolu (aynen)
    rk = ortak.rakip_kos_yukle()
    rk.MODEL_SHA[GOVDE] = GOVDE_SHA                                      # H01 yolu (aynen)
    yak = model_yakalayici_kur()
    sys.argv = [str(ortak.WS / "scripts" / "rakip_kos.py")] + kalan
    rc = rk.main()
    if rc != 0:
        return rc
    ek = sonrasi(out, durum, set_adi, k, seed, ozel.secim, dosya, secim_kaydi, sha, ref, yak["model"])
    print("[H04] " + json.dumps(ek, ensure_ascii=False), flush=True)
    return 0


def create_samples_yamala(set_adi, k, seed, secim_kaydi):
    """varyantlar/H02_kmeans/varyant_kos.py'deki seçicinin AYNISI (satır satır); yalnız fonksiyona alındı."""
    import pandas as pd
    import setfit.data as sd
    asil = getattr(sd, "_asil_create_samples", sd.create_samples)   # aynı süreçte ikinci yamada zincirlenmesin
    sd._asil_create_samples = asil
    durum = {}

    def secici(df, sample_size, seed_):
        if sample_size != k or seed_ != seed:
            raise SystemExit(f"HATA: beklenmeyen create_samples çağrısı ({sample_size}, {seed_})")
        havuz = asil(df, HAVUZ_CARPAN * k, seed)
        siniflar = list(df["label"].unique())
        if secim_kaydi is not None:
            if [int(c) for c in siniflar] != secim_kaydi["sinif_sirasi"] or secim_kaydi["k"] != k:
                raise SystemExit("HATA: seçim dosyası bu (set,k) ile uyuşmuyor")
            hedef = {str(int(c)): set(secim_kaydi["ids_sinif"][str(int(c))]) for c in siniflar}
        else:
            hedef = {str(int(c)): set(havuz[havuz.label == c]["id"].iloc[:k]) for c in siniflar}
        parcalar = []
        for c in siniflar:
            hv = havuz[havuz.label == c]
            parcalar.append(hv[hv["id"].isin(hedef[str(int(c))])])   # havuz (= ebeveyn örnekleyicisi) sırası korunur
        sec = pd.concat(parcalar)
        ids = list(sec["id"])
        tr_ids = set(df["id"])
        gecerli = (len(ids) == len(set(ids)) == k * len(siniflar)
                   and all((sec["label"] == c).sum() == k for c in siniflar)
                   and set(ids) <= set(havuz["id"]) and set(ids) <= tr_ids)
        if not gecerli:
            raise SystemExit(f"HATA: seçim mekanik denetimi geçmedi ({set_adi} k={k} s={seed})")
        durum.update(ids=ids, n_sinif=len(siniflar), gecerli=gecerli,
                     ort_uz=float(sec["text"].str.len().mean()))
        return sec

    sd.create_samples = secici
    return durum


def model_yakalayici_kur():
    """varyantlar/H01_setfit_emrecan/varyant_kos.py ile AYNI: from_pretrained'i SARAR (aynı nesneyi döndürür)."""
    import setfit
    asil = setfit.SetFitModel.from_pretrained
    yak = {}

    def sarili(*a, **k):
        m = asil(*a, **k)
        yak["model"] = m
        return m

    setfit.SetFitModel.from_pretrained = staticmethod(sarili)
    return yak


def govde_ozellikleri(model):
    """H01 ile AYNI alanlar (yüklenen modülden okunur, argüman yankısı değil)."""
    body = model.model_body
    tr = body[0]
    am = tr.auto_model
    pool = body[1].get_config_dict() if len(body) > 1 else {}
    return {"govde_max_seq_length": int(body.max_seq_length), "govde_mimari": type(am).__name__,
            "govde_tokenizer": type(tr.tokenizer).__name__, "govde_sozluk": int(am.get_input_embeddings().weight.shape[0]),
            "govde_havuzlama": pool.get("pooling_mode", "?"), "govde_modul_sayisi": len(body),
            "govde_gomme_donuk": int(not am.get_input_embeddings().weight.requires_grad),
            "govde_grad_ckpt": int(bool(getattr(am, "is_gradient_checkpointing", False)))}


def sonrasi(out, durum, set_adi, k, seed, secim, dosya, secim_kaydi, sha, ref, model):
    """Koşum sonrası (rc=0): köprünün kshot_ids.json'ı seçimle aynı mı; referans (H02 / H01) karşılaştırması; metrics'e ek."""
    kosum_ids = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    if kosum_ids != durum["ids"]:
        raise SystemExit("HATA: köprünün yazdığı kshot_ids.json seçimle aynı değil")
    eb_run, eb_ids = ortak.ebeveyn_kshot_ids(set_adi, k, seed)            # kök baseline (rastgele örnekler)
    m = json.loads(out.read_text(encoding="utf-8"))
    ek = {"kart": "H04", "secim": secim,
          "secim_dosyasi": os.path.relpath(dosya.resolve(), ortak.WS).replace("\\", "/") if secim_kaydi else "",
          "secim_sha256": sha, "havuz_boyutu_sinif": HAVUZ_CARPAN * k, "kshot_gecerli": int(durum["gecerli"]),
          "kshot_ayni_ebeveyn": int(kosum_ids == eb_ids), "kshot_ebeveynden_farkli_id": len(set(kosum_ids) - set(eb_ids)),
          "kshot_ebeveyn_run": eb_run, "kshot_ort_uzunluk_kar": round(durum["ort_uz"], 2),
          "secim_bos_kume_doldurma": int(secim_kaydi["bos_kume_doldurma"]) if secim_kaydi else 0,
          "n_train_tutarli": int(int(m.get("n_train", -1)) == k * durum["n_sinif"] == len(kosum_ids))}
    r = ref["run"]
    r_ids, r_m = vkos.kshot_ids(r), vkos.metrics(r)
    ayni_metrik = int(r_m.get("valfs_macro_f1") == m.get("valfs_macro_f1") and r_m.get("val_macro_f1") == m.get("val_macro_f1"))
    if ref["tur"] == "H02":
        ek.update({"h02_run": r.name, "h02_secim_sha256": ref["sha"], "secim_sha_H02_ayni": int(sha == ref["sha"]),
                   "kshot_ayni_H02": int(kosum_ids == r_ids), "kshot_H02den_farkli_id": len(set(kosum_ids) - set(r_ids)),
                   "metrik_ayni_H02": ayni_metrik})
    else:
        ek.update({"h01_run": r.name, "kshot_ayni_H01": int(kosum_ids == r_ids), "metrik_ayni_H01": ayni_metrik})
    ek.update(govde_ozellikleri(model))
    ortak.metrics_guncelle(out, ek)
    return ek


if __name__ == "__main__":
    sys.exit(main())
