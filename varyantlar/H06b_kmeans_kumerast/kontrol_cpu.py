#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""H06b CPU kontrolü (eğitim yok, GPU'ya HİÇ dokunulmaz). WS kökünden:
  env/.venv/Scripts/python.exe varyantlar/H06b_kmeans_kumerast/kontrol_cpu.py <geçici_klasör>

 1) argparse: allow_abbrev=False; varsayılan dizin bu klasörün kshot/'u.
 2) Mekanik ön koşul 1–3 (sec_kumerast.cmd_dogrula): merkez kuralı H02'nin 50 dosyasını (ids_sinif + ids) 50/50 yeniden üretir,
    iki kuralın küme atamaları özdeş; rastgele: kume_uyesi 50/50; en az bir k≥4 hücresi H02'den farklı; disk kshot/ = yeniden hesap.
 3) 50/50 veri akışı: sarmalayıcı → gerçek rakip_kos.main() model yüklemesine kadar; modele gidecek id'ler = dosya = kshot_ids.json;
    sha = _ozet.json; her id kendi kümesinde (dosya + koşum havuzu); çözülen gövde yolu pinli mmpnet.
 4) KONTROL kipi (--kshot-dizin varyantlar/H02_kmeans/kshot, OffE k=8 s0): ids = H02 koşumu.
 5) Negatif: _ozet'le uyuşmayan dosya, küme üyeliği bozulmuş dosya → eğitimden ÖNCE ret; emrecan gövdesi → ret; TTC → ret.
 6) sonrasi(): H02 offe_k8_s0 metrics.json'ının köprü-alanlı kopyasında; gövde CPU (mmpnet) yüklenir.
 7) Kuyruk (varsa kuyruk/k4-t3-H06b.jsonl).
