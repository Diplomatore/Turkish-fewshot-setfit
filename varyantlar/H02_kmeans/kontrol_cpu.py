#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""H02 CPU veri-akışı kontrolü (eğitim yok, GPU yok). WS kökünden:
  env/.venv/Scripts/python.exe varyantlar/H02_kmeans/kontrol_cpu.py <geçici_klasör>
Sarmalayıcıyı gerçek rakip_kos.main() ile model yüklemesine kadar koşturur; modele gidecek eğitim kümesini
(a) --secim kmeans: seçim dosyasıyla, (b) --secim ilk_k: ebeveynin create_samples çıktısıyla (kayıt + sıra) karşılaştırır;
ardından koşum-sonrası kısmı ebeveyn metrics.json'ının geçici kopyası üzerinde sınar."""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
import cpu_durdurucu as kc  # noqa: E402
import ortak  # noqa: E402


def main():
    import pandas as pd
    gecici = Path(sys.argv[1])
    ok = True
    for set_adi, k, seed in (("tsatweets", 2, 0), ("offenseval_tr", 8, 0), ("tsatweets", 8, 1), ("offenseval_tr", 32, 4)):
        for secim in ("kmeans", "ilk_k"):
            out = gecici / f"H02_{secim}_{set_adi}_k{k}_s{seed}" / "metrics.json"
            y = kc.calistir(str(HERE / "varyant_kos.py"),
                            ["--secim", secim, "--yontem", "setfit", "--model", ortak.M_MMPNET, "--set", set_adi,
                             "--k", str(k), "--max-len", "256", "--seed", str(seed), "--out", str(out)])
            ids = [r["id"] for r in y["tr"]]
            sec = json.loads((HERE / "kshot" / f"{set_adi}_k{k}_s{seed}.json").read_text(encoding="utf-8"))
            eb_run, eb_ids = ortak.ebeveyn_kshot_ids(set_adi, k, seed)
            # ebeveynin create_samples kayıtları (sıra + alanlar) — sarmalayıcı olmadan, doğrudan
            import setfit.data as sd
            asil = getattr(sd, "_asil_create_samples", sd.create_samples)
            with open(ortak.WS / "data" / set_adi / "train.jsonl", encoding="utf-8") as f:
                df = pd.DataFrame([json.loads(l) for l in f])
            eb_kayit = asil(df, k, seed).to_dict("records")
            kosum_dosya = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
            r = {"set": set_adi, "k": k, "seed": seed, "secim": secim, "n_train": len(ids),
                 "sinif_basina": dict(pd.Series(y["tr_y"]).value_counts().sort_index()),
                 "kshot_dosyasi_esit": kosum_dosya == ids}
            if secim == "kmeans":
                r["secim_dosyasiyla_ayni"] = ids == sec["ids"]
                r["ebeveynden_farkli_id"] = len(set(ids) - set(eb_ids))
                r["metinler_train_ile_ayni"] = all(t == rr["text"] for t, rr in zip(y["tr_text"], y["tr"]))
                good = r["secim_dosyasiyla_ayni"] and r["ebeveynden_farkli_id"] > 0 and r["kshot_dosyasi_esit"]
            else:
                r["ebeveyn_kayitlariyla_birebir"] = y["tr"] == eb_kayit
                r["ebeveyn_kshot_ids_ayni"] = ids == eb_ids
                good = r["ebeveyn_kayitlariyla_birebir"] and r["ebeveyn_kshot_ids_ayni"] and r["kshot_dosyasi_esit"]
            r["sinif_basina"] = {str(kk): int(v) for kk, v in r["sinif_basina"].items()}
            ok &= good and len(set(r["sinif_basina"].values())) == 1 and set(r["sinif_basina"].values()) == {k}
            print(json.dumps(r, ensure_ascii=False))
            # koşum-sonrası kısım: ebeveyn metrics.json'ının kopyası üzerinde
            eb = ortak.ebeveyn_run(set_adi, k, seed)
            shutil.copy2(eb / "metrics.json", out)
            vk = sys.modules["varyant_kos"]
            dosya = HERE / "kshot" / f"{set_adi}_k{k}_s{seed}.json"
            durum = {"ids": ids, "gecerli": True, "ort_uz": sum(len(t) for t in y["tr_text"]) / len(ids)}
            ek = vk.sonrasi(out, durum, set_adi, k, seed, secim, dosya, sec if secim == "kmeans" else None,
                            "x" if secim == "kmeans" else "")
            print("   sonrasi:", json.dumps(ek, ensure_ascii=False))
            ok &= ek["kshot_ayni_ebeveyn"] == (0 if secim == "kmeans" else 1)
    try:   # TTC (K4'te yasak) reddediliyor mu?
        kc.calistir(str(HERE / "varyant_kos.py"), ["--yontem", "setfit", "--model", ortak.M_MMPNET, "--set", "ttc3600",
                                                    "--k", "2", "--seed", "0", "--out", str(gecici / "ttc" / "metrics.json")])
        print("HATA: TTC reddedilmedi")
        ok = False
    except SystemExit as e:
        print(f"TTC kilidi OK: {e}")
    print("KONTROL:", "GEÇTİ" if ok else "BAŞARISIZ")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
