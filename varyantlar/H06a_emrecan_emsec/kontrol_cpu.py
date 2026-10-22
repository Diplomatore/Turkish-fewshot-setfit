#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""H06a CPU kontrolü (eğitim yok, GPU'ya HİÇ dokunulmaz; H04 koşumlarına BAKILMAZ). WS kökünden:
  env/.venv/Scripts/python.exe varyantlar/H06a_emrecan_emsec/kontrol_cpu.py <geçici_klasör> --bagimsiz-cache <npz>

GPU koruması: cpu_durdurucu (torch.cuda saf Python düzeyinde; sonda torch.cuda.is_initialized() == False).
 1) argparse: allow_abbrev=False — "--k" köprüye kalır, "--kshot X" kısaltması --kshot-dizin'e yutulmaz; varsayılan dizin bu klasörün kshot/'u.
 2) 50/50 (set,k,seed): sarmalayıcı → gerçek rakip_kos.main() model yüklemesine kadar; modele gidecek id listesi = seçim dosyası
    (sıra dahil) = kshot_ids.json; dosya sha256 = _ozet.json; gömme alanı emrecan@7e10e2fb; çözülen gövde yolu pinli emrecan.
 3) BAĞIMSIZ yeniden üretim (kart mekanik ön koşulu): scripts/analiz_tur1_secim_ortusme.py DEĞİŞTİRİLMEDEN, kendi (21:15'te
    üretilmiş, ayrı) emrecan önbelleğiyle koşturulur; B seçimi sec.kmeans_sec çağrıları kaydedilerek id düzeyinde alınır
    (CSV çıktısı geçici klasöre yönlendirilir; sonuclar/ değişmez) → 50/50 birebir. Ayrıca yeniden üretilen CSV = sonuclar/tur1_secim_ortusme.csv.
 4) H02 ile ortak id oranı ≈ %12.8 (± 1 puan); en az bir k≥4 hücresinde seçim H02'den farklı (manipülasyon devrede).
 5) KONTROL kipi (--kshot-dizin varyantlar/H02_kmeans/kshot, OffE k=8 s0): ids = H02 koşumu; sha = H02 secim_sha256.
 6) Negatif: _ozet'le uyuşmayan dosya → eğitimden ÖNCE ret; mmpnet gövdesi → ret; TTC → ret.
 7) Gövde CPU (emrecan pin) + sonrasi(): H04 koşumu yerine H01 koşumu VEKİL olarak verilir (EBEVEYN_KALIP geçici değiştirilir;
    H04 runs/ okunmaz) — alanların hesaplandığını gösterir.
 8) Kuyruk (varsa kuyruk/k4-t3-H06a.jsonl): satır/aşama sayıları, tekil ızgara, komutların H04 satırlarına göre yalnız betik yolu farkı.
