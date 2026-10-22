#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H06b — [Dal-Ö] k-means temsilci kuralı: küme merkezine en yakın → küme içinden tekdüze rastgele (kart: hipotezler/H06b.md).

Ebeveyn H02 (`H02_setfit_mmpnet_kmeans_*`). Ebeveynden tek fark: k-shot seçim dosyaları — aynı havuz, aynı mmpnet gömme önbelleği,
aynı KMeans kümeleri; yalnız temsilci kümeden rastgele (`sec_kumerast.py --kural kume_ici_rastgele` ile CPU'da önceden üretildi:
`kshot/<set>_k<k>_s<seed>.json`, sha'lar `kshot/_ozet.json`). Gövde mmpnet (H02 kilidi korunur), SetFit eğitimi, başlık, max_len 256,
bellek politikası, değerlendirme — H02 ile aynı. H02 sarmalayıcısının TÜREVİDİR (H02 dosyaları değiştirilmez/içe aktarılmaz;
seçici `_ortak/t3_ortak.py`'de H02/H04 seçicisinin kopyası).

EĞİTİMDEN ÖNCE (kart mekanik ön koşulu; ihlalde koşum BAŞLAMAZ):
  --kshot-dizin bu klasörün kshot/'u (varsayılan): dosya sha256'sı = `_ozet.json` kaydı; secim_kural = kume_ici_rastgele;
      dosya içi küme üyeliği denetimi: her sınıfta kümeler havuzun o sınıfını ayrık biçimde örter, her seçilen id kendi kümesinin
      üyesidir, küme başına tam bir seçim (→ kume_uyesi).
  --kshot-dizin varyantlar/H02_kmeans/kshot (KONTROL): sha256 = H02 koşumunun secim_sha256'sı → H02'nin aynı hücresi bit-bit
      (kart "Aşama-1 kontrol satırı", OffE k=8 s0).
Koşum sonrası ek alanlar: kart, secim, secim_kural, secim_kural_rastgele (1/0), kume_uyesi (1/0), secim_dosyasi, secim_sha256,
havuz_boyutu_sinif, kshot_gecerli, kshot_ayni_ebeveyn (kök), kshot_ebeveynden_farkli_id, kshot_ebeveyn_run, kshot_ort_uzunluk_kar,
secim_bos_kume_doldurma, n_train_tutarli, h02_run, kshot_ayni_H02, kshot_H02den_farkli_id, govde_*; varyant kipinde
plasebo_metrik_ayni_H02 (tanı), kontrol kipinde metrik_ayni_H02 (beklenen 1).

Kullanım (kuyruk satırı; H02 satırıyla aynı köprü argümanları, betik yolu farklı):
  env/.venv/Scripts/python.exe varyantlar/H06b_kmeans_kumerast/varyant_kos.py --yontem setfit \
      --model sentence-transformers/paraphrase-multilingual-mpnet-base-v2 --set tsatweets --k 2 --max-len 256 --seed 0 --out {RUN_DIR}/metrics.json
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

KART = "H06b"
HAVUZ_CARPAN = 10
KSHOT_DIZIN = HERE / "kshot"
H02_KSHOT = HERE.parent / "H02_kmeans" / "kshot"         # yalnız KONTROL kipinde (salt-okunur)
H02_KALIP = "H02_setfit_mmpnet_kmeans_{kisa}_k{k}"
KURAL = "kume_ici_rastgele"


def parser():
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)  # kısaltma YOK: "--k" "--kshot-dizin"e yutulmasın
    p.add_argument("--kshot-dizin", default=str(KSHOT_DIZIN))
    return p


def kume_uyeligi(kayit):
    """Dosya içi denetim: kümeler sınıfın seçim havuzunu ayrık örter (havuz koşum içinde secici'de ayrıca doğrulanır),
    her seçilen id kendi kümesinde, küme başına tam bir seçim."""
    try:
        for c in kayit["sinif_sirasi"]:
            kum = kayit["kume_uyeleri"][str(c)]
            sec = kayit["ids_sinif"][str(c)]
            hepsi = [i for u in kum for i in u]
            if len(hepsi) != len(set(hepsi)) or len(kum) != kayit["k"]:
                return 0
            atama = {i: j for j, u in enumerate(kum) for i in u}
            if not all(i in atama for i in sec):
                return 0
            if kayit.get("bos_kume_doldurma", 0) == 0 and sorted(atama[i] for i in sec) != list(range(kayit["k"])):
                return 0
        return 1
    except (KeyError, TypeError):
        return 0


def main():
    t3.stdout_utf8()
    ozel, kalan = ortak.argv_ayir(parser(), sys.argv[1:])
    if ortak.kopru_arg(kalan, "--model") != ortak.M_MMPNET or ortak.kopru_arg(kalan, "--yontem") != "setfit":
        raise SystemExit(f"HATA: {KART} ebeveyn gövdesiyle (SetFit + {ortak.M_MMPNET}) koşar")
    set_adi = ortak.kopru_arg(kalan, "--set")
    ortak.k4_set_denetle(set_adi)
    kisa = ortak.SET_KISA[set_adi]
    k, seed = int(ortak.kopru_arg(kalan, "--k")), int(ortak.kopru_arg(kalan, "--seed"))
    out = Path(ortak.kopru_arg(kalan, "--out")).resolve()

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
        uye = None
    else:
        ozet = {r["dosya"]: r["sha256"] for r in json.loads((dizin / "_ozet.json").read_text(encoding="utf-8"))}
        if ozet.get(dosya.name) != sha:
            raise SystemExit(f"HATA: seçim dosyası sha256 {sha[:12]}… ≠ _ozet.json kaydı {str(ozet.get(dosya.name))[:12]}… — başlatılmadı")
        if secim_kaydi.get("secim_kural") != KURAL:
            raise SystemExit(f"HATA: seçim dosyasının kuralı {secim_kaydi.get('secim_kural')} ≠ {KURAL} — başlatılmadı")
        uye = kume_uyeligi(secim_kaydi)
        if uye != 1:
            raise SystemExit("HATA: seçim dosyası küme üyeliği denetimini geçmedi (kart mekanik ön koşulu 2) — başlatılmadı")

    durum = t3.secim_yamala(set_adi, k, seed, secim_kaydi, HAVUZ_CARPAN)
    rk = ortak.rakip_kos_yukle()
    yak = t3.gozlemci_kur()
    sys.argv = [str(ortak.WS / "scripts" / "rakip_kos.py")] + kalan
    rc = rk.main()
    if rc != 0:
        return rc
    ek = sonrasi(out, durum, set_adi, k, seed, dosya, secim_kaydi, sha, h02, kontrol, uye, yak)
    print(f"[{KART}] " + json.dumps(ek, ensure_ascii=False), flush=True)
    return 0


def sonrasi(out, durum, set_adi, k, seed, dosya, secim_kaydi, sha, h02, kontrol, uye, yak):
    kosum_ids = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    if kosum_ids != durum["ids"]:
        raise SystemExit("HATA: köprünün yazdığı kshot_ids.json seçimle aynı değil")
    # küme üyeleri koşumdaki havuzla aynı küme mi (dosyadaki küme birleşimi = koşumun gördüğü sınıf havuzu)
    if not kontrol:
        for c, pid in durum["havuz_sinif"].items():
            if sorted(i for u in secim_kaydi["kume_uyeleri"][c] for i in u) != sorted(pid):
                uye = 0
    eb_run, eb_ids = ortak.ebeveyn_kshot_ids(set_adi, k, seed)
    m = json.loads(out.read_text(encoding="utf-8"))
    kural = secim_kaydi.get("secim_kural", "merkez") if not kontrol else "merkez"
    ek = {"kart": KART, "secim": "kontrol_h02_kshot" if kontrol else "kmeans_kume_ici_rastgele",
          "secim_kural": kural, "secim_kural_rastgele": int(kural == KURAL),
          "secim_dosyasi": os.path.relpath(dosya.resolve(), ortak.WS).replace("\\", "/"), "secim_sha256": sha,
          "havuz_boyutu_sinif": HAVUZ_CARPAN * k, "kshot_gecerli": int(durum["gecerli"]),
          "kshot_ayni_ebeveyn": int(kosum_ids == eb_ids), "kshot_ebeveynden_farkli_id": len(set(kosum_ids) - set(eb_ids)),
          "kshot_ebeveyn_run": eb_run, "kshot_ort_uzunluk_kar": round(t3.ham_ort_uzunluk(set_adi, kosum_ids), 2),
          "secim_bos_kume_doldurma": int(secim_kaydi.get("bos_kume_doldurma", 0)),
          "n_train_tutarli": int(int(m.get("n_train", -1)) == k * durum["n_sinif"] == len(kosum_ids))}
    if uye is not None:
        ek["kume_uyesi"] = int(uye)
    a2, f2 = t3.kshot_karsilastir(kosum_ids, h02)
    ek.update({"h02_run": h02.name, "kshot_ayni_H02": a2, "kshot_H02den_farkli_id": f2,
               ("metrik_ayni_H02" if kontrol else "plasebo_metrik_ayni_H02"): t3.metrik_ayni(m, h02)})
    ek.update(t3.govde_ozellikleri(yak["model"]))
    ortak.metrics_guncelle(out, ek)
    return ek


if __name__ == "__main__":
    sys.exit(main())
