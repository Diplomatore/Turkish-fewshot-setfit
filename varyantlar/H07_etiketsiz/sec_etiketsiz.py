#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H07 — etiketsiz soğuk başlangıç seçimi (kart: hipotezler/H07.md D1–D4). CPU; GPU'ya DOKUNMAZ.

Tanım (karttan birebir):
  havuz(set,k,seed) = df_train[["id","text"]].sample(n=10·k·C, random_state=seed)      (D1; etiket sütunu YÜKLENMEZ)
  H07  : havuzun emrecan@7e10e2fb ön-eğitimli gömmeleri (max_len 256, mean pooling, L2-normalize — H06a ile aynı zincir)
         üzerinde GLOBAL KMeans(n_clusters=k·C, n_init=10, random_state=seed); her kümede merkeze en yakın ÜYE (D3).
         Uygulama: H02 `sec.kmeans_sec` DEĞİŞTİRİLMEDEN çağrılır (tek sahte sınıf → sınıf-içi döngü global kümelemeye iner).
  R    : havuzun ilk k·C'si (pandas sample önek-tutarlı → = df_train.sample(n=k·C, random_state=seed); D4).
  P1   : (H07T sırası, etiketsiz) kümeler büyüklüğe göre azalan, eşitlikte küme numarası; sonra kümelerde merkeze 2., 3., …
         en yakın üyeler döngüsel (D3-P1). Sıra seçim dosyasında saklanır; DURDURMA (etiket kullanır) `etiketle`dedir.
  C    : sınıf şeması (pratisyenin bildiği; D3) — SINIF_SAYISI sabitinden, etiketten TÜRETİLMEZ.

