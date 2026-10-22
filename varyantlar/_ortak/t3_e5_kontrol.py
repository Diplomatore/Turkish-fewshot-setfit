# -*- coding: utf-8 -*-
"""
t3_e5_kontrol.py — H05a / H05b (e5 gövdesi + "query: " öneki + H02 seçimi) sarmalayıcılarının ORTAK CPU kontrolü.
Eğitim YOK, GPU'ya HİÇ dokunulmaz (cpu_durdurucu; sonda torch.cuda.is_initialized() == False). H04 koşumlarına BAKILMAZ
(H05a'nın H04 karşılaştırması sonrasi() testinde H02 koşumu VEKİL verilerek sınanır).

 1) argparse (allow_abbrev=False): --govde varsayılanı e5, --onek varsayılanı ""; "--k" köprüde kalır; "query: " (boşluklu) argüman bütün.
 2) 50/50 (set,k,seed), --govde e5 --onek "query: ": gerçek rakip_kos.main() model yüklemesine kadar → modele gidecek id'ler =
    H02 dosyası = H02 koşumunun kshot_ids.json'ı (sıra dahil); dosya sha = H02 secim_sha256; eğitim metinlerinin TAMAMI "query: "
    + özgün metin; val / val_fewshot metinlerinin TAMAMI "query: " + özgün metin (id, etiket, sıra aynı); çözülen gövde yolu e5@d1287505.
 3) KONTROL kipi (--govde <ebeveyn gövdesi> --onek ""): metinler özgün metinle bit-bit aynı, gövde yolu ebeveyn pini, id'ler = H02.
 4) Negatif: --govde/--model uyuşmazlığı → ret; TTC → ret.
 5) e5 CPU: köprünün çözdüğü yoldan SetFitModel (device="cpu"): modüller Transformer,Pooling,Normalize; XLM-R tokenizer, sözlük
    250002; param ∈ [2.70e8, 2.85e8]; max_seq_length 256; gömme normu ≈ 1 (Normalize); önekli metnin ilk belirteçleri "query:" verir.
 6) Gözlemciler: setfit.Trainer (eğitim YOK, yalnız kurulum) train_dataset metinleri + predict_proba girdileri yakalanır →
    onek_uygulandi = 1 (önekli), 0 (öneksiz); çift önek yakalanır.
 7) sonrasi(): ebeveyn H02 koşumunun köprü-alanlı metrics kopyası + preds_val kopyası; preds uzunluk_kar özgün, uzunluk_kar_girdi = +7.
 8) Kuyruk (varsa).
"""
import hashlib
import importlib.util
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cpu_durdurucu as kc  # noqa: E402
import ortak  # noqa: E402
import t3_ortak as t3  # noqa: E402
import varyant_kosum as vkos  # noqa: E402

WS = ortak.WS
E5 = "intfloat/multilingual-e5-base"
E5_SHA = "d128750597153bb5987e10b1c3493a34e5a4502a"
ONEK = "query: "
H02_KSHOT = WS / "varyantlar" / "H02_kmeans" / "kshot"
SETLER, KLAR, SEEDLER = ("offenseval_tr", "tsatweets"), (2, 4, 8, 16, 32), range(5)


def argv(model, set_adi, k, seed, out, govde, onek):
    return ["--govde", govde, "--onek", onek, "--yontem", "setfit", "--model", model, "--set", set_adi, "--k", str(k),
            "--max-len", "256", "--seed", str(seed), "--out", str(out)]