"""
import hashlib
import importlib.util
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
import cpu_durdurucu as kc  # noqa: E402
import ortak  # noqa: E402
import varyant_kosum as vkos  # noqa: E402

WS = ortak.WS
BETIK = str(HERE / "varyant_kos.py")
KSHOT = HERE / "kshot"
H02_KSHOT = HERE.parent / "H02_kmeans" / "kshot"
SETLER, KLAR, SEEDLER = ("offenseval_tr", "tsatweets"), (2, 4, 8, 16, 32), range(5)


def argv(set_adi, k, seed, out, ek=()):
    return list(ek) + ["--yontem", "setfit", "--model", ortak.M_MMPNET, "--set", set_adi, "--k", str(k), "--max-len", "256",
                       "--seed", str(seed), "--out", str(out)]


def dizin_sha(d):
    return {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(Path(d).glob("*.json"))}


def main():
    import torch
    torch.set_num_threads(4)
    gecici = Path(sys.argv[1])
    gecici.mkdir(parents=True, exist_ok=True)
    ok, R = True, {}
    once_k, once_h02 = dizin_sha(KSHOT), dizin_sha(H02_KSHOT)

    spec = importlib.util.spec_from_file_location("h06b_vk", BETIK)
    vk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vk)
    o, kal = ortak.argv_ayir(vk.parser(), ["--yontem", "setfit", "--k", "8", "--seed", "0"])
    o2, kal2 = ortak.argv_ayir(vk.parser(), ["--kshot", "X", "--k", "8"])
    R["argparse"] = {"k_kalanda": kal[kal.index("--k") + 1] == "8", "varsayilan_dizin": Path(o.kshot_dizin) == KSHOT,
                     "kisaltma_yutulmadi": "--kshot" in kal2 and Path(o2.kshot_dizin) == KSHOT}
    ok &= all(R["argparse"].values())

    # 3) 50/50 veri akışı (önce: 2'deki dogrula sec modülünü içe aktarır; burada önce veri akışı, sonra dogrula)
    ozet = {r["dosya"]: r for r in json.loads((KSHOT / "_ozet.json").read_text(encoding="utf-8"))}
    gecmeyen, yol = [], None
    for st in SETLER:
        for k in KLAR:
            for s in SEEDLER:
                out = gecici / f"v_{st}_k{k}_s{s}" / "metrics.json"
                y = kc.calistir(BETIK, argv(st, k, s, out))
                ids = [r["id"] for r in y["tr"]]
                f = KSHOT / f"{st}_k{k}_s{s}.json"
                d = json.loads(f.read_text(encoding="utf-8"))
                kd = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
                yol = y["yol"]
                hv = sys.modules["varyant_kos"]
                c = (ids == d["ids"] == kd and hashlib.sha256(f.read_bytes()).hexdigest() == ozet[f.name]["sha256"]
                     and hv.kume_uyeligi(d) == 1 and d["secim_kural"] == "kume_ici_rastgele"
                     and "4328cf26390c98c5e3c738b4460a05b95f4911f5" in str(y["yol"]))
                if not c:
                    gecmeyen.append(f.name)
    R["veri_akisi_50"] = {"gecen": 50 - len(gecmeyen), "gecmeyen": gecmeyen}
    ok &= not gecmeyen

    # 4) kontrol kipi
    out = gecici / "kontrol_offe_k8_s0" / "metrics.json"
    y = kc.calistir(BETIK, argv("offenseval_tr", 8, 0, out, ek=["--kshot-dizin", "varyantlar/H02_kmeans/kshot"]))
    h02 = vkos.kosum_bul("H02_setfit_mmpnet_kmeans_offe_k8", 0)
    R["kontrol_kipi"] = {"id_H02_ayni": [r["id"] for r in y["tr"]] == vkos.kshot_ids(h02)}
    ok &= R["kontrol_kipi"]["id_H02_ayni"]

    # 5) negatifler
    neg = {}
    b1, b2 = gecici / "bozuk_sha", gecici / "bozuk_kume"
    for b in (b1, b2):
        b.mkdir(exist_ok=True)
    shutil.copy(KSHOT / "_ozet.json", b1 / "_ozet.json")
    (b1 / "offenseval_tr_k8_s0.json").write_bytes((KSHOT / "offenseval_tr_k8_s0.json").read_bytes() + b"\n")
    d = json.loads((KSHOT / "offenseval_tr_k8_s0.json").read_text(encoding="utf-8"))
    c0 = str(d["sinif_sirasi"][0])
    sec0 = d["ids_sinif"][c0][0]
    d["kume_uyeleri"][c0] = [[i for i in u if i != sec0] for u in d["kume_uyeleri"][c0]]   # seçilen id'yi kümesinden düşür
    (b2 / "offenseval_tr_k8_s0.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    oz = json.loads((KSHOT / "_ozet.json").read_text(encoding="utf-8"))
    for r in oz:
        if r["dosya"] == "offenseval_tr_k8_s0.json":
            r["sha256"] = hashlib.sha256((b2 / "offenseval_tr_k8_s0.json").read_bytes()).hexdigest()
    (b2 / "_ozet.json").write_text(json.dumps(oz), encoding="utf-8")
    for ad, aa in (("ozet_uyusmaz", argv("offenseval_tr", 8, 0, gecici / "neg1" / "metrics.json", ek=["--kshot-dizin", str(b1)])),
                   ("kume_bozuk", argv("offenseval_tr", 8, 0, gecici / "neg2" / "metrics.json", ek=["--kshot-dizin", str(b2)])),
                   ("emrecan", [x if x != ortak.M_MMPNET else "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
                                for x in argv("tsatweets", 2, 0, gecici / "neg3" / "metrics.json")]),
                   ("ttc", [x if x != "tsatweets" else "ttc3600" for x in argv("tsatweets", 2, 0, gecici / "neg4" / "metrics.json")])):
        try:
            kc.calistir(BETIK, aa)
            neg[ad] = "REDDEDİLMEDİ"
        except SystemExit as e:
            neg[ad] = f"ret: {str(e)[:110]}"
    R["negatif"] = neg
    ok &= all(v.startswith("ret") for v in neg.values()) and not (gecici / "neg1" / "kshot_ids.json").exists() \
        and not (gecici / "neg2" / "kshot_ids.json").exists()

    # 2) mekanik ön koşul 1–3 (sec_kumerast dogrula; dosya yazmaz)
    kc.geri_al()
    import setfit.data as sd
    sd.create_samples = sd._asil_create_samples
    spec = importlib.util.spec_from_file_location("sec_kumerast", HERE / "sec_kumerast.py")
    sk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sk)
    R["dogrula_rc"] = sk.cmd_dogrula(None)
    ok &= R["dogrula_rc"] == 0

    # 6) gövde CPU + sonrasi
    from setfit import SetFitModel
    m = SetFitModel.from_pretrained(yol, device="cpu")
    m.model_body.max_seq_length = 256
    am = m.model_body[0].auto_model
    am.get_input_embeddings().weight.requires_grad_(False)
    am.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    import t3_ortak as t3
    g = t3.govde_ozellikleri(m)
    g["param_sayisi"] = sum(p.numel() for p in m.model_body.parameters())
    R["govde_cpu"] = g
    h02_param = vkos.metrics(h02)["param_sayisi"]
    ok &= g["param_sayisi"] == h02_param and g["govde_normalize"] == 0
    kopru = {kk: v for kk, v in vkos.metrics(h02).items()
             if kk not in ("kart", "secim", "secim_dosyasi", "secim_sha256", "havuz_boyutu_sinif", "kshot_gecerli", "kshot_ayni_ebeveyn",
                           "kshot_ebeveynden_farkli_id", "kshot_ebeveyn_run", "kshot_ort_uzunluk_kar", "secim_bos_kume_doldurma")}
    out = gecici / "v_offenseval_tr_k8_s0" / "metrics.json"
    out.write_text(json.dumps(kopru, ensure_ascii=False), encoding="utf-8")
    ids = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    f = KSHOT / "offenseval_tr_k8_s0.json"
    kay = json.loads(f.read_text(encoding="utf-8"))
    # koşum havuzu: create_samples(df, 80, 0) sınıf başına
    import pandas as pd
    with open(WS / "data" / "offenseval_tr" / "train.jsonl", encoding="utf-8") as fh:
        df = pd.DataFrame([json.loads(l) for l in fh])
    hv = sd.create_samples(df, 80, 0)
    havuz_sinif = {str(int(c)): list(hv[hv.label == c]["id"]) for c in df["label"].unique()}
    vkm = sys.modules["varyant_kos"]
    ek = vkm.sonrasi(out, {"ids": ids, "gecerli": True, "n_sinif": 2, "havuz_sinif": havuz_sinif}, "offenseval_tr", 8, 0, f, kay,
                     hashlib.sha256(f.read_bytes()).hexdigest(), h02, False, 1, {"model": m})
    R["sonrasi"] = {kk: ek[kk] for kk in ek if not kk.startswith("govde_")}
    ok &= (ek["kume_uyesi"] == 1 and ek["secim_kural_rastgele"] == 1 and ek["kshot_ayni_H02"] == 0 and ek["kshot_gecerli"] == 1
           and ek["n_train_tutarli"] == 1 and "plasebo_metrik_ayni_H02" in ek)

    # bileşim (öngörü 1; bilgi)
    import numpy as np
    R["bilesim"] = {"OffE_OFF_ort_uzunluk": round(float(np.mean([r["ort_uzunluk_OFF"] for r in ozet.values() if r["set"] == "offe"])), 2),
                    "TSAT_pos_checkin": round(float(np.mean([r["pos_checkin_sec"] for r in ozet.values() if r["set"] == "tsat"])), 3),
                    "TSAT_pos_url": round(float(np.mean([r["pos_url_sec"] for r in ozet.values() if r["set"] == "tsat"])), 3)}

    jq = WS / "kuyruk" / "k4-t3-H06b.jsonl"
    if jq.exists():
        Q = [json.loads(l) for l in jq.read_text(encoding="utf-8").splitlines() if l.strip()]
        izg = [q for q in Q if q["asama"] in (2, 3)]
        R["kuyruk"] = {"satir": len(Q), "asama": {a: sum(1 for q in Q if q["asama"] == a) for a in (1, 2, 3)},
                       "izgara_tekil": len({(q["varyant"], q["seed"]) for q in izg}), "betik": sorted({q["komut"][1] for q in Q})}
        ok &= (R["kuyruk"]["izgara_tekil"] == 50 and R["kuyruk"]["asama"] == {1: 2, 2: 8, 3: 42}
               and R["kuyruk"]["betik"] == ["varyantlar/H06b_kmeans_kumerast/varyant_kos.py"])
    else:
        R["kuyruk"] = "kuyruk dosyası yok"

    R["kshot_degismedi"] = dizin_sha(KSHOT) == once_k and dizin_sha(H02_KSHOT) == once_h02
    R["cuda_baslatilmadi"] = not torch.cuda.is_initialized()
    ok &= R["kshot_degismedi"] and R["cuda_baslatilmadi"]
    print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
    print("KONTROL:", "GEÇTİ" if ok else "BAŞARISIZ")
    shutil.rmtree(b1, ignore_errors=True)
    shutil.rmtree(b2, ignore_errors=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
