#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""k5_ttc_kontrol_cpu.py — K5 TTC sarmalayıcılarının (varyantlar/K5_H04_ttc, varyantlar/K5_H06a_ttc) GPU'suz kontrolü. Eğitim YOK.
GPU'ya HİÇ dokunulmaz (cpu_durdurucu: torch.cuda saf Python düzeyinde; sonda torch.cuda.is_initialized() == False). 2 iş parçacığı.
TTC baseline koşumlarına BAKILMAZ: sarmalayıcının kök-baseline araması (varyant_kosum.kosum_bul) geçici klasördeki SAHTE bir baseline
koşumuna yönlendirilir (kshot_ids = create_samples(df,k,seed), metrik sentetik). TTC test dosyası açılmaz (open() izlenir).
  env/.venv/Scripts/python.exe scripts/k5_ttc_kontrol_cpu.py <geçici_klasör>

 1) argparse: allow_abbrev=False — "--k" köprüye kalır; "--kshot X" kısaltması --kshot-dizin'e yutulmaz; varsayılanlar (kmeans, bu klasörün kshot/'u).
 2) 25/25 × 2 aday: sarmalayıcı → gerçek rakip_kos.main() model yüklemesine kadar; modele gidecek id listesi = seçim dosyası (sıra dahil) =
    kshot_ids.json; çözülen gövde yolu pinli emrecan@7e10e2fb; val = valfs = 340 belge; hiçbir test.jsonl açılmadı.
 3) Kontrol kipi (--secim ilk_k, gövde mmpnet, TTC k=2 s0): id'ler = create_samples(df,2,0) (sıra dahil) = kök baseline'ın örnekleyicisi;
    gövde yolu mmpnet@4328cf26.
 4) Negatifler (eğitimden/kshot_ids.json yazımından ÖNCE ret): K4 seti (offenseval_tr), kmeans+mmpnet, ilk_k+emrecan, _ozet'le uyuşmayan
    dosya, öteki adayın seçim dizini (gömme kaynağı yanlış), test.jsonl okuma girişimi (koruma, dosya açılmadan).
 5) sonrasi(): sahte köprü metrics + sahte baseline ile alanların hesaplanması (plasebo/kontrol bayrakları, gömme bayrağı, n_train_tutarli).
 6) Konfigürasyon eşitliği: K5 sarmalayıcısı ↔ K4 sarmalayıcısı sabitleri (GOVDE, GOVDE_SHA, HAVUZ_CARPAN) ve seçici/yakalayıcı/gövde
    fonksiyonlarının AST eşitliği (docstring hariç); seçim kodu (H02 sec.py, H06a sec_emrecan.py) ve köprü (rakip_kos.py) sha256 kaydı.
 7) Kuyruk (varsa): K5 satırları K4 satırlarına göre yalnız betik yolu + --set (kontrol satırında ek olarak --secim ilk_k + --model mmpnet).
