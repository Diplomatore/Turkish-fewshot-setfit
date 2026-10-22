#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""H03 CPU veri-akışı kontrolü (eğitim yok, GPU yok). WS kökünden:
  env/.venv/Scripts/python.exe varyantlar/H03_metasil/kontrol_cpu.py <geçici_klasör>
Her (set, k, seed, mod) için sarmalayıcıyı gerçek rakip_kos.main() ile model yüklemesine kadar koşturur ve
modele gidecek metinleri ham veriyle karşılaştırır."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
sys.path.insert(0, str(HERE))
import cpu_durdurucu as kc  # noqa: E402
import ortak  # noqa: E402
from onisle import metasil  # noqa: E402


def ham(set_adi, bolme):
    with open(ortak.WS / "data" / set_adi / f"{bolme}.jsonl", encoding="utf-8") as f:
        return {r["id"]: r["text"] for r in map(json.loads, f)}


def main():
    gecici = Path(sys.argv[1])
    sonuc = []
    for set_adi, k, seed, mod in (("tsatweets", 8, 0, "metasil"), ("offenseval_tr", 8, 0, "metasil"),
                                  ("offenseval_tr", 8, 0, "yok"), ("tsatweets", 32, 1, "metasil")):
        out = gecici / f"H03_{mod}_{set_adi}_k{k}_s{seed}" / "metrics.json"
        y = kc.calistir(str(HERE / "varyant_kos.py"),
                        ["--onisleme", mod, "--yontem", "setfit", "--model", ortak.M_MMPNET, "--set", set_adi,
                         "--k", str(k), "--max-len", "256", "--seed", str(seed), "--out", str(out)])
        tr_ham = ham(set_adi, "train")
        ids = [r["id"] for r in y["tr"]]
        _, eb_ids = ortak.ebeveyn_kshot_ids(set_adi, k, seed)
        r = {"set": set_adi, "k": k, "seed": seed, "mod": mod, "n_train": len(ids),
             "kshot_ayni_ebeveyn": ids == eb_ids,
             "kshot_dosyasi_ayni_ebeveyn": json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"] == eb_ids,
             "train_girdi_beklenen": all(t == (metasil(tr_ham[i])[0] if mod == "metasil" else tr_ham[i])
                                         for i, t in zip(ids, y["tr_text"])),
             "train_degisen": sum(t != tr_ham[i] for i, t in zip(ids, y["tr_text"]))}
        for onek, bolme in (("val", "val"), ("valfs", "val_fewshot")):
            rows = y["deg"][onek]
            hm = ham(set_adi, bolme)
            sil = sum(sum(metasil(hm[x["id"]])[1].values()) for x in rows) if mod == "metasil" else 0
            r[f"{onek}_n"] = len(rows)
            r[f"{onek}_degisen"] = sum(x["text"] != hm[x["id"]] for x in rows)
            r[f"{onek}_silinen_belirtec"] = sil
            r[f"{onek}_bos_kalan"] = sum(metasil(hm[x["id"]])[2] for x in rows) if mod == "metasil" else 0
            bos_olmayan = [x for x in rows if not (mod == "metasil" and metasil(hm[x["id"]])[2])]  # boş kalanlar özgün metni korur
            r[f"{onek}_kalan_URL"] = sum(len(re.findall(r"\bURL\b", x["text"])) for x in bos_olmayan)
            r[f"{onek}_kalan_USER"] = sum(len(re.findall(r"@USER\b", x["text"])) for x in bos_olmayan)
            r[f"{onek}_kalan_checkin"] = sum(len(re.findall(r"\(@ [^)]*\)", x["text"])) for x in bos_olmayan)
            r[f"{onek}_bos_kalan_metin"] = [hm[x["id"]] for x in rows if mod == "metasil" and metasil(hm[x["id"]])[2]]
            r[f"{onek}_belirtecsiz_ama_degisen"] = sum(
                x["text"] != hm[x["id"]] and not any(metasil(hm[x["id"]])[1].values()) and not metasil(hm[x["id"]])[2]
                for x in rows)
            r[f"{onek}_girdi_beklenen"] = all(x["text"] == (metasil(hm[x["id"]])[0] if mod == "metasil" else hm[x["id"]])
                                              for x in rows)
        sonuc.append(r)
        print(json.dumps(r, ensure_ascii=False))
        if mod == "metasil":
            for i, t in list(zip(ids, y["tr_text"]))[:: max(1, len(ids) // 4)][:4]:
                print(f"   örnek train {i}: {tr_ham[i]!r}\n      → {t!r}")
    # test kilidi: sarmalayıcının okuyucusu test.jsonl'ı reddediyor mu?
    rk = sys.modules["rakip_kos"]
    try:
        rk.oku_jsonl(ortak.WS / "data" / "tsatweets" / "test.jsonl")
        print("HATA: test okundu!")
        return 1
    except SystemExit as e:
        print(f"test kilidi OK: {e}")
    # koşum-sonrası (sonrasi) testi: ebeveyn koşumunun çıktılarının GEÇİCİ kopyası üzerinde
    import shutil
    vk = sys.modules["varyant_kos"]
    sonrasi_ok = True
    for set_adi in ("tsatweets", "offenseval_tr"):
        eb = ortak.ebeveyn_run(set_adi, 8, 0)
        d = gecici / f"sonrasi_{set_adi}"
        d.mkdir(parents=True, exist_ok=True)
        for f in ("metrics.json", "preds_val.jsonl", "kshot_ids.json"):
            shutil.copy2(eb / f, d / f)
        rk2 = ortak.rakip_kos_yukle()
        kayit = vk.okuyucu_kur(rk2, set_adi, "metasil")
        for b in ("train", "val", "val_fewshot"):
            rk2.oku_jsonl(ortak.WS / "data" / set_adi / f"{b}.jsonl")
        ek = vk.sonrasi(d / "metrics.json", kayit, set_adi, 8, 0, "metasil")
        m = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
        p_eb = [json.loads(l) for l in (eb / "preds_val.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        p_yeni = [json.loads(l) for l in (d / "preds_val.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        ayni_uz = len(p_eb) == len(p_yeni) and all(a["uzunluk_kar"] == b["uzunluk_kar"] and a["id"] == b["id"] for a, b in zip(p_eb, p_yeni))
        bek = next(r for r in sonuc if r["set"] == set_adi and r["k"] == 8 and r["mod"] == "metasil")
        tut = (ek["onisleme_silinen_belirtec_val"] == bek["val_silinen_belirtec"] and ek["onisleme_bos_kalan"] == bek["val_bos_kalan"]
               and ek["onisleme_silinen_belirtec_valfs"] == bek["valfs_silinen_belirtec"] and ek["kshot_ayni_ebeveyn"] == 1)
        test_yok = not any(kk.startswith("test_") for kk in m)
        print(f"sonrasi {set_adi}: alanlar={ {kk: v for kk, v in ek.items() if not kk.startswith('onisleme_silinen_') or kk.endswith('belirtec_val')} } "
              f"preds uzunluk_kar ebeveynle aynı={ayni_uz} sayaçlar tutarlı={tut} test_ yok={test_yok}")
        sonrasi_ok &= ayni_uz and tut and test_yok and m["val_macro_f1"] == json.loads((eb / "metrics.json").read_text(encoding="utf-8"))["val_macro_f1"]
    ok = sonrasi_ok and all(r["kshot_ayni_ebeveyn"] and r["kshot_dosyasi_ayni_ebeveyn"] and r["train_girdi_beklenen"]
             and r["val_girdi_beklenen"] and r["valfs_girdi_beklenen"] for r in sonuc)
    ok &= all(r["val_kalan_URL"] == r["val_kalan_USER"] == r["val_kalan_checkin"] == 0 for r in sonuc if r["mod"] == "metasil")
    ok &= all(r["val_belirtecsiz_ama_degisen"] == r["valfs_belirtecsiz_ama_degisen"] == 0 for r in sonuc)
    ok &= all(r["val_degisen"] == r["valfs_degisen"] == r["train_degisen"] == 0 for r in sonuc if r["mod"] == "yok")
    print("KONTROL:", "GEÇTİ" if ok else "BAŞARISIZ")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
