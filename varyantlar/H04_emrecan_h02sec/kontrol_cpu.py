#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""H04 CPU kontrolü (eğitim yok, GPU'ya HİÇ dokunulmaz). WS kökünden:
  env/.venv/Scripts/python.exe varyantlar/H04_emrecan_h02sec/kontrol_cpu.py <geçici_klasör>

GPU koruması: torch.cuda saf Python düzeyinde sabitlenir (cpu_durdurucu: köprünün baştaki denetimi için sahte "var",
model yüklemeden önce `cuda_yok()` → is_available=False, device_count=0). os.environ CUDA_VISIBLE_DEVICES'e güvenilmez
(Windows'ta "" değişkeni siler; tur-1 olayı). Sonda torch.cuda.is_initialized() == False → sürücüye gidilmediğinin kanıtı.

 1) argparse: allow_abbrev=False — "--k" ve "--kshot" kısaltmaları --kshot-dizin'e yutulmuyor; varsayılan dizin H02 kshot/.
 2) 50/50 (set,k,seed), --secim kmeans: sarmalayıcı → gerçek rakip_kos.main() model yüklemesine kadar; modele gidecek
    eğitim kümesinin id listesi = seçim dosyası = H02 koşumunun kshot_ids.json'ı (sıra dahil); dosya sha256 = H02
    koşumunun secim_sha256'sı; çözülen gövde yolu pinli emrecan anlık görüntüsü; seçim dosyaları kontrol boyunca değişmedi.
 3) --secim ilk_k OffE k=8 s0 (+ iki ek hücre): eğitim kayıtları (alanlar + sıra) = create_samples(df,k,seed) =
    H01 koşumunun kshot_ids.json'ı (kontrol satırının referansı 20261001-181515_H01_setfit_emrecan_offe_k8_s0).
 4) Negatif: sha'sı farklı seçim dosyası → eğitimden ÖNCE ret; mmpnet gövdesi → ret; TTC → ret.
 5) Gövde CPU'da köprünün adımlarıyla yüklenir (max_seq_length 256, donuk gömme, grad ckpt) + encode; koşum-sonrası kısım
    (sonrasi) H01 metrics.json'ının köprü-alanlı kopyası üzerinde, kmeans ve ilk_k için sınanır.
 6) Kuyruk (varsa kuyruk/k4-t2-H04.jsonl): kontrol satırının komutu H01 ebeveyn satırıyla (betik yolu + --secim ilk_k
    dışında) birebir; ızgara satırları H01 satırına göre betik + --secim kmeans, H02 satırına göre betik + --model farklı.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
import cpu_durdurucu as kc  # noqa: E402
import ortak  # noqa: E402
import varyant_kosum as vkos  # noqa: E402

BETIK = str(HERE / "varyant_kos.py")
GOVDE = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
SHA = "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"
KSHOT = HERE.parent / "H02_kmeans" / "kshot"
KISA = ortak.SET_KISA


def argv(set_adi, k, seed, out, secim="kmeans", ek=()):
    return (["--secim", secim] + list(ek) + ["--yontem", "setfit", "--model", GOVDE, "--set", set_adi, "--k", str(k),
                                            "--max-len", "256", "--seed", str(seed), "--out", str(out)])


def dizin_sha():
    return {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(KSHOT.glob("*.json"))}