"""
import argparse
import builtins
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
GOVDE = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
SHA = "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"
KSHOT = HERE / "kshot"
H02_KSHOT = HERE.parent / "H02_kmeans" / "kshot"
KISA = ortak.SET_KISA
SETLER, KLAR, SEEDLER = ("offenseval_tr", "tsatweets"), (2, 4, 8, 16, 32), range(5)


def argv(set_adi, k, seed, out, ek=()):
    return list(ek) + ["--yontem", "setfit", "--model", GOVDE, "--set", set_adi, "--k", str(k), "--max-len", "256",
                       "--seed", str(seed), "--out", str(out)]


def dizin_sha(d):
    return {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(Path(d).glob("*.json"))}


def bagimsiz_B(cache, gecici):
    """analiz_tur1_secim_ortusme.py'yi değiştirmeden koşturur; (set,k,seed) → B seçimi id listesi."""
    spec = importlib.util.spec_from_file_location("analiz_ortusme", WS / "scripts" / "analiz_tur1_secim_ortusme.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    sec = mod.sec
    cagri = []
    asil = sec.kmeans_sec

    def kayitli(X, k, seed):
        r = asil(X, k, seed)
        cagri.append(r[0])
        return r

    sec.kmeans_sec = kayitli
    csv_yeni = Path(gecici) / "tur1_secim_ortusme.csv"
    gercek_open = builtins.open

    def yonlendir(yol, *a, **k):
        if str(yol).replace("\\", "/").endswith("sonuclar/tur1_secim_ortusme.csv"):
            yol = csv_yeni
        return gercek_open(yol, *a, **k)

    mod.open = yonlendir                         # modül global'i builtins'ten önce aranır → yalnız bu modülün CSV yazımı yönlenir
    sys.argv = ["analiz_tur1_secim_ortusme.py", "--cache", str(cache)]
    try:
        mod.main()
    finally:
        sec.kmeans_sec = asil
    # çağrı sırası: set → seed → k → sınıf → (A, B)
    B, i = {}, 0
    for set_adi in sec.SETLER:
        df, H = sec.havuzlar(set_adi)
        siniflar = list(df["label"].unique())
        for seed in sec.SEEDLER:
            for k in sec.KLAR:
                hv = H[(k, seed)]
                ids = []
                for c in siniflar:
                    pid = list(hv[hv.label == c]["id"])
                    i += 1                                   # A çağrısı
                    ids += [pid[j] for j in cagri[i]]        # B çağrısı
                    i += 1
                B[(set_adi, k, seed)] = ids
    assert i == len(cagri), (i, len(cagri))
    return B, csv_yeni


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gecici")
    ap.add_argument("--bagimsiz-cache", required=True, help="analiz_tur1_secim_ortusme.py'nin kendi emrecan önbelleği (kopya)")
    a = ap.parse_args()
    import torch
    torch.set_num_threads(4)
    gecici = Path(a.gecici)
    gecici.mkdir(parents=True, exist_ok=True)
    ok, R = True, {}
    once_k, once_h02 = dizin_sha(KSHOT), dizin_sha(H02_KSHOT)

    # 1) argparse
    spec = importlib.util.spec_from_file_location("h06a_vk", BETIK)
    vk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vk)
    o, kal = ortak.argv_ayir(vk.parser(), ["--yontem", "setfit", "--k", "8", "--seed", "0"])
    o2, kal2 = ortak.argv_ayir(vk.parser(), ["--kshot", "X", "--k", "8"])
    R["argparse"] = {"k_kalanda": kal[kal.index("--k") + 1] == "8", "varsayilan_dizin": Path(o.kshot_dizin) == KSHOT,
                     "kisaltma_yutulmadi": "--kshot" in kal2 and Path(o2.kshot_dizin) == KSHOT}
    ok &= all(R["argparse"].values())

    # 2) 50/50 veri akışı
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
                c = (ids == d["ids"] == kd and hashlib.sha256(f.read_bytes()).hexdigest() == ozet[f.name]["sha256"]
                     and d["gomme"]["govde"] == GOVDE and d["gomme"]["sha"] == SHA and SHA in str(y["yol"])
                     and len(ids) == len(set(ids)) == k * len(d["sinif_sirasi"])
                     and all(r["label"] == int(c_) for c_ in d["sinif_sirasi"] for r in y["tr"] if r["id"] in d["ids_sinif"][str(c_)]))
                if not c:
                    gecmeyen.append(f.name)
    R["veri_akisi_50"] = {"gecen": 50 - len(gecmeyen), "gecmeyen": gecmeyen}
    ok &= not gecmeyen

    # 3) bağımsız B yeniden üretimi
    kc.geri_al()
    import setfit.data as sd
    sd.create_samples = sd._asil_create_samples        # sarmalayıcının seçici yaması geri alınır (havuzlar özgün örnekleyiciyi çağırsın)
    B, csv_yeni = bagimsiz_B(a.bagimsiz_cache, gecici)
    uy = [f"{st}_k{k}_s{s}" for (st, k, s), ids in B.items()
          if ids != json.loads((KSHOT / f"{st}_k{k}_s{s}.json").read_text(encoding="utf-8"))["ids"]]
    R["bagimsiz_B"] = {"n": len(B), "birebir": len(B) - len(uy), "uyusmayan": uy,
                       "csv_sonuclar_ile_ayni": csv_yeni.read_bytes() == (WS / "sonuclar" / "tur1_secim_ortusme.csv").read_bytes()}
    ok &= len(B) == 50 and not uy and R["bagimsiz_B"]["csv_sonuclar_ile_ayni"]
    # gömme karşılaştırması (bilgi): bu klasörün önbelleği vs bağımsız önbellek
    import numpy as np
    z = np.load(a.bagimsiz_cache, allow_pickle=False)
    Eb = dict(zip([str(x) for x in z["ids"]], z["emb"]))
    fark = []
    for st in SETLER:
        zz = np.load(HERE / "cache" / f"{st}_emrecan{SHA[:8]}_L256.npz", allow_pickle=False)
        for i_, e in zip([str(x) for x in zz["ids"]], zz["emb"]):
            fark.append(float(np.abs(e - Eb[i_]).max()))
    R["gomme_max_mutlak_fark"] = max(fark)

    # 4) H02 örtüşmesi + manipülasyon devrede
    top_n = sum(r["n"] for r in ozet.values())
    top_o = sum(r["ortak_H02"] for r in ozet.values())
    R["H02_ortak_oran"] = round(top_o / top_n, 4)
    R["farkli_k_ge4"] = sum(1 for r in ozet.values() if r["k"] >= 4 and not r["ayni_H02"])
    ok &= abs(top_o / top_n - 0.128) <= 0.01 and R["farkli_k_ge4"] >= 1
    # öngörü (1) bileşim (bilgi; karar değil)
    R["bilesim"] = {"OffE_OFF_ort_uzunluk": round(float(np.mean([r["ort_uzunluk_OFF"] for r in ozet.values() if r["set"] == "offe"])), 2),
                    "TSAT_pos_url": round(float(np.mean([r["pos_url_sec"] for r in ozet.values() if r["set"] == "tsat"])), 3),
                    "TSAT_pos_checkin": round(float(np.mean([r["pos_checkin_sec"] for r in ozet.values() if r["set"] == "tsat"])), 3)}

    # 5) kontrol kipi
    out = gecici / "kontrol_offe_k8_s0" / "metrics.json"
    y = kc.calistir(BETIK, argv("offenseval_tr", 8, 0, out, ek=["--kshot-dizin", "varyantlar/H02_kmeans/kshot"]))
    h02 = vkos.kosum_bul("H02_setfit_mmpnet_kmeans_offe_k8", 0)
    R["kontrol_kipi"] = {"id_H02_ayni": [r["id"] for r in y["tr"]] == vkos.kshot_ids(h02)}
    ok &= R["kontrol_kipi"]["id_H02_ayni"]

    # 6) negatifler
    neg = {}
    bozuk = gecici / "bozuk_kshot"
    bozuk.mkdir(exist_ok=True)
    shutil.copy(KSHOT / "_ozet.json", bozuk / "_ozet.json")
    (bozuk / "offenseval_tr_k8_s0.json").write_bytes((KSHOT / "offenseval_tr_k8_s0.json").read_bytes() + b"\n")
    for ad, aa in (("ozet_uyusmaz", argv("offenseval_tr", 8, 0, gecici / "neg1" / "metrics.json", ek=["--kshot-dizin", str(bozuk)])),
                   ("mmpnet", [x if x != GOVDE else ortak.M_MMPNET for x in argv("tsatweets", 2, 0, gecici / "neg2" / "metrics.json")]),
                   ("ttc", [x if x != "tsatweets" else "ttc3600" for x in argv("tsatweets", 2, 0, gecici / "neg3" / "metrics.json")])):
        try:
            kc.calistir(BETIK, aa)
            neg[ad] = "REDDEDİLMEDİ"
        except SystemExit as e:
            neg[ad] = f"ret: {str(e)[:110]}"
    R["negatif"] = neg
    ok &= all(v.startswith("ret") for v in neg.values()) and not (gecici / "neg1" / "kshot_ids.json").exists()

    # 7) gövde CPU + sonrasi (H04 yerine H01 vekil; H04 runs/ okunmaz)
    kc.geri_al()
    from setfit import SetFitModel
    m = SetFitModel.from_pretrained(yol, device="cpu")
    m.model_body.max_seq_length = 256
    am = m.model_body[0].auto_model
    am.get_input_embeddings().weight.requires_grad_(False)
    am.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    vkm = sys.modules["varyant_kos"]
    import t3_ortak as t3
    g = t3.govde_ozellikleri(m)
    g["param_sayisi"] = sum(p.numel() for p in m.model_body.parameters())
    R["govde_cpu"] = g
    ok &= g["govde_sozluk"] == 32000 and g["govde_normalize"] == 0 and 1.10e8 <= g["param_sayisi"] <= 1.12e8
    h01 = vkos.kosum_bul("H01_setfit_emrecan_offe_k8", 0)
    kopru = {kk: v for kk, v in vkos.metrics(h01).items() if kk != "kart" and not kk.startswith("govde_")}
    out = gecici / "v_offenseval_tr_k8_s0" / "metrics.json"
    out.write_text(json.dumps(kopru, ensure_ascii=False), encoding="utf-8")
    ids = json.loads((out.parent / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
    f = KSHOT / "offenseval_tr_k8_s0.json"
    kay = json.loads(f.read_text(encoding="utf-8"))
    asil_kalip = vkm.EBEVEYN_KALIP
    vkm.EBEVEYN_KALIP = "H01_setfit_emrecan_{kisa}_k{k}"          # VEKİL (H04 koşumlarına bakılmaz)
    try:
        ek = vkm.sonrasi(out, {"ids": ids, "gecerli": True, "n_sinif": 2}, "offenseval_tr", "offe", 8, 0, f, kay,
                         hashlib.sha256(f.read_bytes()).hexdigest(), h02, False, {"model": m})
    finally:
        vkm.EBEVEYN_KALIP = asil_kalip
    R["sonrasi"] = {kk: ek[kk] for kk in ek if not kk.startswith("govde_")}
    ok &= (ek["secim_gomme"] == "emrecan@7e10e2fb" and ek["secim_gomme_emrecan"] == 1 and ek["kshot_ayni_H02"] == 0
           and ek["kshot_gecerli"] == 1 and ek["n_train_tutarli"] == 1 and "plasebo_metrik_ayni_H04" in ek)

    # 8) kuyruk
    jq = WS / "kuyruk" / "k4-t3-H06a.jsonl"
    R["kuyruk"] = kuyruk_denetle(jq) if jq.exists() else "kuyruk dosyası yok (Dal-T: H04 bittikten sonra yazılır)"
    if isinstance(R["kuyruk"], dict):
        ok &= R["kuyruk"]["ok"]

    R["kshot_degismedi"] = dizin_sha(KSHOT) == once_k and dizin_sha(H02_KSHOT) == once_h02
    R["cuda_baslatilmadi"] = not torch.cuda.is_initialized()
    ok &= R["kshot_degismedi"] and R["cuda_baslatilmadi"]
    print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
    print("KONTROL:", "GEÇTİ" if ok else "BAŞARISIZ")
    shutil.rmtree(bozuk, ignore_errors=True)
    return 0 if ok else 1


def kuyruk_denetle(jq):
    Q = [json.loads(l) for l in jq.read_text(encoding="utf-8").splitlines() if l.strip()]
    izg = [q for q in Q if q["asama"] in (2, 3)]
    r = {"satir": len(Q), "asama": {a: sum(1 for q in Q if q["asama"] == a) for a in (1, 2, 3)},
         "izgara_tekil": len({(q["varyant"], q["seed"]) for q in izg}),
         "betik": sorted({q["komut"][1] for q in Q})}
    r["ok"] = r["izgara_tekil"] == 50 and r["asama"] == {1: 2, 2: 8, 3: 42} and r["betik"] == ["varyantlar/H06a_emrecan_emsec/varyant_kos.py"]
    return r


if __name__ == "__main__":
    sys.exit(main())