def bolme_oku(set_adi, ad):
    with open(WS / "data" / set_adi / f"{ad}.jsonl", encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def dizin_sha(d):
    return {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(Path(d).glob("*.json"))}


def kontrol(betik: Path, kart: str, kontrol_govde: str, kontrol_model: str, kontrol_pin: str, kuyruk_adi: str):
    import torch
    torch.set_num_threads(4)
    gecici = Path(sys.argv[1])
    gecici.mkdir(parents=True, exist_ok=True)
    ok, R = True, {}
    once = dizin_sha(H02_KSHOT)
    BETIK = str(betik)

    # 1) argparse
    spec = importlib.util.spec_from_file_location(f"{kart}_vk", BETIK)
    vk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vk)
    o, kal = ortak.argv_ayir(vk.parser(), ["--yontem", "setfit", "--k", "8", "--seed", "0"])
    o2, kal2 = ortak.argv_ayir(vk.parser(), ["--onek", ONEK, "--k", "8", "--go", "x"])
    R["argparse"] = {"govde_varsayilan": o.govde, "onek_varsayilan": repr(o.onek), "k_kalanda": kal[kal.index("--k") + 1] == "8",
                     "onek_butun": o2.onek == ONEK, "kisaltma_yutulmadi": "--go" in kal2 and o2.govde == "e5"}
    ok &= o.govde == "e5" and o.onek == "" and R["argparse"]["k_kalanda"] and R["argparse"]["onek_butun"] and R["argparse"]["kisaltma_yutulmadi"]

    # 2) 50/50 e5 + önek
    ham = {st: {b: {r["id"]: r for r in bolme_oku(st, b)} for b in ("train", "val", "val_fewshot")} for st in SETLER}
    gecmeyen, yol_e5 = [], None
    for st in SETLER:
        kisa = ortak.SET_KISA[st]
        for k in KLAR:
            for s in SEEDLER:
                out = gecici / f"e5_{st}_k{k}_s{s}" / "metrics.json"
                y = kc.calistir(BETIK, argv(E5, st, k, s, out, "e5", ONEK))
                ids = [r["id"] for r in y["tr"]]
                h02 = vkos.kosum_bul(f"H02_setfit_mmpnet_kmeans_{kisa}_k{k}", s)
                f = H02_KSHOT / f"{st}_k{k}_s{s}.json"
                kd = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
                tr_ok = all(t == ONEK + ham[st]["train"][i]["text"] for t, i in zip(y["tr_text"], ids)) and len(y["tr_text"]) == len(ids)
                ev_ok = True
                for ad, b in (("val", "val"), ("valfs", "val_fewshot")):
                    rows = y["deg"][ad]
                    ev_ok &= len(rows) == len(ham[st][b]) and all(
                        r["text"] == ONEK + ham[st][b][r["id"]]["text"] and r["label"] == ham[st][b][r["id"]]["label"] for r in rows)
                c = (ids == vkos.kshot_ids(h02) == json.loads(f.read_text(encoding="utf-8"))["ids"] == kd
                     and hashlib.sha256(f.read_bytes()).hexdigest() == vkos.metrics(h02)["secim_sha256"]
                     and tr_ok and ev_ok and E5_SHA in str(y["yol"]) and "multilingual-e5-base" in str(y["yol"]))
                yol_e5 = y["yol"]
                if not c:
                    gecmeyen.append(f"{st}_k{k}_s{s}")
    R["e5_onek_50"] = {"gecen": 50 - len(gecmeyen), "gecmeyen": gecmeyen}
    ok &= not gecmeyen

    # 3) kontrol kipi (ebeveyn gövdesi, öneksiz) — OffE k=8 s0 (kuyruk satırı) + TSAT k=2 s0
    R["kontrol_kipi"] = []
    for st, k, s in (("offenseval_tr", 8, 0), ("tsatweets", 2, 0)):
        out = gecici / f"kontrol_{st}_k{k}_s{s}" / "metrics.json"
        y = kc.calistir(BETIK, argv(kontrol_model, st, k, s, out, kontrol_govde, ""))
        ids = [r["id"] for r in y["tr"]]
        h02 = vkos.kosum_bul(f"H02_setfit_mmpnet_kmeans_{ortak.SET_KISA[st]}_k{k}", s)
        r = {"hucre": f"{st}_k{k}_s{s}", "id_H02_ayni": ids == vkos.kshot_ids(h02),
             "metin_ozgun": all(t == ham[st]["train"][i]["text"] for t, i in zip(y["tr_text"], ids))
             and all(rr["text"] == ham[st]["val"][rr["id"]]["text"] for rr in y["deg"]["val"])
             and all(rr["text"] == ham[st]["val_fewshot"][rr["id"]]["text"] for rr in y["deg"]["valfs"]),
             "yol_pin": kontrol_pin in str(y["yol"])}
        R["kontrol_kipi"].append(r)
        ok &= r["id_H02_ayni"] and r["metin_ozgun"] and r["yol_pin"]

    # 4) negatifler
    neg = {}
    for ad, aa in (("govde_model_uyusmaz", argv(kontrol_model, "tsatweets", 2, 0, gecici / "neg1" / "metrics.json", "e5", ONEK)),
                   ("ttc", argv(E5, "ttc3600", 2, 0, gecici / "neg2" / "metrics.json", "e5", ONEK))):
        try:
            kc.calistir(BETIK, aa)
            neg[ad] = "REDDEDİLMEDİ"
        except SystemExit as e:
            neg[ad] = f"ret: {str(e)[:110]}"
    R["negatif"] = neg
    ok &= all(v.startswith("ret") for v in neg.values())

    # 5) e5 CPU yükleme (köprünün çözdüğü yol)
    kc.geri_al()
    import setfit.data as sd
    sd.create_samples = sd._asil_create_samples
    vkm = sys.modules["varyant_kos"]
    import numpy as np
    from setfit import SetFitModel
    m = SetFitModel.from_pretrained(yol_e5, device="cpu")
    m.model_body.max_seq_length = 256
    am = m.model_body[0].auto_model
    am.get_input_embeddings().weight.requires_grad_(False)
    am.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    g = t3.govde_ozellikleri(m)
    g["param_sayisi"] = int(sum(p.numel() for p in m.model_body.parameters()))
    g["cihaz"] = str(next(m.model_body.parameters()).device)
    tok = m.model_body[0].tokenizer
    g["onek_belirtecleri"] = tok.convert_ids_to_tokens(tok(ONEK + "merhaba dünya")["input_ids"])[:5]
    kk = json.loads((H02_KSHOT / "offenseval_tr_k8_s0.json").read_text(encoding="utf-8"))["ids"]
    metin = [ONEK + ham["offenseval_tr"]["train"][i]["text"] for i in kk]
    E = m.model_body.encode(metin, convert_to_numpy=True)
    g["encode"] = {"n": len(metin), "boyut": list(E.shape), "sonlu": bool(np.isfinite(E).all()),
                   "norm_min": round(float(np.linalg.norm(E, axis=1).min()), 5), "norm_max": round(float(np.linalg.norm(E, axis=1).max()), 5)}
    R["e5_cpu"] = g
    ok &= (g["govde_moduller"] == "Transformer,Pooling,Normalize" and g["govde_normalize"] == 1 and g["govde_sozluk"] == 250002
           and g["govde_tokenizer"].startswith("XLMRoberta") and 2.70e8 <= g["param_sayisi"] <= 2.85e8 and g["govde_max_seq_length"] == 256
           and g["govde_havuzlama"] == "mean" and g["govde_gomme_donuk"] == 1 and g["cihaz"] == "cpu" and g["encode"]["sonlu"]
           and g["encode"]["boyut"] == [16, 768] and abs(g["encode"]["norm_min"] - 1) < 1e-4 and abs(g["encode"]["norm_max"] - 1) < 1e-4
           and tok.convert_tokens_to_string(g["onek_belirtecleri"][1:4]).strip() == ONEK.strip())   # XLM-R: "▁que","ry",":"

    # 6) gözlemciler (Trainer kurulumu — eğitim YOK; baş CPU'da elle fit; predict_proba)
    import setfit
    asil_fp, asil_init, asil_pp = (setfit.SetFitModel.__dict__.get("from_pretrained"), setfit.Trainer.__init__,
                                   setfit.SetFitModel.predict_proba)
    gz = {}
    for onek in (ONEK, ""):
        yak = t3.gozlemci_kur()
        tr_ids = kk
        tr_text = [t3.onek_uygula(ham["offenseval_tr"]["train"][i]["text"], onek) for i in tr_ids]
        tr_y = [int(ham["offenseval_tr"]["train"][i]["label"]) for i in tr_ids]
        from datasets import Dataset
        setfit.Trainer(model=m, args=setfit.TrainingArguments(output_dir=str(gecici / "tr"), report_to="none"),
                       train_dataset=Dataset.from_dict({"text": tr_text, "label": tr_y}))
        m.model_head.fit(m.model_body.encode(tr_text, convert_to_numpy=True), tr_y)
        vrows = bolme_oku("offenseval_tr", "val_fewshot")[:20]
        m.predict_proba([t3.onek_uygula(r["text"], onek) for r in vrows], batch_size=32, as_numpy=True)
        gz[repr(onek)] = t3.onek_ozeti(yak, onek, len(tr_ids), len(vrows))
        yak["egitim_metin"] = [ONEK + t for t in yak["egitim_metin"]]
        gz[repr(onek) + "_cift_onek_sinamasi"] = t3.onek_ozeti(yak, ONEK, len(tr_ids), len(vrows))["onek_cift"]
        setfit.SetFitModel.predict_proba = asil_pp
        setfit.Trainer.__init__ = asil_init
        if asil_fp is not None:
            setfit.SetFitModel.from_pretrained = asil_fp
    R["gozlemci"] = gz
    ok &= (gz[repr(ONEK)]["onek_uygulandi"] == 1 and gz[repr("")]["onek_uygulandi"] == 0 and gz[repr(ONEK) + "_cift_onek_sinamasi"] == 1
           and gz[repr(ONEK)]["onek_n_egitim_metin"] == 16 and gz[repr(ONEK)]["onek_n_cikarim_metin"] == 20)

    # 7) sonrasi (ebeveyn karşılaştırması H02 koşumu VEKİL ile — H04 runs/ okunmaz)
    h02 = vkos.kosum_bul("H02_setfit_mmpnet_kmeans_offe_k8", 0)
    h02m = vkos.metrics(h02)
    h02_alan = {"kart", "secim", "secim_dosyasi", "secim_sha256", "havuz_boyutu_sinif", "kshot_gecerli", "kshot_ayni_ebeveyn",
                "kshot_ebeveynden_farkli_id", "kshot_ebeveyn_run", "kshot_ort_uzunluk_kar", "secim_bos_kume_doldurma"}
    out = gecici / "e5_offenseval_tr_k8_s0" / "metrics.json"
    out.write_text(json.dumps({kk_: v for kk_, v in h02m.items() if kk_ not in h02_alan}, ensure_ascii=False), encoding="utf-8")
    shutil.copy(h02 / "preds_val.jsonl", out.parent / "preds_val.jsonl")
    ids = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    preds = [json.loads(l) for l in (h02 / "preds_val.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    kayit = {b: {i: (r["text"], ONEK + r["text"]) for i, r in ham["offenseval_tr"][b].items()} for b in ("val", "val_fewshot")}
    yak = {"model": m, "egitim_metin": [ONEK + ham["offenseval_tr"]["train"][i]["text"] for i in ids],
           "cikarim_metin": [ONEK + ham["offenseval_tr"][p["bolme"]][p["id"]]["text"] for p in preds], "n_predict": 2}

    class O:
        govde, onek = "e5", ONEK

    f = H02_KSHOT / "offenseval_tr_k8_s0.json"
    sha = hashlib.sha256(f.read_bytes()).hexdigest()
    durum = {"ids": ids, "gecerli": True, "n_sinif": 2}
    if kart == "H05a":
        asil_k = vkm.EBEVEYN_KALIP
        vkm.EBEVEYN_KALIP = "H02_setfit_mmpnet_kmeans_{kisa}_k{k}"            # VEKİL (H04 koşumlarına bakılmaz)
        try:
            ek = vkm.sonrasi(out, durum, "offenseval_tr", "offe", 8, 0, O, f, sha, h02, h02m["secim_sha256"], yak, kayit, E5_SHA)
        finally:
            vkm.EBEVEYN_KALIP = asil_k
    else:
        ek = vkm.sonrasi(out, durum, "offenseval_tr", 8, 0, O, f, sha, h02, h02m["secim_sha256"], yak, kayit, E5_SHA)
    R["sonrasi"] = {kk_: ek[kk_] for kk_ in ek if not kk_.startswith("govde_")}
    p2 = [json.loads(l) for l in (out.parent / "preds_val.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    uz_ok = all(a["uzunluk_kar"] == b["uzunluk_kar"] and a["uzunluk_kar_girdi"] == b["uzunluk_kar"] + len(ONEK) for a, b in zip(p2, preds))
    R["sonrasi"]["preds_uzunluk_ozgun"] = uz_ok
    ok &= (ek["onek_uygulandi"] == 1 and ek["onek_cift"] == 0 and ek["kshot_ayni_H02"] == 1 and ek["secim_sha_H02_ayni"] == 1
           and ek["kshot_gecerli"] == 1 and ek["n_train_tutarli"] == 1 and ek["govde_normalize"] == 1 and uz_ok
           and ek["kshot_ort_uzunluk_kar"] == h02m["kshot_ort_uzunluk_kar"])

    # 8) kuyruk
    jq = WS / "kuyruk" / f"{kuyruk_adi}.jsonl"
    if jq.exists():
        Q = [json.loads(l) for l in jq.read_text(encoding="utf-8").splitlines() if l.strip()]
        izg = [q for q in Q if q["asama"] in (2, 3)]
        R["kuyruk"] = {"satir": len(Q), "asama": {a: sum(1 for q in Q if q["asama"] == a) for a in (1, 2, 3)},
                       "izgara_tekil": len({(q["varyant"], q["seed"]) for q in izg}),
                       "izgara_onek": all(q["komut"][q["komut"].index("--onek") + 1] == ONEK and
                                          q["komut"][q["komut"].index("--govde") + 1] == "e5" for q in izg)}
        ok &= R["kuyruk"]["izgara_tekil"] == 50 and R["kuyruk"]["asama"] == {1: 2, 2: 8, 3: 42} and R["kuyruk"]["izgara_onek"]
    else:
        R["kuyruk"] = "kuyruk dosyası yok"

    R["h02_kshot_degismedi"] = dizin_sha(H02_KSHOT) == once
    R["cuda_baslatilmadi"] = not torch.cuda.is_initialized()
    ok &= R["h02_kshot_degismedi"] and R["cuda_baslatilmadi"]
    print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
    print("KONTROL:", "GEÇTİ" if ok else "BAŞARISIZ")
    return 0 if ok else 1