"""
import ast
import builtins
import hashlib
import importlib.util
import inspect
import json
import os
import shutil
import sys
import textwrap
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "2"
WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "varyantlar" / "_ortak"))
import cpu_durdurucu as kc  # noqa: E402
import ortak  # noqa: E402
import varyant_kosum as vkos  # noqa: E402

EMRECAN, EM_SHA = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr", "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"
MMPNET, MM_SHA = ortak.M_MMPNET, "4328cf26390c98c5e3c738b4460a05b95f4911f5"
KLAR, SEEDLER = (2, 4, 8, 16, 32), range(5)
ADAY = {
    "H04": {"betik": WS / "varyantlar" / "K5_H04_ttc" / "varyant_kos.py", "k4": WS / "varyantlar" / "H04_emrecan_h02sec" / "varyant_kos.py",
            "kshot": WS / "varyantlar" / "K5_H04_ttc" / "kshot", "secim_ek": ["--secim", "kmeans"], "gomme_bayrak": "secim_gomme_mmpnet",
            "k4_kuyruk": ["k4-t2-H04"], "k4_onek": "H04_setfit_emrecan_h02sec_",
            "fonk": ["create_samples_yamala", "model_yakalayici_kur", "govde_ozellikleri"]},
    "H06a": {"betik": WS / "varyantlar" / "K5_H06a_ttc" / "varyant_kos.py", "k4": WS / "varyantlar" / "H06a_emrecan_emsec" / "varyant_kos.py",
             "kshot": WS / "varyantlar" / "K5_H06a_ttc" / "kshot", "secim_ek": [], "gomme_bayrak": "secim_gomme_emrecan",
             "k4_kuyruk": ["k4-t3-H06a"], "k4_onek": "H06a_setfit_emrecan_emsec_", "fonk": ["secim_gomme_adi"]},
}
ACILAN = []


def argv(k, seed, out, model=EMRECAN, set_adi="ttc3600", ek=()):
    return list(ek) + ["--yontem", "setfit", "--model", model, "--set", set_adi, "--k", str(k), "--max-len", "256",
                       "--seed", str(seed), "--out", str(out)]


def modul(yol, ad):
    spec = importlib.util.spec_from_file_location(ad, yol)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def govde_ast(f):
    t = ast.parse(textwrap.dedent(inspect.getsource(f))).body[0]
    if t.body and isinstance(t.body[0], ast.Expr) and isinstance(getattr(t.body[0], "value", None), ast.Constant):
        t.body = t.body[1:]
    return ast.dump(t.body and ast.Module(body=t.body, type_ignores=[]))


def dizin_sha(d):
    return {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(Path(d).glob("*.json"))}


def main():
    gecici = Path(sys.argv[1]).resolve()
    assert WS not in gecici.parents, "geçici klasör WS dışında olmalı"
    gecici.mkdir(parents=True, exist_ok=True)
    import torch
    torch.set_num_threads(2)
    import pandas as pd
    from setfit.data import create_samples
    df = pd.DataFrame(json.loads(l) for l in (WS / "data" / "ttc3600" / "train.jsonl").read_text(encoding="utf-8").splitlines() if l.strip())

    # sahte baseline koşumları (TTC baseline'a BAKILMAZ)
    sahte = {}
    for k in KLAR:
        for s in SEEDLER:
            d = gecici / "sahte_eb" / f"SAHTE_baseline_setfit_mmpnet_ttc_k{k}_s{s}"
            d.mkdir(parents=True, exist_ok=True)
            (d / "kshot_ids.json").write_text(json.dumps({"ids": list(create_samples(df, k, s)["id"])}), encoding="utf-8")
            (d / "metrics.json").write_text(json.dumps({"valfs_macro_f1": 0.111, "val_macro_f1": 0.111}), encoding="utf-8")
            sahte[(f"baseline_setfit_mmpnet_ttc_k{k}", s)] = d
    asil_bul = vkos.kosum_bul
    vkos.kosum_bul = lambda varyant, seed: sahte[(varyant, int(seed))]

    gercek_open = builtins.open

    def izli_open(yol, *a, **kw):
        ACILAN.append(str(yol).replace("\\", "/"))
        return gercek_open(yol, *a, **kw)

    builtins.open = izli_open
    ok, R = True, {}
    once = {ad: dizin_sha(A["kshot"]) for ad, A in ADAY.items()}
    for ad, A in ADAY.items():
        r = {}
        vk = modul(A["betik"], f"k5_{ad}")
        # 1) argparse
        o, kal = ortak.argv_ayir(vk.parser(), ["--yontem", "setfit", "--k", "8", "--seed", "0"])
        o2, kal2 = ortak.argv_ayir(vk.parser(), ["--kshot", "X", "--k", "8"])
        r["argparse"] = {"k_kalanda": kal[kal.index("--k") + 1] == "8", "varsayilan_dizin": Path(o.kshot_dizin) == A["kshot"],
                         "varsayilan_secim_kmeans": o.secim == "kmeans", "kisaltma_yutulmadi": "--kshot" in kal2 and Path(o2.kshot_dizin) == A["kshot"]}
        ok &= all(r["argparse"].values())
        # 2) 25/25 veri akışı
        gecmeyen, yol = [], None
        n0 = len(ACILAN)
        for k in KLAR:
            for s in SEEDLER:
                out = gecici / ad / f"v_k{k}_s{s}" / "metrics.json"
                y = kc.calistir(str(A["betik"]), argv(k, s, out, ek=A["secim_ek"]))
                ids = [x["id"] for x in y["tr"]]
                f = A["kshot"] / f"ttc3600_k{k}_s{s}.json"
                dosya = json.loads(f.read_text(encoding="utf-8"))
                kd = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
                yol = y["yol"]
                c = (ids == dosya["ids"] == kd and EM_SHA in str(yol) and len(y["deg"]["val"]) == 340 and len(y["deg"]["valfs"]) == 340
                     and len(ids) == 6 * k and [int(x["label"]) for x in y["tr"]] == [int(c_) for c_ in dosya["sinif_sirasi"] for _ in range(k)])
                if not c:
                    gecmeyen.append(f.name)
        test_acildi = [p for p in ACILAN[n0:] if p.endswith("ttc3600/test.jsonl")]
        r["veri_akisi_25"] = {"gecen": 25 - len(gecmeyen), "gecmeyen": gecmeyen, "test_jsonl_acildi": test_acildi,
                              "govde_yolu_pin": EM_SHA in str(yol)}
        ok &= not gecmeyen and not test_acildi
        # 3) kontrol kipi
        out = gecici / ad / "kontrol_k2_s0" / "metrics.json"
        y = kc.calistir(str(A["betik"]), argv(2, 0, out, model=MMPNET, ek=["--secim", "ilk_k"]))
        r["kontrol_kipi"] = {"id_create_samples_ayni": [x["id"] for x in y["tr"]] == list(create_samples(df, 2, 0)["id"]),
                             "govde_yolu_mmpnet_pin": MM_SHA in str(y["yol"])}
        ok &= all(r["kontrol_kipi"].values())
        # 4) negatifler
        neg = {}
        bozuk = gecici / ad / "bozuk_kshot"
        bozuk.mkdir(parents=True, exist_ok=True)
        shutil.copy(A["kshot"] / "_ozet.json", bozuk / "_ozet.json")
        (bozuk / "ttc3600_k8_s0.json").write_bytes((A["kshot"] / "ttc3600_k8_s0.json").read_bytes() + b"\n")
        oteki = [x for x in ADAY if x != ad][0]
        vakalar = {"k4_seti": argv(8, 0, gecici / ad / "n1" / "metrics.json", set_adi="offenseval_tr", ek=A["secim_ek"]),
                   "kmeans_mmpnet": argv(8, 0, gecici / ad / "n2" / "metrics.json", model=MMPNET, ek=A["secim_ek"]),
                   "ilkk_emrecan": argv(8, 0, gecici / ad / "n3" / "metrics.json", ek=["--secim", "ilk_k"]),
                   "ozet_uyusmaz": argv(8, 0, gecici / ad / "n4" / "metrics.json", ek=A["secim_ek"] + ["--kshot-dizin", str(bozuk)]),
                   "oteki_aday_dizini": argv(8, 0, gecici / ad / "n5" / "metrics.json", ek=A["secim_ek"] + ["--kshot-dizin", str(ADAY[oteki]["kshot"])])}
        for n, aa in vakalar.items():
            try:
                kc.calistir(str(A["betik"]), aa)
                neg[n] = "REDDEDİLMEDİ"
            except SystemExit as e:
                yazildi = (gecici / ad / f"n{list(vakalar).index(n) + 1}" / "kshot_ids.json").exists()
                neg[n] = f"ret{' (kshot_ids YAZILDI!)' if yazildi else ''}: {str(e)[:100]}"

        class _RK:
            @staticmethod
            def oku_jsonl(yol):
                raise AssertionError("asıl okuyucu çağrılmamalıydı")
        rk = _RK()
        vk.test_kilidi_kur(rk)
        try:
            rk.oku_jsonl(WS / "data" / "ttc3600" / "test.jsonl")
            neg["test_okuma"] = "REDDEDİLMEDİ"
        except SystemExit as e:
            neg["test_okuma"] = f"ret: {str(e)[:80]}"
        r["negatif"] = neg
        ok &= all(v.startswith("ret") and "YAZILDI" not in v for v in neg.values())
        R[ad] = r

    # 5) sonrasi() — gövde CPU'da bir kez yüklenir
    kc.geri_al()
    from setfit import SetFitModel
    sys.path.insert(0, str(WS / "varyantlar" / "_ortak"))
    import t3_ortak as t3
    from huggingface_hub import snapshot_download
    p_em = snapshot_download(EMRECAN, revision=EM_SHA, local_files_only=True, allow_patterns=["*.json", "*.txt", "*.model", "*.safetensors"])
    m = SetFitModel.from_pretrained(p_em, device="cpu")
    m.model_body.max_seq_length = 256
    am = m.model_body[0].auto_model
    am.get_input_embeddings().weight.requires_grad_(False)
    am.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    g = t3.govde_ozellikleri(m)
    g["param_sayisi"] = sum(p.numel() for p in m.model_body.parameters())
    R["govde_cpu"] = g
    ok &= g["govde_sozluk"] == 32000 and g["govde_max_seq_length"] == 256 and g["govde_gomme_donuk"] == 1 and 1.10e8 <= g["param_sayisi"] <= 1.12e8
    for ad, A in ADAY.items():
        vkm = modul(A["betik"], f"k5s_{ad}")
        res = {}
        for kip in ("kmeans", "ilk_k"):
            k, s = 8, 1
            out = gecici / ad / f"sonrasi_{kip}" / "metrics.json"
            out.parent.mkdir(parents=True, exist_ok=True)
            if kip == "kmeans":
                f = A["kshot"] / f"ttc3600_k{k}_s{s}.json"
                kay = json.loads(f.read_text(encoding="utf-8"))
                sha = hashlib.sha256(f.read_bytes()).hexdigest()
                ids, valfs = kay["ids"], 0.5
            else:
                f, kay, sha = A["kshot"] / f"ttc3600_k{k}_s{s}.json", None, ""
                ids, valfs = list(create_samples(df, k, s)["id"]), 0.111          # sahte baseline ile aynı → metrik_ayni_EB = 1
            (out.parent / "kshot_ids.json").write_text(json.dumps({"ids": ids}), encoding="utf-8")
            out.write_text(json.dumps({"valfs_macro_f1": valfs, "val_macro_f1": valfs, "n_train": 6 * k}), encoding="utf-8")
            eb = sahte[(f"baseline_setfit_mmpnet_ttc_k{k}", s)]
            durum = {"ids": ids, "gecerli": True, "n_sinif": 6, "ort_uz": 1.0}
            if ad == "H04":
                ek = vkm.sonrasi(out, durum, "ttc3600", k, s, kip, f, kay, sha, eb, m)
            else:
                ek = vkm.sonrasi(out, durum, "ttc3600", k, s, kip, f, kay, sha, eb, {"model": m})
            res[kip] = {kk: v for kk, v in ek.items() if not kk.startswith("govde_")}
        R[ad]["sonrasi"] = res
        km, ik = res["kmeans"], res["ilk_k"]
        ok &= (km[A["gomme_bayrak"]] == 1 and km["secim_sha_ozet_ayni"] == 1 and km["kshot_gecerli"] == 1 and km["n_train_tutarli"] == 1
               and km["plasebo_metrik_ayni_EB"] == 0 and km["kshot_ayni_ebeveyn"] == 0 and km["k5"] == "ttc_val_dogrulama"
               and ik["metrik_ayni_EB"] == 1 and ik["kshot_ayni_EB"] == 1 and ik["kshot_ayni_ebeveyn"] == 1 and "test_" not in "".join(ek))

    # 6) konfigürasyon eşitliği
    for ad, A in ADAY.items():
        k5m, k4m = modul(A["betik"], f"k5e_{ad}"), modul(A["k4"], f"k4e_{ad}")
        sab = {n: (getattr(k5m, n), getattr(k4m, n)) for n in ("GOVDE", "GOVDE_SHA", "HAVUZ_CARPAN")}
        fonk = {n: govde_ast(getattr(k5m, n)) == govde_ast(getattr(k4m, n)) for n in A["fonk"]}
        r6 = {"sabitler_ayni": {n: a == b for n, (a, b) in sab.items()}, "fonksiyon_ast_ayni": fonk}
        if ad == "H06a":
            src5, src4 = inspect.getsource(k5m.main), inspect.getsource(k4m.main)
            r6["t3_cagrilari_ayni"] = all((c in src5) == (c in src4) for c in
                                          ("t3.secim_yamala(set_adi, k, seed, secim_kaydi, HAVUZ_CARPAN)", "t3.gozlemci_kur()",
                                           "rk.MODEL_SHA[GOVDE] = GOVDE_SHA"))
        R[ad]["konfig_esitligi"] = r6
        ok &= all(r6["sabitler_ayni"].values()) and all(fonk.values()) and r6.get("t3_cagrilari_ayni", True)
    R["kod_sha256"] = {str(p.relative_to(WS)).replace("\\", "/"): hashlib.sha256(p.read_bytes()).hexdigest() for p in
                       (WS / "scripts" / "rakip_kos.py", WS / "varyantlar" / "H02_kmeans" / "sec.py",
                        WS / "varyantlar" / "H06a_emrecan_emsec" / "sec_emrecan.py", WS / "varyantlar" / "_ortak" / "t3_ortak.py",
                        WS / "varyantlar" / "_ortak" / "ortak.py", WS / "varyantlar" / "_ortak" / "varyant_kosum.py",
                        ADAY["H04"]["betik"], ADAY["H06a"]["betik"], WS / "varyantlar" / "K5_H04_ttc" / "sec_ttc.py",
                        WS / "varyantlar" / "K5_H06a_ttc" / "sec_ttc.py")}

    # 7) kuyruk
    for ad, A in ADAY.items():
        jq = WS / "kuyruk" / f"k5-ttc-{ad}.jsonl"
        if not jq.exists():
            R[ad]["kuyruk"] = "kuyruk dosyası yok"
            continue
        Q = [json.loads(l) for l in jq.read_text(encoding="utf-8").splitlines() if l.strip()]
        K4 = {}
        for kad in A["k4_kuyruk"]:
            for l in (WS / "kuyruk" / f"{kad}.jsonl").read_text(encoding="utf-8").splitlines():
                j = json.loads(l)
                if j["varyant"].startswith(A["k4_onek"]) or j["varyant"].startswith("duman_"):
                    kom = j["komut"]
                    K4[(j["varyant"].startswith("duman_"), kom[kom.index("--set") + 1], int(kom[kom.index("--k") + 1]), int(j["seed"]))] = j
        fark = []
        for q in Q:
            kom = q["komut"]
            k, s = int(kom[kom.index("--k") + 1]), int(q["seed"])
            kontrol = q["varyant"].startswith("kontrol_")
            ref = K4[(q["varyant"].startswith("duman_"), "offenseval_tr" if not q["varyant"].startswith("duman_") else "tsatweets", k, s)]
            a_ = [x for x in ref["komut"][2:]]
            b_ = [x for x in kom[2:]]
            a_[a_.index("--set") + 1] = b_[b_.index("--set") + 1] = "<SET>"
            if kontrol:
                a_ = [x for x in a_ if x not in ("--secim", "kmeans")]
                b_ = [x for x in b_ if x not in ("--secim", "ilk_k")]
                a_[a_.index("--model") + 1] = b_[b_.index("--model") + 1] = "<GOVDE>"
            if a_ != b_ or kom[1] != str(A["betik"].relative_to(WS)).replace("\\", "/") or kom[kom.index("--set") + 1] != "ttc3600" \
                    or q["kural"] != ref["kural"] or q["gpu_zorunlu"] is not True:
                fark.append(q["varyant"] + f"_s{s}")
        izg = [q for q in Q if q["asama"] in (2, 3)]
        r7 = {"satir": len(Q), "asama": {a: sum(1 for q in Q if q["asama"] == a) for a in (1, 2, 3)},
              "izgara_tekil": len({(q["varyant"], q["seed"]) for q in izg}), "k4_satirina_gore_fark": fark,
              "zaman_siniri": sorted({(int(q["komut"][q["komut"].index("--k") + 1]), q["zaman_siniri_dk"]) for q in izg})}
        R[ad]["kuyruk"] = r7
        ok &= r7["izgara_tekil"] == 25 and r7["asama"] == {1: 2, 2: 4, 3: 21} and not fark

    builtins.open = gercek_open
    vkos.kosum_bul = asil_bul
    R["kshot_degismedi"] = all(dizin_sha(A["kshot"]) == once[ad] for ad, A in ADAY.items())
    R["ttc_test_acildi"] = [p for p in ACILAN if p.endswith("ttc3600/test.jsonl")]
    R["runs_okundu"] = sorted({p for p in ACILAN if "/runs/" in p})[:5]
    R["cuda_baslatilmadi"] = not torch.cuda.is_initialized()
    ok &= R["kshot_degismedi"] and not R["ttc_test_acildi"] and not R["runs_okundu"] and R["cuda_baslatilmadi"]
    print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
    print("KONTROL:", "GEÇTİ" if ok else "BAŞARISIZ")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
