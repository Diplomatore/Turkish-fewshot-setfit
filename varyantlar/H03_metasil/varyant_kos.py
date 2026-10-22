#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H03 — URL / @USER / check-in meta-belirteci silme, train + çıkarım (kart: hipotezler/H03.md).

Ebeveynden tek fark: model girdisi metni `onisle.metasil` ile önişlenir — k-shot eğitim metni ve val /
val_fewshot çıkarım metni, aynı deterministik etiketsiz fonksiyonla. Uygulama noktası: köprünün veri okuyucusu
`rakip_kos.oku_jsonl` çalışma anında sarılır (train/val/val_fewshot satırlarının yalnız `text` alanı değişir;
id, etiket, satır sırası aynı) → `create_samples(df,k,seed)` birebir aynı id'leri seçer (metne bakmaz).
`test.jsonl` okunmaya çalışılırsa koşum düşer (test kilidi). scripts/rakip_kos.py DEĞİŞTİRİLMEZ.

Koşum sonrası (yalnız rc=0):
- metrics.json'a önişleme sayaçları eklenir: onisleme, onisleme_silinen_belirtec_{val,valfs,train},
  onisleme_silinen_{url,user,checkin,imat}_{val,valfs,train}, onisleme_degisen_metin_{val,valfs,train},
  onisleme_bos_kalan (= val), onisleme_bos_kalan_{valfs,train}, onisleme_bos_kalan_oran_val,
  kshot_ayni_ebeveyn (1 = k-shot id listesi ebeveyn koşumunun kshot_ids.json'ıyla birebir aynı), kshot_ebeveyn_run.
- preds_val.jsonl'da `uzunluk_kar` ÖZGÜN metin uzunluğuna döndürülür (ebeveynle aynı anlam; alt gruplar ham
  metinden tanımlanır — kart), önişlenmiş uzunluk `uzunluk_kar_girdi` olarak eklenir.

--onisleme yok : sarmalayıcı yolu açık, metin değişmez → ebeveyni bit-bit üretmeli (aşama 1 kontrol satırı;
                 kart "Uygulama notu": varsayılan davranış ebeveynin OffE k=8 s0 koşumuyla doğrulanır).
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
sys.path.insert(0, str(HERE))
import ortak  # noqa: E402
from onisle import TURLER, metasil  # noqa: E402

BOLME_ONEK = {"train": "train", "val": "val", "val_fewshot": "valfs"}


def main():
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)  # kısaltma YOK: "--k" "--kshot-dizin"e yutulmasın
    p.add_argument("--onisleme", choices=["metasil", "yok"], default="metasil")
    ozel, kalan = ortak.argv_ayir(p, sys.argv[1:])
    if ortak.kopru_arg(kalan, "--model") != ortak.M_MMPNET or ortak.kopru_arg(kalan, "--yontem") != "setfit":
        raise SystemExit(f"HATA: H03 ebeveyn gövdesiyle (SetFit + {ortak.M_MMPNET}) koşar")
    set_adi = ortak.kopru_arg(kalan, "--set")
    ortak.k4_set_denetle(set_adi)
    k, seed = int(ortak.kopru_arg(kalan, "--k")), int(ortak.kopru_arg(kalan, "--seed"))
    out = Path(ortak.kopru_arg(kalan, "--out")).resolve()

    rk = ortak.rakip_kos_yukle()
    kayit = okuyucu_kur(rk, set_adi, ozel.onisleme)
    sys.argv = [str(ortak.WS / "scripts" / "rakip_kos.py")] + kalan
    rc = rk.main()
    if rc != 0:
        return rc
    ek = sonrasi(out, kayit, set_adi, k, seed, ozel.onisleme)
    print("[H03] " + json.dumps(ek, ensure_ascii=False), flush=True)
    return 0


def okuyucu_kur(rk, set_adi, onisleme):
    """rk.oku_jsonl'ı sarar; → kayit: bolme → {id: (ham_metin, girdi_metni, sayac, bos)}"""
    veri_dizin = (ortak.WS / "data" / set_adi).resolve()
    asil_oku = rk.oku_jsonl
    kayit = {}

    def sarili_oku(yol):
        yol = Path(yol)
        if yol.name == "test.jsonl":
            raise SystemExit("HATA: test bölmesi okunamaz (test kilidi, K5'e kadar)")
        rows = asil_oku(yol)
        bolme = yol.stem
        if yol.resolve().parent != veri_dizin or bolme not in BOLME_ONEK:
            return rows
        kb = kayit.setdefault(bolme, {})
        for r in rows:
            ham = r["text"]
            if onisleme == "metasil":
                yeni, s, bos = metasil(ham)
            else:
                yeni, s, bos = ham, {t: 0 for t in TURLER}, False
            kb[r["id"]] = (ham, yeni, s, bos)
            r["text"] = yeni
        return rows

    rk.oku_jsonl = sarili_oku          # main() içindeki tüm okumalar modül global'i üzerinden bu fonksiyona gelir
    return kayit


def sonrasi(out, kayit, set_adi, k, seed, onisleme):
    """Koşum sonrası (rc=0): sayaçlar metrics.json'a; preds_val.jsonl uzunluk alanı özgün metne."""
    run_dir = out.parent
    kshot = json.loads((run_dir / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    preds = [json.loads(l) for l in (run_dir / "preds_val.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    degerlendirilen = {"val": [], "val_fewshot": []}
    for pr in preds:
        degerlendirilen[pr["bolme"]].append(pr["id"])
    ek = {"onisleme": onisleme, "kart": "H03"}
    for bolme, ids in (("train", kshot), ("val", degerlendirilen["val"]), ("val_fewshot", degerlendirilen["val_fewshot"])):
        on = BOLME_ONEK[bolme]
        kb = kayit.get(bolme, {})
        c, degisen, bos = Counter(), 0, 0
        for i in ids:
            ham, yeni, s, b = kb[i]
            c.update(s)
            degisen += int(yeni != ham)
            bos += int(b)
        ek[f"onisleme_silinen_belirtec_{on}"] = int(sum(c.values()))
        for t in TURLER:
            ek[f"onisleme_silinen_{t}_{on}"] = int(c[t])
        ek[f"onisleme_degisen_metin_{on}"] = degisen
        ek["onisleme_bos_kalan" if on == "val" else f"onisleme_bos_kalan_{on}"] = bos
        ek[f"onisleme_n_{on}"] = len(ids)
    ek["onisleme_bos_kalan_oran_val"] = ek["onisleme_bos_kalan"] / max(1, ek["onisleme_n_val"])
    eb_run, eb_ids = ortak.ebeveyn_kshot_ids(set_adi, k, seed)
    ek["kshot_ayni_ebeveyn"] = int(list(kshot) == list(eb_ids))
    ek["kshot_ebeveyn_run"] = eb_run
    # preds_val: uzunluk_kar = özgün metin (ebeveynle aynı anlam), uzunluk_kar_girdi = modele giden metin
    with open(run_dir / "preds_val.jsonl", "w", encoding="utf-8") as f:
        for pr in preds:
            ham, yeni, _, _ = kayit[pr["bolme"]][pr["id"]]
            pr["uzunluk_kar"] = len(ham)
            pr["uzunluk_kar_girdi"] = len(yeni)
            f.write(json.dumps(pr, ensure_ascii=False) + "\n")
    ortak.metrics_guncelle(out, ek)
    return ek


if __name__ == "__main__":
    sys.exit(main())