Etiket okuma noktası TEKTİR: `etiketle` alt komutu (seçim bittikten sonra, yalnız seçilen/satın alınan id'lerin etiketi).
`gomme` ve `sec` train'den yalnız `id, text` alır (`train_etiketsiz`); etiket-körlük testi (kontrol_cpu.py M1) `sec`'i
permüte/sabit etiketli veri köküyle koşturup bayt düzeyinde karşılaştırır.

Yeniden kullanılan kod (DEĞİŞTİRİLMEDEN içe aktarılır):
  varyantlar/H06a_emrecan_emsec/sec_emrecan.py  → GOVDE/GOVDE_SHA/MAX_LEN, cmd_gomme (gömme zinciri), gpu_koruma, h02sec
  varyantlar/H02_kmeans/sec.py (h02sec)         → kmeans_sec
Var olan önbellekler (salt-okunur): H06a_emrecan_emsec/cache (OffE, TSAT; CPU 4 iş parçacığı), K5_H06a_ttc/cache (TTC; CPU 2).

Alt komutlar (WS kökü, deney venv'i):
  python varyantlar/H07_etiketsiz/sec_etiketsiz.py gomme                     # önbellek: var olanlar + eksikler (CPU)
  python varyantlar/H07_etiketsiz/sec_etiketsiz.py sec [--veri-kok D] [--cikti D]   # 75 × {h07, r} seçim dosyası (etiketsiz)
  python varyantlar/H07_etiketsiz/sec_etiketsiz.py etiketle                  # h07t dosyaları + _ozet.json + sonuclar/h07_bilesim.md
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

if __name__ == "__main__":     # yalnız CLI (gomme/sec/etiketle): KMeans/gömme iş parçacığı sabit; sarmalayıcı içe aktarınca ortam DEĞİŞMEZ
    for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ.setdefault(_v, "4")

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
sys.path.insert(0, str(WS / "varyantlar" / "H06a_emrecan_emsec"))
import sec_emrecan  # noqa: E402  (H06a'nın birebir kodu; o da H02 sec.py'yi içe aktarır — salt-okunur)

h02sec = sec_emrecan.h02sec
GOVDE, GOVDE_SHA, MAX_LEN = sec_emrecan.GOVDE, sec_emrecan.GOVDE_SHA, sec_emrecan.MAX_LEN
SECIM_GOMME = sec_emrecan.SECIM_GOMME                       # "emrecan@7e10e2fb"
SETLER = {"offenseval_tr": "offe", "tsatweets": "tsat", "ttc3600": "ttc"}
SINIF_SAYISI = {"offenseval_tr": 2, "tsatweets": 3, "ttc3600": 6}   # sınıf şeması (kart D3: pratisyen C'yi bilir)
KLAR = [2, 4, 8, 16, 32]
SEEDLER = [0, 1, 2, 3, 4]
HAVUZ_CARPAN = 10
CACHE = HERE / "cache"
KSHOT = HERE / "kshot"
ESKI_CACHE = {"offenseval_tr": WS / "varyantlar" / "H06a_emrecan_emsec" / "cache",
              "tsatweets": WS / "varyantlar" / "H06a_emrecan_emsec" / "cache",
              "ttc3600": WS / "varyantlar" / "K5_H06a_ttc" / "cache"}


def stdout_utf8():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
    except Exception:
        pass


# ───────────────────────── etiketsiz okuma + havuz ─────────────────────────
def train_etiketsiz(set_adi, veri_kok=None):
    """train.jsonl → DataFrame[id, text]. Etiket alanları satır ayrıştırılır ayrıştırılmaz atılır (seçim koduna girmez)."""
    import pandas as pd
    kok = Path(veri_kok) if veri_kok else WS / "data"
    satir = []
    with open(kok / set_adi / "train.jsonl", encoding="utf-8") as f:
        for l in f:
            if l.strip():
                r = json.loads(l)
                satir.append({"id": r["id"], "text": r["text"]})
    return pd.DataFrame(satir, columns=["id", "text"])


def havuz(df_idtext, set_adi, k, seed):
    """D1: df_train[["id","text"]].sample(n=10·k·C, random_state=seed) → id listesi (havuz sırası)."""
    n = HAVUZ_CARPAN * k * SINIF_SAYISI[set_adi]
    return list(df_idtext[["id", "text"]].sample(n=n, random_state=seed)["id"])


def havuzlar(set_adi, veri_kok=None):
    """(k, seed) → havuz id listesi; önek-tutarlılığını assert eder (havuz(k) = havuz(32) öneki; R = sample(n=k·C))."""
    df = train_etiketsiz(set_adi, veri_kok)
    H = {}
    C = SINIF_SAYISI[set_adi]
    for seed in SEEDLER:
        for k in KLAR:
            H[(k, seed)] = havuz(df, set_adi, k, seed)
        for k in KLAR:
            assert H[(k, seed)] == H[(32, seed)][: len(H[(k, seed)])], f"havuz öneki bozuk: {set_adi} k={k} s={seed}"
            r_dogrudan = list(df.sample(n=k * C, random_state=seed)["id"])
            assert r_dogrudan == H[(k, seed)][: k * C], f"R önek-tutarlılığı bozuk: {set_adi} k={k} s={seed}"
    return df, H


# ───────────────────────── gömme ─────────────────────────
def cmd_gomme(a):
    """Var olan emrecan önbelleklerinden (salt-okunur) havuz birleşimini kopyalar, eksikleri sec_emrecan.cmd_gomme
    (H06a'nın birebir gömme kodu; CPU) ile hesaplar. cmd_gomme'nin okuduğu modül değişkenleri yalnız bu süreçte yönlendirilir."""
    import numpy as np
    sec_emrecan.gpu_koruma()
    CACHE.mkdir(exist_ok=True)
    kaynak = {}
    for set_adi in SETLER:
        df, H = havuzlar(set_adi)
        gerek = sorted(set().union(*[set(H[(32, s)]) for s in SEEDLER]))
        hedef = CACHE / f"{set_adi}_emrecan{GOVDE_SHA[:8]}_L{MAX_LEN}.npz"
        var = {}
        if hedef.exists():
            z = np.load(hedef, allow_pickle=False)
            var = dict(zip([str(x) for x in z["ids"]], z["emb"]))
        eski_p = ESKI_CACHE[set_adi] / f"{set_adi}_emrecan{GOVDE_SHA[:8]}_L{MAX_LEN}.npz"
        eski_meta = json.loads(eski_p.with_suffix(".meta.json").read_text(encoding="utf-8"))
        assert eski_meta["sha"] == GOVDE_SHA and eski_meta["max_seq_length"] == MAX_LEN and eski_meta["l2_normalize"]
        z = np.load(eski_p, allow_pickle=False)
        eski = dict(zip([str(x) for x in z["ids"]], z["emb"]))
        kopya = [i for i in gerek if i not in var and i in eski]
        for i in kopya:
            var[i] = eski[i]
        if kopya:
            ids = sorted(var)
            np.savez(hedef, ids=np.array(ids), emb=np.stack([var[i] for i in ids]))
        kaynak[set_adi] = {"gerek": len(gerek), "eski_onbellekten": len([i for i in gerek if i in eski]),
                           "eski_onbellek": os.path.relpath(eski_p, WS).replace("\\", "/"),
                           "eski_thread": eski_meta.get("thread"), "eksik_hesaplanacak": len([i for i in gerek if i not in var])}
        print(f"[gomme] {set_adi}: havuz birleşimi {len(gerek)}; eski önbellekten {kaynak[set_adi]['eski_onbellekten']}; "
              f"hesaplanacak {kaynak[set_adi]['eksik_hesaplanacak']}", flush=True)

    # eksikleri H06a'nın cmd_gomme'siyle hesapla (yalnız bu süreçte yönlendirme; dosyalar değişmez)
    import pandas as pd

    def havuzlar_h07(set_adi):
        df, H = havuzlar(set_adi)
        return df, {(32, s): pd.DataFrame({"id": H[(32, s)]}) for s in SEEDLER}

    h02sec.SETLER = {s: SETLER[s] for s in SETLER}
    h02sec.havuzlar = havuzlar_h07
    sec_emrecan.CACHE = CACHE
    a.thread = 4
    sec_emrecan.cmd_gomme(a)
    for set_adi in SETLER:      # ek meta (kaynak dökümü) — cmd_gomme'nin meta'sı yalnız bu süreçte hesaplananları anlatır
        p = CACHE / f"{set_adi}_emrecan{GOVDE_SHA[:8]}_L{MAX_LEN}.kaynak.json"
        z = np.load(CACHE / f"{set_adi}_emrecan{GOVDE_SHA[:8]}_L{MAX_LEN}.npz", allow_pickle=False)
        kaynak[set_adi]["onbellek_n"] = int(len(z["ids"]))
        kaynak[set_adi]["guncelleme"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        kaynak[set_adi]["kapsam"] = "5 seed x k=32 etiketsiz havuz (10*k*C) birlesimi; yalniz train id+text"
        p.write_text(json.dumps(kaynak[set_adi], ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


def cache_oku(set_adi):
    import numpy as np
    p = CACHE / f"{set_adi}_emrecan{GOVDE_SHA[:8]}_L{MAX_LEN}.npz"
    z = np.load(p, allow_pickle=False)
    return dict(zip([str(x) for x in z["ids"]], z["emb"]))


# ───────────────────────── seçim (etiketsiz) ─────────────────────────
def p1_sirasi(X, n_kume, seed, secr):
    """D3-P1 sırası: KMeans aynı parametrelerle yeniden kurulur (deterministik; kmeans_sec ile aynı bölüntü — assert),
    kümeler (−büyüklük, küme no) sırasıyla; küme içinde merkeze uzaklık (eşitlikte havuz sırası); 1. üyeler = H07 seçimi,
    sonra 2., 3., … üyeler döngüsel. → (sıra [havuz indeksleri], küme büyüklükleri [küme no sırasıyla], seçilenin kümesi)"""
    import numpy as np
    from sklearn.cluster import KMeans
    km = KMeans(n_clusters=n_kume, n_init=10, random_state=seed).fit(X)
    uyeler = {}
    for j in range(n_kume):
        uye = np.where(km.labels_ == j)[0]
        d = ((X[uye] - km.cluster_centers_[j]) ** 2).sum(1)
        uyeler[j] = [int(uye[t]) for t in np.argsort(d, kind="stable")]
    birinci = sorted(u[0] for u in uyeler.values() if u)
    if birinci != list(secr):
        raise SystemExit("HATA: P1 yeniden kurulumu kmeans_sec seçimiyle uyuşmuyor (deterministiklik bozuk)")
    kume_sira = sorted(range(n_kume), key=lambda j: (-len(uyeler[j]), j))
    sira = []
    r = 1
    while True:
        eklendi = False
        for j in kume_sira:
            if len(uyeler[j]) > r:
                sira.append(uyeler[j][r]); eklendi = True
        if not eklendi:
            break
        r += 1
    return sira, [len(uyeler[j]) for j in range(n_kume)], kume_sira


def secim_kayitlari(set_adi, k, seed, df, Hk, E):
    """Etiketsiz H07 ve R kayıtları (sözlük). Etikete erişim YOK (df yalnız id, text)."""
    import numpy as np
    C = SINIF_SAYISI[set_adi]
    B = k * C
    hv = Hk
    eksik = [i for i in hv if i not in E]
    if eksik:
        raise SystemExit(f"HATA: {set_adi} {len(eksik)} havuz id'sinin gömmesi yok → önce `gomme`")
    X = np.stack([E[i] for i in hv]).astype(np.float64)
    secr, dold, inr = h02sec.kmeans_sec(X, B, seed)
    sira, buyukluk, kume_sira = p1_sirasi(X, B, seed, secr) if dold == 0 else (None, None, None)
    if dold:
        raise SystemExit(f"HATA: {set_adi} k={k} s={seed} boş küme {dold} — P1 sırası tanımsız; teşhis gerekir")
    ids = [hv[i] for i in secr]
    ortak = {"set": set_adi, "k": k, "seed": seed, "C": C, "butce": B,
             "havuz": f"df_train[['id','text']].sample(n={HAVUZ_CARPAN}*k*C, random_state=seed)", "havuz_n": len(hv),
             "havuz_sha256": hashlib.sha256("\n".join(hv).encode("utf-8")).hexdigest()}
    h07 = dict(ortak, kol="h07", yontem="global_kmeans_merkez_en_yakin_uye", secim_gomme=SECIM_GOMME,
               gomme={"govde": GOVDE, "sha": GOVDE_SHA, "max_seq_length": MAX_LEN, "pooling": "mean",
                      "l2_normalize": True, "cihaz": "cpu"},
               kmeans={"n_clusters": B, "n_init": 10, "random_state": seed},
               ids=ids, bos_kume_doldurma=dold, inertia=round(inr, 6),
               kume_buyuklukleri=buyukluk, p1_kume_sirasi=kume_sira,
               p1_sira=[hv[i] for i in sira], havuz_ids=hv)
    r = dict(ortak, kol="r", yontem="havuz_oneki (= df_train.sample(n=k*C, random_state=seed))", ids=hv[:B])
    return h07, r


def yaz_json(p: Path, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    return hashlib.sha256(p.read_bytes()).hexdigest()


def cmd_sec(a):
    """Yalnız etiketsiz seçim dosyaları: <set>_k<k>_s<seed>_{h07,r}.json. Etiket okunmaz."""
    cikti = Path(a.cikti) if a.cikti else KSHOT
    cikti.mkdir(parents=True, exist_ok=True)
    n = 0
    for set_adi in SETLER:
        df, H = havuzlar(set_adi, a.veri_kok)
        E = cache_oku(set_adi)
        for seed in SEEDLER:
            for k in KLAR:
                h07, r = secim_kayitlari(set_adi, k, seed, df, H[(k, seed)], E)
                yaz_json(cikti / f"{set_adi}_k{k}_s{seed}_h07.json", h07)
                yaz_json(cikti / f"{set_adi}_k{k}_s{seed}_r.json", r)
                n += 1
    print(f"[sec] {n} üçlü × {{h07, r}} = {2 * n} seçim dosyası → {cikti}", flush=True)
    return 0


# ───────────────────────── etiketleme (TEK etiket okuma noktası) ─────────────────────────
def etiket_oku(set_adi):
    with open(WS / "data" / set_adi / "train.jsonl", encoding="utf-8") as f:
        rows = [json.loads(l) for l in f if l.strip()]
    return {r["id"]: int(r["label"]) for r in rows}, {r["id"]: r["text"] for r in rows}, \
        {int(r["label"]): r["label_text"] for r in rows}


def sayim(ids, lab, C):
    s = [0] * C
    for i in ids:
        s[lab[i]] += 1
    return s


def tamamla(h07, lab, C):
    """D3-P1: P1 sırasıyla etiket satın al; her sınıf ≥ 2 olunca dur. Havuz biterse P0'a düşülür."""
    secili = list(h07["ids"])
    s = sayim(secili, lab, C)
    ek = []
    if min(s) >= 2:
        return secili, ek, False
    for i in h07["p1_sira"]:
        ek.append(i)
        s[lab[i]] += 1
        if min(s) >= 2:
            break
    havuz_bitti = min(s) < 2
    sira = {i: n for n, i in enumerate(h07["havuz_ids"])}
    return sorted(secili + ek, key=lambda i: sira[i]), ek, havuz_bitti


def h01_kshot(set_adi, k, seed):
    """H01 (ebeveyn) koşumunun kshot_ids'i (= create_samples(df,k,seed)); TTC'de H01 yok → kök baseline (mmpnet) seçimi."""
    sys.path.insert(0, str(WS / "varyantlar" / "_ortak"))
    import varyant_kosum as vkos
    kisa = SETLER[set_adi]
    v = f"H01_setfit_emrecan_{kisa}_k{k}" if set_adi != "ttc3600" else f"baseline_setfit_mmpnet_ttc_k{k}"
    d = vkos.kosum_bul(v, seed)
    return d.name, vkos.kshot_ids(d)


def cmd_etiketle(a):
    import numpy as np
    ozet = []
    for set_adi, kisa in SETLER.items():
        lab, metin, ad = etiket_oku(set_adi)
        C = SINIF_SAYISI[set_adi]
        assert sorted(ad) == list(range(C)), "sınıf şeması uyuşmuyor"
        for seed in SEEDLER:
            for k in KLAR:
                B = k * C
                kay = {}
                for kol in ("h07", "r"):
                    p = KSHOT / f"{set_adi}_k{k}_s{seed}_{kol}.json"
                    kay[kol] = (hashlib.sha256(p.read_bytes()).hexdigest(), json.loads(p.read_text(encoding="utf-8")), p)
                h07 = kay["h07"][1]
                t_ids, ek, bitti = tamamla(h07, lab, C)
                s_h07 = sayim(h07["ids"], lab, C)
                tetik = int(min(s_h07) < 2)
                h07t = {"set": set_adi, "k": k, "seed": seed, "C": C, "butce": B, "kol": "h07t",
                        "yontem": "H07 + P1 tamamlama (her sınıf >= 2; durdurma yalnız satın alınmış etiketlerle)",
                        "kaynak_h07_sha256": kay["h07"][0], "secim_gomme": SECIM_GOMME,
                        "tetik": tetik, "t_ayni": int(not tetik), "ids": t_ids, "ek_ids": ek, "ek_etiket": len(ek),
                        "havuz_bitti_P0": int(bitti), "gercek_etiket_sayisi": len(t_ids)}
                p_t = KSHOT / f"{set_adi}_k{k}_s{seed}_h07t.json"
                sha_t = yaz_json(p_t, h07t)
                eb_run, eb_ids = h01_kshot(set_adi, k, seed)
                for kol, (sha, kk, p) in list(kay.items()) + [("h07t", (sha_t, h07t, p_t))]:
                    ids = kk["ids"]
                    s = sayim(ids, lab, C)
                    gozlenen = sum(1 for x in s if x > 0)
                    r = {"set": kisa, "k": k, "seed": seed, "kol": kol, "dosya": p.name, "sha256": sha, "n": len(ids),
                         "sinif_sayim": s, "sinif_pay": [round(x / len(ids), 4) for x in s],
                         "gozlenen_sinif": gozlenen, "eksik_sinif": C - gozlenen, "egitilemedi": int(gozlenen == 1),
                         "az_sinif_lt2": int(min(s) < 2),
                         "kshot_ayni_H01": int(ids == eb_ids), "ortak_H01": len(set(ids) & set(eb_ids)), "h01_run": eb_run,
                         "ort_uzunluk": round(float(np.mean([len(metin[i]) for i in ids])), 2)}
                    if kol == "h07t":
                        r.update(tetik=tetik, t_ayni=int(not tetik), ek_etiket=len(ek), havuz_bitti_P0=int(bitti))
                    if kisa == "offe":
                        off = [len(metin[i]) for i in ids if lab[i] == 1]
                        r["ort_uzunluk_OFF"] = round(float(np.mean(off)), 2) if off else None
                    if kisa == "tsat":
                        pos = [i for i in ids if lab[i] == 2]
                        r["pos_url"] = round(sum(bool(re.search(r"\bURL\b", metin[i])) for i in pos) / len(pos), 3) if pos else None
                        r["pos_checkin"] = round(sum(bool(re.search(r"\(@ |I['’]m at", metin[i])) for i in pos) / len(pos), 3) if pos else None
                    ozet.append(r)
    (KSHOT / "_ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1), encoding="utf-8")
    bilesim_md(ozet)
    print(f"[etiketle] {len(ozet)} kayıt → {KSHOT / '_ozet.json'}; tablo → sonuclar/h07_bilesim.md", flush=True)
    return 0


def bilesim_md(ozet):
    """sonuclar/h07_bilesim.md — YALNIZ train bilgisi (seçilen örneklerin train etiketleri). val/test okunmaz."""
    from statistics import mean, median
    ad = {"offe": ["NOT", "OFF"], "tsat": ["neg", "notr", "pos"],
          "ttc": ["eko", "kult", "sag", "siy", "spor", "tek"]}
    L = ["# H07 — A0 bileşim tablosu (train bilgisi; val/test DEĞİL)", "",
         f"*Üretim: `varyantlar/H07_etiketsiz/sec_etiketsiz.py etiketle`, {time.strftime('%Y-%m-%d %H:%M')}. Kaynak: "
         "`varyantlar/H07_etiketsiz/kshot/_ozet.json` (sha256'lar dahil). Kart `hipotezler/H07.md` D5-A0 / \"Yan etkiler\" bileşim maddesi; "
         "koşumdan ÖNCE sabitlenmiştir. Train önselleri (data_manifest): OffE OFF 0.193; TSAT neg/notr/pos 0.498/0.241/0.261; TTC ≈ eşit.*", "",
         "Sütunlar (5 seed toplamı/ortalaması): **eksik** = en az bir sınıfı hiç gözlenmeyen seed sayısı; **eğt.yok** = tek sınıf "
         "(sabit tahminci, `egitilemedi=1`); **<2** = bir sınıfı 2'den az örnekli seed sayısı (= H07 satırında H07T tetiği); "
         "**pay** = seçilen örneklerde sınıf payları (5 seed ortalaması).", ""]
    for kisa in ("offe", "tsat", "ttc"):
        L += [f"## {kisa.upper()}", "",
              "| k | kol | n | eksik | eğt.yok | <2 | pay (" + "/".join(ad[kisa]) + ") | ek | ort.uz |"
              + (" OFF uz |" if kisa == "offe" else (" pos URL | pos check-in |" if kisa == "tsat" else "")),
              "|---|---|---|---|---|---|---|---|---|" + ("---|" if kisa == "offe" else ("---|---|" if kisa == "tsat" else ""))]
        for k in KLAR:
            for kol in ("h07", "r", "h07t"):
                R = [r for r in ozet if r["set"] == kisa and r["k"] == k and r["kol"] == kol]
                C = len(R[0]["sinif_pay"])
                pay = "/".join(f"{mean(r['sinif_pay'][c] for r in R):.3f}" for c in range(C))
                ek = ("e=" + ",".join(str(r["ek_etiket"]) for r in R)) if kol == "h07t" else ""
                sat = (f"| {k} | {kol.upper()} | {R[0]['n'] if kol != 'h07t' else '/'.join(str(r['n']) for r in R)} | "
                       f"{sum(r['eksik_sinif'] > 0 for r in R)} | {sum(r['egitilemedi'] for r in R)} | {sum(r['az_sinif_lt2'] for r in R)} | "
                       f"{pay} | {ek} | {mean(r['ort_uzunluk'] for r in R):.1f} |")
                if kisa == "offe":
                    v = [r["ort_uzunluk_OFF"] for r in R if r["ort_uzunluk_OFF"] is not None]
                    sat += f" {mean(v):.1f} |" if v else " – |"
                if kisa == "tsat":
                    u = [r["pos_url"] for r in R if r["pos_url"] is not None]
                    c_ = [r["pos_checkin"] for r in R if r["pos_checkin"] is not None]
                    sat += (f" {mean(u):.3f} |" if u else " – |") + (f" {mean(c_):.3f} |" if c_ else " – |")
                L.append(sat)
        L.append("")
    T = sorted([r for r in ozet if r["kol"] == "h07t" and r["tetik"]],
               key=lambda r: (("offe", "tsat", "ttc").index(r["set"]), r["k"], r["seed"]))
    L += ["## H07T tetik listesi (D3-P1; yalnız bu üçlülerde H07T koşulur, ötekilerde `t_ayni=1`)", "",
          f"Toplam **{len(T)}** üçlü (OffE {sum(r['set'] == 'offe' for r in T)}, TSAT {sum(r['set'] == 'tsat' for r in T)}, "
          f"TTC {sum(r['set'] == 'ttc' for r in T)}; TTC'de A4 kapsamı yalnız k ≤ 8: "
          f"{sum(r['set'] == 'ttc' and r['k'] <= 8 for r in T)}). Havuz bitip P0'a düşen: {sum(r['havuz_bitti_P0'] for r in T)}.", "",
          "| set | k | seed | H07 sınıf sayımı | ek etiket e | H07T sınıf sayımı | gerçek etiket |", "|---|---|---|---|---|---|---|"]
    for r in T:
        h = next(x for x in ozet if x["set"] == r["set"] and x["k"] == r["k"] and x["seed"] == r["seed"] and x["kol"] == "h07")
        L.append(f"| {r['set']} | {r['k']} | {r['seed']} | {h['sinif_sayim']} | {r['ek_etiket']} | {r['sinif_sayim']} | {r['n']} |")
    if T:
        es = [r["ek_etiket"] for r in T]
        L += ["", f"e dağılımı: min {min(es)}, ortanca {median(es)}, maks {max(es)}; "
              + "; ".join(f"{s.upper()} ortanca {median([r['ek_etiket'] for r in T if r['set'] == s])}"
                          for s in ("offe", "tsat", "ttc") if any(r['set'] == s for r in T))]
    E = [r for r in ozet if r["kol"] in ("h07", "r") and r["set"] in ("offe", "tsat") and r["k"] >= 4]
    L += ["", "## Mekanik (kart beklenti taslağı)", "",
          f"- `kshot_ayni_H01` = 0 olan k ≥ 4 OffE/TSAT H07 hücre-seed sayısı: "
          f"{sum(1 for r in E if r['kol'] == 'h07' and r['kshot_ayni_H01'] == 0)}/40 (plasebo yakalayıcı; en az bir hücrede 0 olmalı)."]
    (WS / "sonuclar" / "h07_bilesim.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    stdout_utf8()
    sec_emrecan.gpu_koruma()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    sp.add_parser("gomme")
    s = sp.add_parser("sec")
    s.add_argument("--veri-kok", default=None, help="train.jsonl kökü (M1 etiket-körlük testi için); varsayılan WS/data")
    s.add_argument("--cikti", default=None, help="çıktı klasörü; varsayılan kshot/")
    sp.add_parser("etiketle")
    a = p.parse_args()
    return {"gomme": cmd_gomme, "sec": cmd_sec, "etiketle": cmd_etiketle}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
