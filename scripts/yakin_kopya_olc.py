# -*- coding: utf-8 -*-
"""Yakin kopya orani olcumu (train'e gore) -- val, val_fewshot ve TEST; YALNIZ METIN.

Tanim: konu.md 2026-10-02 21:06 tarihli ek ile birebir; referans uygulama
scripts/teshis_k3_ttc_tavan.py (sha256 cea3615832f1...) satir 42-49 ve 68-118 AYNEN:
  bir degerlendirme belgesi, train'e gore su temsillerden HERHANGI BIRINDE en yuksek TF-IDF kosinus >= th ise
  (a) char_wb 3-5 gram, sublinear_tf, min_df=2, lowercase; (b) kelime 1-2 gram, sublinear_tf, min_df=1, lowercase;
  (c) (a) ilk 1500 karakter -- VEYA (a)'daki en yakin train belgesiyle kelime 5-shingle icerme orani
  (|eval cap train| / |eval|, agresif normalize) >= 0.5 ise yakin kopyadir. th = 0.8 (birincil), 0.9 (ek bilgi).
  Vektorlestiriciler yalniz train'de fit edilir.

TEST KILIDI: tum dosyalar (train dahil) satir okunurken YALNIZ {"id","text"} alanina suzulur (oku_metin);
etiket alanlari hicbir degiskene alinmaz. Model/tahmin/skor yok; runs/ altina bakilmaz/yazilmaz.
Test dosyalari ancak TTC val dogrulamasi (37/340, id kumesi birebir) gectikten sonra okunur.

Bellek: eval x train benzerligi CHUNK satirlik parcalarla hesaplanir (tam yogun matris kurulmaz).
Calistirma (WS kokunden, CPU, <=2 thread):
  OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 env/.venv/Scripts/python.exe scripts/yakin_kopya_olc.py
Cikti: sonuclar/yakin_kopya_oranlari.json, sonuclar/yakin_kopya_idleri.json (+ stdout ozeti).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "2")
import json, re, sys, time, unicodedata, hashlib
from pathlib import Path
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

WS = Path(__file__).resolve().parents[1]
SETLER = ["ttc3600", "offenseval_tr", "tsatweets"]
ESIKLER = (0.8, 0.9)
LEAD = 1500
CHUNK = 256
ICERME_ESIK = 0.5
ALAN_SUZGECI = ("id", "text")  # test kilidi: bunlarin disindaki alanlar okunur okunmaz atilir


def oku_metin(p):
    """JSONL -> [{"id","text"}]. Diger alanlar (label, label_text, ...) satir icinde hemen atilir."""
    out = []
    with open(p, encoding="utf-8") as fh:
        for l in fh:
            r = json.loads(l)
            out.append({"id": r["id"], "text": r["text"]})
            del r
    return out


def sha256(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


# --- referansla birebir yardimcilar (teshis_k3_ttc_tavan.py satir 42-49, 99-101)
def tr_lower(t):
    return t.replace("İ", "i").replace("I", "ı").lower()


def agresif(t):  # NFC, kucuk harf, harf/rakam disi sil, bosluk daralt
    t = tr_lower(unicodedata.normalize("NFC", t))
    t = re.sub(r"[^\w]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def shingle(t, n=5):
    w = agresif(t).split()
    return {" ".join(w[i:i + n]) for i in range(max(1, len(w) - n + 1))}


TEMSIL = (
    ("char_tam", lambda: TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=2, lowercase=True), lambda t: t),
    ("kelime_tam", lambda: TfidfVectorizer(analyzer="word", ngram_range=(1, 2), sublinear_tf=True, min_df=1, lowercase=True), lambda t: t),
    ("char_bas1500", lambda: TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=2, lowercase=True), lambda t: t[:LEAD]),
)


class TrainIndeks:
    def __init__(self, train):
        self.train = train
        self.vec, self.X, self.f = {}, {}, {}
        for ad, mk, f in TEMSIL:
            v = mk()
            self.X[ad] = v.fit_transform([f(r["text"]) for r in train]).tocsr()
            self.vec[ad], self.f[ad] = v, f
        self.XT = {ad: X.T.tocsc() for ad, X in self.X.items()}
        self.sh = None  # train shingle onbellegi (tembel)
        self.raw = {}
        self.agr = {}
        for i, r in enumerate(train):
            self.raw.setdefault(r["text"], i)
            self.agr.setdefault(agresif(r["text"]), i)

    def train_shingle(self, i):
        if self.sh is None:
            self.sh = {}
        if i not in self.sh:
            self.sh[i] = shingle(self.train[i]["text"])
        return self.sh[i]

    def en_yakin(self, ad, Xe, haric=None):
        """Xe satirlari icin train'de max kosinus ve argmax; CHUNK'li. haric: satir->train indeksi (LOO icin)."""
        n = Xe.shape[0]
        mx = np.empty(n); nn = np.empty(n, dtype=np.int64)
        XT = self.XT[ad]
        for s in range(0, n, CHUNK):
            S = (Xe[s:s + CHUNK] @ XT).toarray()
            if haric is not None:
                S[np.arange(S.shape[0]), haric[s:s + CHUNK]] = -1.0
            nn[s:s + CHUNK] = S.argmax(1)
            mx[s:s + CHUNK] = S.max(1)
            del S
        return mx, nn


def olc(idx, ev, loo=False):
    """ev: [{"id","text"}]. loo=True ise ev == train alt kumesi (r["_ti"] train indeksi), kendisi haric."""
    haric = np.array([r["_ti"] for r in ev]) if loo else None
    T = {}
    for ad, _, f in TEMSIL:
        if loo:
            Xe = idx.X[ad][haric]
        else:
            Xe = idx.vec[ad].transform([f(r["text"]) for r in ev])
        mx, nn = idx.en_yakin(ad, Xe, haric)
        T[ad] = {"mx": mx, "nn": nn}
    ic = np.empty(len(ev))
    for j, r in enumerate(ev):
        a = shingle(r["text"]); b = idx.train_shingle(int(T["char_tam"]["nn"][j]))
        ic[j] = len(a & b) / max(1, len(a))
    YK = {}
    for th in ESIKLER:
        m = np.zeros(len(ev), bool)
        for ad in T:
            m |= T[ad]["mx"] >= th
        YK[th] = m | (ic >= ICERME_ESIK)
    return T, ic, YK


def ozet(ev, T, ic, YK, tam_esit, agr_esit):
    n = len(ev)
    d = {"n": n}
    for th in ESIKLER:
        k = int(YK[th].sum())
        d[f"yk{th}"] = {"sayi": k, "oran": k / n if n else None}
    d["temsil_ge_0.8"] = {ad: int((T[ad]["mx"] >= 0.8).sum()) for ad in T}
    d["temsil_ge_0.9"] = {ad: int((T[ad]["mx"] >= 0.9).sum()) for ad in T}
    d["shingle_icerme_ge_0.5"] = int((ic >= 0.5).sum())
    d["shingle_icerme_ge_0.8"] = int((ic >= 0.8).sum())
    d["tam_esit"] = int(tam_esit.sum())
    d["agresif_normalize_esit"] = int(agr_esit.sum())
    d["max_kos_yuzdelik"] = {ad: {str(q): round(float(np.quantile(T[ad]["mx"], q)), 4) for q in (0.5, 0.9, 0.95, 0.99, 1.0)} for ad in T}
    d["birlesik_max_kos_esik_dagilimi"] = {}
    bm = np.max(np.stack([T[ad]["mx"] for ad in T]), 0)
    for lo, hi in ((0.0, 0.5), (0.5, 0.7), (0.7, 0.8), (0.8, 0.9), (0.9, 0.95), (0.95, 0.99), (0.99, 1.0001)):
        d["birlesik_max_kos_esik_dagilimi"][f"[{lo},{min(hi,1.0)}{']' if hi > 1 else ')'}"] = int(((bm >= lo) & (bm < hi)).sum())
    return d


def main():
    t0 = time.time()
    sonuc = {"tanim": "konu.md 2026-10-02 21:06 eki; referans scripts/teshis_k3_ttc_tavan.py satir 42-49, 68-118",
             "referans_sha256": sha256(WS / "scripts" / "teshis_k3_ttc_tavan.py"),
             "betik_sha256": sha256(Path(__file__)), "esikler": list(ESIKLER), "icerme_esik": ICERME_ESIK,
             "test_kilidi": "test dosyalarindan yalniz id+text okundu; etiket/skor/preds yok", "setler": {}}
    idler = {}
    for st in SETLER:
        D = WS / "data" / st
        train = oku_metin(D / "train.jsonl")
        idx = TrainIndeks(train)
        print(f"[{st}] train={len(train)} indeks {time.time()-t0:.0f}s", flush=True)
        sr = {"n_train": len(train), "dosya_sha256": {}}
        idler[st] = {}
        bolmeler = ["val"] + (["val_fewshot"] if st != "ttc3600" else []) + ["test"]
        for b in bolmeler:
            p = D / f"{b}.jsonl"
            if b == "test" and not sonuc.get("dogrulama", {}).get("gecti"):
                raise SystemExit("DOGRULAMA GECMEDI -- test okunmadi")
            ev = oku_metin(p)
            sr["dosya_sha256"][b] = sha256(p)
            T, ic, YK = olc(idx, ev)
            tam = np.array([r["text"] in idx.raw for r in ev])
            agr = np.array([agresif(r["text"]) in idx.agr for r in ev])
            sr[b] = ozet(ev, T, ic, YK, tam, agr)
            idler[st][b] = {f"yk{th}": [ev[j]["id"] for j in np.where(YK[th])[0]] for th in ESIKLER}
            print(f"[{st}/{b}] n={len(ev)} yk0.8={int(YK[0.8].sum())} yk0.9={int(YK[0.9].sum())} "
                  f"tam={int(tam.sum())} agr={int(agr.sum())} {time.time()-t0:.0f}s", flush=True)
            # --- dogrulama: TTC val, referans id kumesiyle birebir
            if st == "ttc3600" and b == "val":
                ref = json.load(open(WS / "sonuclar" / "teshis_k3_ttc_tavan.json", encoding="utf-8"))["yakin_kopya_birlesik"]
                dv = {}
                for th in ESIKLER:
                    r_ids = set(ref[str(th)]["ids"]); r_n = ref[str(th)]["n"]
                    o_ids = set(idler[st][b][f"yk{th}"])
                    dv[str(th)] = {"referans_n": r_n, "olculen_n": len(o_ids),
                                   "referans_ids_tam": r_n <= 60, "id_kumesi_esit": o_ids == r_ids,
                                   "fark_ref_eksik": sorted(r_ids - o_ids), "fark_fazla": sorted(o_ids - r_ids)}
                gecti = (dv["0.8"]["olculen_n"] == 37 and len(ev) == 340 and dv["0.8"]["id_kumesi_esit"]
                         and dv["0.9"]["id_kumesi_esit"] and dv["0.9"]["olculen_n"] == dv["0.9"]["referans_n"])
                sonuc["dogrulama"] = {"gecti": bool(gecti), "ayrinti": dv}
                print("DOGRULAMA", "GECTI" if gecti else "GECMEDI", json.dumps(dv, ensure_ascii=False), flush=True)
                if not gecti:
                    json.dump(sonuc, open(WS / "sonuclar" / "yakin_kopya_dogrulama_HATA.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
                    raise SystemExit("DOGRULAMA GECMEDI -- DUR")
        # --- train-ici referans (karsilastirma): her train belgesi, KENDISI HARIC train'e gore (LOO), ayni tanim.
        # Not: vektorlestirici belgenin kendisini de iceren train'de fit edilmistir (min_df=2 sozlugu) -- kucuk iyimserlik.
        tr_ev = [{"id": r["id"], "text": r["text"], "_ti": i} for i, r in enumerate(train)]
        T, ic, YK = olc(idx, tr_ev, loo=True)
        from collections import Counter
        cr = Counter(r["text"] for r in train); ca = Counter(agresif(r["text"]) for r in train)
        tam = np.array([cr[r["text"]] > 1 for r in train]); agr = np.array([ca[agresif(r["text"])] > 1 for r in train])
        sr["train_ici_loo"] = ozet(tr_ev, T, ic, YK, tam, agr)
        print(f"[{st}/train_ici] n={len(train)} yk0.8={int(YK[0.8].sum())} yk0.9={int(YK[0.9].sum())} "
              f"tam={int(tam.sum())} agr={int(agr.sum())} {time.time()-t0:.0f}s", flush=True)
        sonuc["setler"][st] = sr
        del idx
    sonuc["sure_s"] = round(time.time() - t0, 1)
    json.dump(sonuc, open(WS / "sonuclar" / "yakin_kopya_oranlari.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    idler["_aciklama"] = {"tanim": "yk0.8 birincil (konu.md 21:06 eki), yk0.9 ek bilgi", "betik": "scripts/yakin_kopya_olc.py",
                          "betik_sha256": sonuc["betik_sha256"],
                          "kullanim": "duyarlilik analizi: preds'ten yakin kopyalar cikarilmis alt kume (yeniden kosum yok)"}
    json.dump(idler, open(WS / "sonuclar" / "yakin_kopya_idleri.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("bitti", sonuc["sure_s"], "s")


if __name__ == "__main__":
    main()