def main():
    import torch
    torch.set_num_threads(4)                      # H03 GPU koşumunun veri hazırlığını aç bırakmamak için
    gecici = Path(sys.argv[1])
    gecici.mkdir(parents=True, exist_ok=True)
    ok = True
    R = {}
    once = dizin_sha()

    # 1) argparse
    sys.path.insert(0, str(HERE))
    import importlib.util
    spec = importlib.util.spec_from_file_location("h04_vk", BETIK)
    h04 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(h04)
    o, kal = ortak.argv_ayir(h04.parser(), ["--yontem", "setfit", "--k", "8", "--seed", "0"])
    o2, kal2 = ortak.argv_ayir(h04.parser(), ["--kshot", "X", "--k", "8"])
    R["argparse"] = {"k_kalanda": kal[kal.index("--k") + 1] == "8", "varsayilan_dizin": Path(o.kshot_dizin) == KSHOT,
                     "kisaltma_yutulmadi": "--kshot" in kal2 and Path(o2.kshot_dizin) == KSHOT, "secim_varsayilan": o.secim}
    ok &= R["argparse"]["k_kalanda"] and R["argparse"]["varsayilan_dizin"] and R["argparse"]["kisaltma_yutulmadi"] and o.secim == "kmeans"

    # 2) 50/50 kmeans veri akışı
    hucre = []
    yol = None
    for st in ("offenseval_tr", "tsatweets"):
        for k in (2, 4, 8, 16, 32):
            for s in range(5):
                out = gecici / f"km_{st}_k{k}_s{s}" / "metrics.json"
                y = kc.calistir(BETIK, argv(st, k, s, out))
                ids = [r["id"] for r in y["tr"]]
                h02 = vkos.kosum_bul(f"H02_setfit_mmpnet_kmeans_{KISA[st]}_k{k}", s)
                f = KSHOT / f"{st}_k{k}_s{s}.json"
                dosya = json.loads(f.read_text(encoding="utf-8"))
                kd = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
                c = {"id_H02_ayni": ids == vkos.kshot_ids(h02), "id_dosya_ayni": ids == dosya["ids"], "kshot_json_ayni": kd == ids,
                     "sha_H02_ayni": hashlib.sha256(f.read_bytes()).hexdigest() == vkos.metrics(h02)["secim_sha256"],
                     "n": len(ids), "yol_pinli": SHA in str(y["yol"]) and "emrecan" in str(y["yol"])}
                yol = y["yol"]
                hucre.append(((st, k, s), c))
    gecmeyen = [h for h, c in hucre if not (c["id_H02_ayni"] and c["id_dosya_ayni"] and c["kshot_json_ayni"]
                                             and c["sha_H02_ayni"] and c["yol_pinli"])]
    R["kmeans_50"] = {"gecen": len(hucre) - len(gecmeyen), "gecmeyen": gecmeyen}
    ok &= not gecmeyen and len(hucre) == 50

    # 3) ilk_k → H01 örnekleri (kayıt + sıra)
    import pandas as pd
    import setfit.data as sd
    asil = getattr(sd, "_asil_create_samples", sd.create_samples)
    R["ilk_k"] = []
    for st, k, s in (("offenseval_tr", 8, 0), ("tsatweets", 2, 0), ("offenseval_tr", 32, 4)):
        out = gecici / f"ilk_{st}_k{k}_s{s}" / "metrics.json"
        y = kc.calistir(BETIK, argv(st, k, s, out, secim="ilk_k"))
        with open(ortak.WS / "data" / st / "train.jsonl", encoding="utf-8") as fh:
            df = pd.DataFrame([json.loads(l) for l in fh])
        cs = asil(df, k, s).to_dict("records")
        h01 = vkos.kosum_bul(f"H01_setfit_emrecan_{KISA[st]}_k{k}", s)
        r = {"hucre": f"{st}_k{k}_s{s}", "h01_run": h01.name, "kayitlar_create_samples_birebir": y["tr"] == cs,
             "id_H01_ayni": [x["id"] for x in y["tr"]] == vkos.kshot_ids(h01)}
        R["ilk_k"].append(r)
        ok &= r["kayitlar_create_samples_birebir"] and r["id_H01_ayni"]
    ok &= R["ilk_k"][0]["h01_run"] == "20261001-181515_H01_setfit_emrecan_offe_k8_s0"

    # 4) negatifler
    neg = {}
    bozuk = gecici / "bozuk_kshot"
    bozuk.mkdir(exist_ok=True)
    b = (KSHOT / "offenseval_tr_k8_s0.json").read_bytes()
    (bozuk / "offenseval_tr_k8_s0.json").write_bytes(b + b"\n")      # içerik aynı, bayt farklı → sha farklı
    for ad, a in (("sha_farkli", argv("offenseval_tr", 8, 0, gecici / "neg1" / "metrics.json", ek=["--kshot-dizin", str(bozuk)])),
                  ("mmpnet", [x if x != GOVDE else ortak.M_MMPNET for x in argv("tsatweets", 2, 0, gecici / "neg2" / "metrics.json")]),
                  ("ttc", [x if x != "tsatweets" else "ttc3600" for x in argv("tsatweets", 2, 0, gecici / "neg3" / "metrics.json")])):
        try:
            kc.calistir(BETIK, a)
            neg[ad] = "REDDEDİLMEDİ"
        except SystemExit as e:
            neg[ad] = f"ret: {str(e)[:110]}"
    R["negatif"] = neg
    ok &= all(v.startswith("ret") for v in neg.values()) and not (gecici / "neg1" / "kshot_ids.json").exists()

    # 5) gövde CPU yükleme + encode + sonrasi
    kc.geri_al()
    from setfit import SetFitModel
    m = SetFitModel.from_pretrained(yol, device="cpu")
    m.model_body.max_seq_length = 256
    am = m.model_body[0].auto_model
    am.get_input_embeddings().weight.requires_grad_(False)
    am.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    vk = sys.modules["varyant_kos"]
    g = vk.govde_ozellikleri(m)
    g["param_sayisi"] = sum(p.numel() for p in m.model_body.parameters())
    g["cihaz"] = str(next(m.model_body.parameters()).device)
    kk = json.loads((KSHOT / "offenseval_tr_k8_s0.json").read_text(encoding="utf-8"))["ids"]
    with open(ortak.WS / "data" / "offenseval_tr" / "train.jsonl", encoding="utf-8") as fh:
        idx = {r["id"]: r["text"] for r in map(json.loads, fh)}
    metin = [idx[i] for i in kk]
    E = m.model_body.encode(metin, convert_to_tensor=True)
    g["encode"] = {"n": len(metin), "boyut": list(E.shape), "sonlu": bool(torch.isfinite(E).all()),
                   "norm_ort": round(float(E.norm(dim=1).mean()), 3)}
    R["govde_cpu"] = g
    ok &= (g["govde_max_seq_length"] == 256 and g["govde_gomme_donuk"] == 1 and g["govde_grad_ckpt"] == 1 and g["govde_sozluk"] == 32000
           and g["govde_mimari"] == "BertModel" and g["govde_havuzlama"] == "mean" and 1.10e8 <= g["param_sayisi"] <= 1.12e8
           and g["cihaz"] == "cpu" and g["encode"]["sonlu"] and g["encode"]["boyut"] == [16, 768])
    # sonrasi: H01 offe_k8_s0 metrics.json'ının köprü alanları (H01 ekleri çıkarılır) → geçici kopya
    h01 = vkos.kosum_bul("H01_setfit_emrecan_offe_k8", 0)
    kopru = {kk_: v for kk_, v in vkos.metrics(h01).items() if kk_ != "kart" and not kk_.startswith("govde_")}
    son = {}
    for secim, d in (("kmeans", "km_offenseval_tr_k8_s0"), ("ilk_k", "ilk_offenseval_tr_k8_s0")):
        out = gecici / d / "metrics.json"
        out.write_text(json.dumps(kopru, ensure_ascii=False), encoding="utf-8")
        ids = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
        f = KSHOT / "offenseval_tr_k8_s0.json"
        kay = json.loads(f.read_text(encoding="utf-8")) if secim == "kmeans" else None
        sha = hashlib.sha256(f.read_bytes()).hexdigest() if kay else ""
        h02r = vkos.kosum_bul("H02_setfit_mmpnet_kmeans_offe_k8", 0)
        ref = ({"tur": "H02", "run": h02r, "sha": vkos.metrics(h02r)["secim_sha256"]} if kay
               else {"tur": "H01", "run": h01})
        durum = {"ids": ids, "gecerli": True, "n_sinif": 2, "ort_uz": sum(len(idx[i]) for i in ids) / len(ids)}
        ek = vk.sonrasi(out, durum, "offenseval_tr", 8, 0, secim, f, kay, sha, ref, m)
        son[secim] = {kk_: ek[kk_] for kk_ in ek if not kk_.startswith("govde_")}
    R["sonrasi"] = son
    s1, s2 = son["kmeans"], son["ilk_k"]
    ok &= (s1["kshot_ayni_H02"] == 1 and s1["secim_sha_H02_ayni"] == 1 and s1["kshot_ayni_ebeveyn"] == 0 and s1["kshot_gecerli"] == 1
           and s1["n_train_tutarli"] == 1 and s1["secim_dosyasi"] == "varyantlar/H02_kmeans/kshot/offenseval_tr_k8_s0.json"
           and s2["kshot_ayni_H01"] == 1 and s2["kshot_ayni_ebeveyn"] == 1 and s2["metrik_ayni_H01"] == 1)
    # (s2 metrik_ayni_H01 = 1 burada yapay: kopya H01'in kendi metrikleri; yalnız alanın hesaplandığını gösterir)

    # 6) kuyruk birebirliği
    jq = ortak.WS / "kuyruk" / "k4-t2-H04.jsonl"
    if jq.exists():
        Q = [json.loads(l) for l in jq.read_text(encoding="utf-8").splitlines() if l.strip()]
        H1 = {}
        for ad in ("k4-t1-H01-p01", "k4-t1-H01-p02"):
            for l in (ortak.WS / "kuyruk" / f"{ad}.jsonl").read_text(encoding="utf-8").splitlines():
                j = json.loads(l)
                H1[j["varyant"], j["seed"]] = j
        kr = [q for q in Q if q["varyant"] == "kontrol_H04_ilkk_offe_k8"]
        h1 = H1[("H01_setfit_emrecan_offe_k8", "0")]
        kom = kr[0]["komut"]
        R["kuyruk"] = {"satir": len(Q), "asama": {a: sum(1 for q in Q if q["asama"] == a) for a in (1, 2, 3)},
                       "kontrol_komut_H01_birebir": kom[:2] == [h1["komut"][0], "varyantlar/H04_emrecan_h02sec/varyant_kos.py"]
                       and kom[2:4] == ["--secim", "ilk_k"] and kom[4:] == h1["komut"][2:],
                       "kontrol_alanlar_H01_ayni": all(kr[0][a] == h1[a] for a in ("zaman_siniri_dk", "kural", "gpu_zorunlu", "seed")),
                       "kontrol_ebeveyn": kr[0]["ebeveyn"]}
        izg = [q for q in Q if q["asama"] in (2, 3)]
        bozuk_s = []
        for q in izg:
            h = H1[(q["varyant"].replace("H04_setfit_emrecan_h02sec_", "H01_setfit_emrecan_"), q["seed"])]
            if not (q["komut"][2:4] == ["--secim", "kmeans"] and q["komut"][4:] == h["komut"][2:]):
                bozuk_s.append((q["varyant"], q["seed"]))
        R["kuyruk"]["izgara_H01_birebir_bozuk"] = bozuk_s
        R["kuyruk"]["izgara_tekil"] = len({(q["varyant"], q["seed"]) for q in izg})
        ok &= (R["kuyruk"]["kontrol_komut_H01_birebir"] and R["kuyruk"]["kontrol_alanlar_H01_ayni"] and not bozuk_s
               and R["kuyruk"]["izgara_tekil"] == 50 and R["kuyruk"]["asama"] == {1: 2, 2: 8, 3: 42})
    else:
        R["kuyruk"] = "kuyruk dosyası yok (henüz yazılmadı)"

    R["kshot_dizini_degismedi"] = dizin_sha() == once
    R["cuda_baslatilmadi"] = not torch.cuda.is_initialized()
    ok &= R["kshot_dizini_degismedi"] and R["cuda_baslatilmadi"]
    print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
    print("KONTROL:", "GEÇTİ" if ok else "BAŞARISIZ")
    shutil.rmtree(bozuk, ignore_errors=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
