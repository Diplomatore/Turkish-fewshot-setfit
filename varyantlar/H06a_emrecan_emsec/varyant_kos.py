#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H06a — [Dal-T] k-means seçiminin gömme uzayı mmpnet → emrecan (tek-model sistem; kart: hipotezler/H06a.md).

Ebeveyn H04 (`H04_setfit_emrecan_h02sec_*`: gövde emrecan + H02'nin mmpnet-uzayı seçim dosyaları). Ebeveynden tek fark: k-shot
seçim dosyaları — aynı havuz, aynı KMeans, aynı merkez-en-yakın kuralı, ama emrecan@7e10e2fb ön-eğitimli gömmelerinde
(`sec_emrecan.py` ile CPU'da önceden üretildi: `kshot/<set>_k<k>_s<seed>.json`, sha'lar `kshot/_ozet.json`).
Gövde (emrecan, pin @7e10e2fb), SetFit eğitimi, başlık, max_len 256, bellek politikası, değerlendirme — H04 ile aynı.
H04 sarmalayıcısının TÜREVİDİR (H04 değiştirilmez/içe aktarılmaz; ortak parçalar `_ortak/t3_ortak.py`'de kopya).

EĞİTİMDEN ÖNCE (kart mekanik ön koşulu; ihlalde koşum BAŞLAMAZ):
  --kshot-dizin bu klasörün kshot/'u (varsayılan): dosya sha256'sı `_ozet.json`'daki kayıtla aynı; dosyanın gömme alanı emrecan@7e10e2fb.
  --kshot-dizin varyantlar/H02_kmeans/kshot (KONTROL): dosya sha256'sı = aynı (set,k,seed)'deki H02 koşumunun secim_sha256'sı
                → H04'ün aynı hücresini bit-bit üretmeli (kart "Aşama-1 kontrol satırı", OffE k=8 s0).
Koşum sonrası ek alanlar: kart, secim, secim_dosyasi, secim_sha256, secim_gomme ("emrecan@7e10e2fb" / "mmpnet@4328cf26"),
secim_gomme_emrecan (1/0), havuz_boyutu_sinif, kshot_gecerli, kshot_ayni_ebeveyn (kök), kshot_ebeveynden_farkli_id,
kshot_ebeveyn_run, kshot_ort_uzunluk_kar, secim_bos_kume_doldurma, n_train_tutarli, h02_run, kshot_ayni_H02,
kshot_H02den_farkli_id, h04_run, kshot_ayni_H04, govde_*; varyant kipinde plasebo_metrik_ayni_H04 (tanı), kontrol kipinde
metrik_ayni_H04 (beklenen 1).

Kullanım (kuyruk satırı; H04 satırıyla aynı köprü argümanları, betik yolu farklı):
  env/.venv/Scripts/python.exe varyantlar/H06a_emrecan_emsec/varyant_kos.py --yontem setfit \
      --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set tsatweets --k 2 --max-len 256 --seed 0 --out {RUN_DIR}/metrics.json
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
GOVDE_SHA = "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"   # H01/H04 ile aynı pin
HAVUZ_CARPAN = 10
KSHOT_DIZIN = HERE / "kshot"
H02_KSHOT = HERE.parent / "H02_kmeans" / "kshot"         # yalnız KONTROL kipinde (salt-okunur)
H02_KALIP = "H02_setfit_mmpnet_kmeans_{kisa}_k{k}"
EBEVEYN_KALIP = "H04_setfit_emrecan_h02sec_{kisa}_k{k}"


def parser():
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)  # kısaltma YOK: "--k" "--kshot-dizin"e yutulmasın
    p.add_argument("--kshot-dizin", default=str(KSHOT_DIZIN))
    return p


def secim_gomme_adi(kayit):
    g = kayit.get("gomme", {})
    ad = "emrecan" if g.get("govde") == GOVDE else ("mmpnet" if "mpnet" in str(g.get("govde")) else str(g.get("govde")))
    return f"{ad}@{str(g.get('sha', ''))[:8]}"


def main():
    t3.stdout_utf8()
    ozel, kalan = ortak.argv_ayir(parser(), sys.argv[1:])
    if ortak.kopru_arg(kalan, "--model") != GOVDE:
        raise SystemExit(f"HATA: {KART} gövdesi {GOVDE} olmalı")
    if ortak.kopru_arg(kalan, "--yontem") != "setfit":
        raise SystemExit(f"HATA: {KART} yalnız SetFit")
    set_adi = ortak.kopru_arg(kalan, "--set")
    ortak.k4_set_denetle(set_adi)
    kisa = ortak.SET_KISA[set_adi]
    k, seed = int(ortak.kopru_arg(kalan, "--k")), int(ortak.kopru_arg(kalan, "--seed"))
    out = Path(ortak.kopru_arg(kalan, "--out")).resolve()

    # ── seçim dosyası (EĞİTİMDEN ÖNCE) ──
    dizin = Path(ozel.kshot_dizin)
    if not dizin.is_absolute():
        dizin = ortak.WS / dizin
    dosya = dizin / f"{set_adi}_k{k}_s{seed}.json"
    sha, secim_kaydi = t3.secim_dosyasi_oku(dosya)
    h02 = vkos.kosum_bul(H02_KALIP.format(kisa=kisa, k=k), seed)
    kontrol = dizin.resolve() == H02_KSHOT.resolve()
    if kontrol:
        h02_sha = vkos.metrics(h02).get("secim_sha256", "")
        if sha != h02_sha:
            raise SystemExit(f"HATA: (kontrol) seçim dosyası sha256 {sha[:12]}… ≠ H02 koşumu {h02.name} secim_sha256 — başlatılmadı")
    else:
        ozet = {r["dosya"]: r["sha256"] for r in json.loads((dizin / "_ozet.json").read_text(encoding="utf-8"))}
        if ozet.get(dosya.name) != sha:
            raise SystemExit(f"HATA: seçim dosyası sha256 {sha[:12]}… ≠ _ozet.json kaydı {str(ozet.get(dosya.name))[:12]}… — başlatılmadı")
        if secim_kaydi.get("gomme", {}).get("govde") != GOVDE or secim_kaydi.get("gomme", {}).get("sha") != GOVDE_SHA:
            raise SystemExit("HATA: seçim dosyasının gömme kaynağı emrecan@7e10e2fb değil — başlatılmadı")

    durum = t3.secim_yamala(set_adi, k, seed, secim_kaydi, HAVUZ_CARPAN)
    rk = ortak.rakip_kos_yukle()
    rk.MODEL_SHA[GOVDE] = GOVDE_SHA
    yak = t3.gozlemci_kur()
    sys.argv = [str(ortak.WS / "scripts" / "rakip_kos.py")] + kalan
    rc = rk.main()
    if rc != 0:
        return rc
    ek = sonrasi(out, durum, set_adi, kisa, k, seed, dosya, secim_kaydi, sha, h02, kontrol, yak)
    print(f"[{KART}] " + json.dumps(ek, ensure_ascii=False), flush=True)
    return 0


def sonrasi(out, durum, set_adi, kisa, k, seed, dosya, secim_kaydi, sha, h02, kontrol, yak):
    kosum_ids = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    if kosum_ids != durum["ids"]:
        raise SystemExit("HATA: köprünün yazdığı kshot_ids.json seçimle aynı değil")
    eb_run, eb_ids = ortak.ebeveyn_kshot_ids(set_adi, k, seed)
    m = json.loads(out.read_text(encoding="utf-8"))
    sg = secim_gomme_adi(secim_kaydi)
    ek = {"kart": KART, "secim": "kontrol_h02_kshot" if kontrol else "kmeans_emrecan",
          "secim_dosyasi": os.path.relpath(dosya.resolve(), ortak.WS).replace("\\", "/"),
          "secim_sha256": sha, "secim_gomme": sg, "secim_gomme_emrecan": int(sg == f"emrecan@{GOVDE_SHA[:8]}"),
          "havuz_boyutu_sinif": HAVUZ_CARPAN * k, "kshot_gecerli": int(durum["gecerli"]),
          "kshot_ayni_ebeveyn": int(kosum_ids == eb_ids), "kshot_ebeveynden_farkli_id": len(set(kosum_ids) - set(eb_ids)),
          "kshot_ebeveyn_run": eb_run, "kshot_ort_uzunluk_kar": round(t3.ham_ort_uzunluk(set_adi, kosum_ids), 2),
          "secim_bos_kume_doldurma": int(secim_kaydi.get("bos_kume_doldurma", 0)),
          "n_train_tutarli": int(int(m.get("n_train", -1)) == k * durum["n_sinif"] == len(kosum_ids))}
    a2, f2 = t3.kshot_karsilastir(kosum_ids, h02)
    ek.update({"h02_run": h02.name, "kshot_ayni_H02": a2, "kshot_H02den_farkli_id": f2})
    eb = vkos.kosum_bul(EBEVEYN_KALIP.format(kisa=kisa, k=k), seed)
    a4, f4 = t3.kshot_karsilastir(kosum_ids, eb)
    ek.update({"h04_run": eb.name, "kshot_ayni_H04": a4, "kshot_H04ten_farkli_id": f4,
               ("metrik_ayni_H04" if kontrol else "plasebo_metrik_ayni_H04"): t3.metrik_ayni(m, eb)})
    ek.update(t3.govde_ozellikleri(yak["model"]))
    ortak.metrics_guncelle(out, ek)
    return ek


if __name__ == "__main__":
    sys.exit(main())
