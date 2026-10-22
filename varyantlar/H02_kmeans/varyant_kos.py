#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H02 — k-shot seçimi: rastgele → sınıf-içi k-means temsilci (kart: hipotezler/H02.md).

Ebeveynden tek fark: eğitim örnekleri. Köprü `from setfit.data import create_samples` ile örnekleyiciyi
main() içinde çağırır; bu sarmalayıcı `setfit.data.create_samples`'ı çalışma anında, seçimi önceden dondurulmuş
`kshot/<set>_k<k>_s<seed>.json` dosyasından okuyan bir fonksiyonla değiştirir (dosyalar `sec.py` ile CPU'da
üretildi; sha256'ları metrics.json'a yazılır). Gövde, SetFit eğitimi (eğitim tohumu = seed), başlık, max_len 256,
bellek politikası, değerlendirme — köprünün ebeveynle aynı yolu. scripts/rakip_kos.py DEĞİŞTİRİLMEZ.

Her çağrıda yeniden denetlenir (kart "Mekanik denetim"): seçilen id'ler create_samples(df,10·k,seed) havuzunda,
train bölmesinde, sınıf etiketi doğru, sınıf başına tam k, yinelenen yok. Ek metrics alanları: secim, secim_dosyasi,
secim_sha256, havuz_boyutu_sinif, kshot_gecerli (1/0), kshot_ayni_ebeveyn (1 = id listesi ebeveyn koşumunun
kshot_ids.json'ıyla aynı), kshot_ebeveynden_farkli_id, kshot_ebeveyn_run, kshot_ort_uzunluk_kar, secim_bos_kume_doldurma.

--secim kmeans : (varsayılan) kartın varyantı.
--secim ilk_k  : havuzun sınıf başına ilk k'sı = ebeveynin örnekleri → ebeveyni bit-bit üretmeli (aşama 1 kontrol;
                 kart "Uygulama notu": seçim argümanı verilmediğinde davranış bit-bit aynı, OffE k=8 s0 ile doğrulanır).
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
import ortak  # noqa: E402

HAVUZ_CARPAN = 10


def main():
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)  # kısaltma YOK: "--k" "--kshot-dizin"e yutulmasın
    p.add_argument("--secim", choices=["kmeans", "ilk_k"], default="kmeans")
    p.add_argument("--kshot-dizin", default=str(HERE / "kshot"))
    ozel, kalan = ortak.argv_ayir(p, sys.argv[1:])
    if ortak.kopru_arg(kalan, "--model") != ortak.M_MMPNET or ortak.kopru_arg(kalan, "--yontem") != "setfit":
        raise SystemExit(f"HATA: H02 ebeveyn gövdesiyle (SetFit + {ortak.M_MMPNET}) koşar")
    set_adi = ortak.kopru_arg(kalan, "--set")
    ortak.k4_set_denetle(set_adi)
    k, seed = int(ortak.kopru_arg(kalan, "--k")), int(ortak.kopru_arg(kalan, "--seed"))
    out = Path(ortak.kopru_arg(kalan, "--out")).resolve()
    dosya = Path(ozel.kshot_dizin) / f"{set_adi}_k{k}_s{seed}.json"
    secim_kaydi = json.loads(dosya.read_text(encoding="utf-8")) if ozel.secim == "kmeans" else None
    sha = hashlib.sha256(dosya.read_bytes()).hexdigest() if secim_kaydi else ""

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
    rk = ortak.rakip_kos_yukle()
    sys.argv = [str(ortak.WS / "scripts" / "rakip_kos.py")] + kalan
    rc = rk.main()
    if rc != 0:
        return rc
    ek = sonrasi(out, durum, set_adi, k, seed, ozel.secim, dosya, secim_kaydi, sha)
    print("[H02] " + json.dumps(ek, ensure_ascii=False), flush=True)
    return 0


def sonrasi(out, durum, set_adi, k, seed, secim, dosya, secim_kaydi, sha):
    """Koşum sonrası (rc=0): köprünün kshot_ids.json'ı seçimle aynı mı + seçim alanları metrics.json'a."""
    eb_run, eb_ids = ortak.ebeveyn_kshot_ids(set_adi, k, seed)
    kosum_ids = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    if kosum_ids != durum["ids"]:
        raise SystemExit("HATA: köprünün yazdığı kshot_ids.json seçimle aynı değil")
    ek = {"kart": "H02", "secim": secim,
          "secim_dosyasi": str(dosya.relative_to(ortak.WS)).replace("\\", "/") if secim_kaydi else "",
          "secim_sha256": sha, "havuz_boyutu_sinif": HAVUZ_CARPAN * k, "kshot_gecerli": int(durum["gecerli"]),
          "kshot_ayni_ebeveyn": int(kosum_ids == eb_ids), "kshot_ebeveynden_farkli_id": len(set(kosum_ids) - set(eb_ids)),
          "kshot_ebeveyn_run": eb_run, "kshot_ort_uzunluk_kar": round(durum["ort_uz"], 2),
          "secim_bos_kume_doldurma": int(secim_kaydi["bos_kume_doldurma"]) if secim_kaydi else 0}
    ortak.metrics_guncelle(out, ek)
    return ek


if __name__ == "__main__":
    sys.exit(main())
