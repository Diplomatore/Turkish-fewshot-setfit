# -*- coding: utf-8 -*-
"""K2 veri hazirlama — 1.8 Turkce az-ornekli metin siniflandirma (SetFit).

Yeniden uretilebilir ve idempotent:
  * Ham dosyalar sabit commit/sha'li URL'lerden data/raw/ altina indirilir; dosya zaten varsa
    indirilmez, sha256'si data/raw/raw_lock.json ile karsilastirilir (uyusmazlik = hata).
  * Split'ler seed=42 ile uretilir ve data/splits/<set>_seed42.json'a yazilir; dosya varsa
    yeniden uretilmez, okunur (--yeniden-split verilmedikce). Kosumlar bu dosyalari okur.
  * Cikti: data/<set>/{train,val,test,val_fewshot}.jsonl  alanlar {"id","text","label","label_text"}
    + data/data_manifest.json + data/_tablolar.md (manifestin sayisal tablolari).

Kullanim (WS kokunden):
  env/.venv-veri/Scripts/python.exe scripts/veri_hazirla.py
Ortam: env/.venv-veri (uv, Python 3.11; numpy, huggingface_hub<1). RAR acmak icin Windows
yerlesik bsdtar (C:/Windows/System32/tar.exe, libarchive) -> yoksa rarfile yedegi.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import unicodedata
import urllib.request
from pathlib import Path

import numpy as np

WS = Path(__file__).resolve().parents[1]
DATA = WS / "data"
RAW = DATA / "raw"
SPLITS = DATA / "splits"
os.environ.setdefault("HF_HOME", str(DATA / "hf_cache"))

SEED = 42
ORAN = {"train": 0.8, "val": 0.1, "test": 0.1}
FEWSHOT_PER_CLASS = 100

TTC_COMMIT = "e72a02dc79403a754b2964f81ca1ab43bfbd36e6"
TSAT_COMMIT = "9647a08a9f0f6ac117d6f79a65578315b27682d9"
SST5_SHA = "e51bdcd8cd3a30da231967c1a249ba59361279a3"
CR_SHA = "c9ccf96a8fea3c88f5573b8a11228e0122a3c7cc"

KAYNAK = {
    "ttc3600": [
        (f"https://raw.githubusercontent.com/denopas/TTC-3600/{TTC_COMMIT}/TTC-3600_Orj.rar",
         "ttc3600/TTC-3600_Orj.rar"),
    ],
    "tsatweets": [
        (f"https://raw.githubusercontent.com/sercankulcu/sentiment-analysis-of-tweets-in-Turkish/"
         f"{TSAT_COMMIT}/training%20data/{f}.txt", f"tsatweets/{f}.txt")
        for f in ("positive", "notr", "negative")
    ],
    "offenseval_tr": [
        ("https://coltekin.github.io/offensive-turkish/offenseval2020-turkish.zip",
         "offenseval_tr/offenseval2020-turkish.zip"),
    ],
}
HF_KAYNAK = {
    "sst5": ("SetFit/sst5", SST5_SHA, ["train.jsonl", "dev.jsonl", "test.jsonl", "README.md"]),
    "sentevalcr": ("SetFit/SentEval-CR", CR_SHA, ["train.jsonl", "test.jsonl", "README.md"]),
}

LABELS = {
    "ttc3600": ["ekonomi", "kultursanat", "saglik", "siyaset", "spor", "teknoloji"],
    "tsatweets": ["negative", "notr", "positive"],
    "offenseval_tr": ["NOT", "OFF"],
}


# ----------------------------------------------------------------------------- yardimcilar
def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def indir(url: str, hedef: Path) -> None:
    if hedef.exists() and hedef.stat().st_size > 0:
        return
    hedef.parent.mkdir(parents=True, exist_ok=True)
    tmp = hedef.with_suffix(hedef.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "veri_hazirla.py"})
    with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
        shutil.copyfileobj(r, f)
    tmp.replace(hedef)


def kilit_dogrula(dosyalar: dict[str, str]) -> dict:
    """dosyalar: rel_path -> url. raw_lock.json ile sha256 karsilastir (ilk kosumda yazar)."""
    lock_p = RAW / "raw_lock.json"
    lock = json.loads(lock_p.read_text(encoding="utf-8")) if lock_p.exists() else {}
    for rel, url in dosyalar.items():
        p = RAW / rel
        s = sha256(p)
        if rel in lock and lock[rel]["sha256"] != s:
            raise SystemExit(f"[HATA] {rel} sha256 kilitle uyusmuyor: {s} != {lock[rel]['sha256']}")
        lock.setdefault(rel, {"url": url, "sha256": s, "bytes": p.stat().st_size,
                              "indirme_tarihi": dt.date.today().isoformat()})
    lock_p.write_text(json.dumps(lock, ensure_ascii=False, indent=2), encoding="utf-8")
    return lock


def turkce_lower(t: str) -> str:
    return t.replace("İ", "i").replace("I", "ı").lower()


URL_RE = re.compile(r"(https?://\S+|www\.\S+|\bURL\b)", re.I)
MENTION_RE = re.compile(r"@\w+")
WS_RE = re.compile(r"\s+")


def norm_key(t: str) -> str:
    """Normalize eslesme anahtari: NFC, URL->URL, @x->@USER, Turkce kucuk harf, bosluk daralt."""
    t = unicodedata.normalize("NFC", t)
    t = URL_RE.sub("URL", t)
    t = MENTION_RE.sub("@USER", t)
    t = turkce_lower(t)
    return WS_RE.sub(" ", t).strip()


def exact_key(t: str) -> str:
    return t


def yaz_jsonl(p: Path, rows: list[dict]) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps({k: r[k] for k in ("id", "text", "label", "label_text")},
                               ensure_ascii=False) + "\n")


# ----------------------------------------------------------------------------- okuyucular
def rar_ac(rar: Path, hedef: Path) -> str:
    if (hedef / "TTC-3600_Orj").exists():
        return "onceden acilmis"
    hedef.mkdir(parents=True, exist_ok=True)
    bsdtar = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "tar.exe"
    if bsdtar.exists():
        subprocess.run([str(bsdtar), "-xf", str(rar), "-C", str(hedef)], check=True)
        return f"{bsdtar} -xf (libarchive)"
    import rarfile  # yedek; unrar/bsdtar gerektirir
    with rarfile.RarFile(rar) as rf:
        rf.extractall(hedef)
    return "rarfile"


def oku_ttc() -> tuple[list[dict], dict]:
    rar = RAW / "ttc3600" / "TTC-3600_Orj.rar"
    ex = RAW / "ttc3600" / "extracted"
    arac = rar_ac(rar, ex)
    rows, bos, bom = [], 0, 0
    kok = ex / "TTC-3600_Orj"
    dosyalar = sorted(kok.glob("*/*.txt"))
    for p in dosyalar:
        cat = p.parent.name
        b = p.read_bytes()
        if b.startswith(b"\xef\xbb\xbf"):
            bom += 1
        t = b.decode("utf-8-sig")
        t = WS_RE.sub(" ", unicodedata.normalize("NFC", t)).strip()
        if not t:
            bos += 1
            continue
        n = re.search(r"\((\d+)\)", p.name).group(1)
        rows.append({"id": f"ttc3600-{cat}-{int(n):03d}", "text": t,
                     "label": LABELS["ttc3600"].index(cat), "label_text": cat})
    return rows, {"acma_araci": arac, "dosya_sayisi": len(dosyalar), "bos_belge": bos,
                  "bom_li_dosya": bom, "onisleme": "UTF-8(BOM sokuldu), NFC, tum bosluk/sekme/satir sonu tek bosluga"}


def oku_tsat() -> tuple[list[dict], dict]:
    rows, bilgi = [], {"ham_satir": {}, "bos_satir": {}, "maskelenen_mention": {}, "maskelenen_url": {},
                       "url_iceren_satir": {}}
    for cls in LABELS["tsatweets"]:
        n_mention = n_url = 0
        p = RAW / "tsatweets" / f"{cls}.txt"
        lines = p.read_text(encoding="utf-8").split("\n")
        if lines and lines[-1] == "":
            lines = lines[:-1]
        bilgi["ham_satir"][cls] = len(lines)
        bos = 0
        for i, l in enumerate(lines, 1):
            t = WS_RE.sub(" ", unicodedata.normalize("NFC", l)).strip()
            if not t:
                bos += 1
                continue
            # Anonimlestirme + OffensEval resmi onislemesiyle tutarlilik: @kullanici -> @USER, URL -> URL
            n_mention += len(MENTION_RE.findall(t))
            n_url += len(re.findall(r"(https?://\S+|www\.\S+)", t, flags=re.I))
            t = MENTION_RE.sub("@USER", re.sub(r"(https?://\S+|www\.\S+)", "URL", t, flags=re.I))
            rows.append({"id": f"tsat-{cls}-{i:04d}", "text": t,
                         "label": LABELS["tsatweets"].index(cls), "label_text": cls})
        bilgi["bos_satir"][cls] = bos
        bilgi["maskelenen_mention"][cls] = n_mention
        bilgi["maskelenen_url"][cls] = n_url
        bilgi["url_iceren_satir"][cls] = sum(bool(re.search(r"\bURL\b", r["text"])) for r in rows if r["label_text"] == cls)
        bilgi[f"soru_isareti_cifti_iceren_satir(emoji kaybi?)"] = bilgi.get(
            "soru_isareti_cifti_iceren_satir(emoji kaybi?)", 0) + sum("??" in l for l in lines)
    bilgi["onisleme"] = ("satir basina bir tweet; NFC, bosluk daraltma; bos satir atildi; "
                         "@kullanici->@USER, http(s)/www URL->URL (anonimlestirme, OffensEval ile tutarlilik)")
    return rows, bilgi


def oku_offenseval() -> tuple[list[dict], list[dict], dict]:
    import zipfile
    z = RAW / "offenseval_tr" / "offenseval2020-turkish.zip"
    ex = RAW / "offenseval_tr" / "extracted"
    if not (ex / "offenseval2020-turkish").exists():
        with zipfile.ZipFile(z) as zf:
            zf.extractall(ex)
    d = ex / "offenseval2020-turkish"

    def tsv(p):
        ls = p.read_text(encoding="utf-8").split("\n")
        return [l.split("\t") for l in ls[1:] if l.strip()]

    tr = tsv(d / "offenseval-tr-training-v1" / "offenseval-tr-training-v1.tsv")
    te = tsv(d / "offenseval-tr-testset-v1" / "offenseval-tr-testset-v1.tsv")
    lab = {}
    for l in (d / "offenseval-tr-testset-v1" / "offenseval-tr-labela-v1.tsv").read_text(encoding="utf-8").split("\n"):
        if l.strip():
            i, y = l.strip().split(",")
            lab[i] = y
    assert all(len(x) == 3 for x in tr) and all(len(x) == 2 for x in te)
    mk = lambda i, t, y: {"id": f"offtr-{i}", "text": t.strip(), "label": LABELS["offenseval_tr"].index(y),
                          "label_text": y}
    train = [mk(i, t, y) for i, t, y in tr]
    test = [mk(i, t, lab[i]) for i, t in te]
    fffd = sum("\ufffd" in r["text"] for r in train + test)
    return train, test, {"resmi_train": len(train), "resmi_test": len(test),
                         "test_etiket_satiri": len(lab),
                         "u+fffd_iceren_satir(kaynakta bozuk kodlama)": fffd,
                         "onisleme": "satir satir tab ile bolundu (README: quoting yok); metin degistirilmedi (strip)"}


def oku_hf(ad: str) -> tuple[dict[str, list[dict]], dict]:
    from huggingface_hub import hf_hub_download, HfApi
    repo, sha, files = HF_KAYNAK[ad]
    info = HfApi().dataset_info(repo, revision=sha)
    meta = {"repo": repo, "revision": sha, "gated": getattr(info, "gated", None),
            "private": getattr(info, "private", None), "dosyalar": {}}
    if meta["gated"] not in (False, None):
        raise SystemExit(f"[DUR] {repo} gated={meta['gated']} — onay gerektirir, onaylanmadi.")
    out = {}
    for fn in files:
        src = Path(hf_hub_download(repo, fn, repo_type="dataset", revision=sha))
        dst = RAW / ad / fn
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists():
            shutil.copyfile(src, dst)
        meta["dosyalar"][fn] = {"sha256": sha256(dst), "bytes": dst.stat().st_size}
        if fn.endswith(".jsonl"):
            split = {"dev": "val"}.get(fn[:-6], fn[:-6])
            rows = []
            for i, l in enumerate(dst.read_text(encoding="utf-8").splitlines()):
                if not l.strip():
                    continue
                o = json.loads(l)
                rows.append({"id": f"{ad}-{split}-{i:05d}", "text": o["text"], "label": int(o["label"]),
                             "label_text": str(o.get("label_text", o["label"]))})
            out[split] = rows
    return out, meta


# ----------------------------------------------------------------------------- tekillestirme
def tekillestir(rows: list[dict], kaynak_adi: str) -> tuple[list[dict], dict]:
    """Once tam metin, sonra normalize anahtar. Ayni etiketli tekrarlarda ilk (id sirasi) tutulur;
    farkli etiketli (siniflar arasi) catisan gruplarin TUM kopyalari cikarilir."""
    rapor = {}
    cur = sorted(rows, key=lambda r: r["id"])
    for ad, kf in (("tam", exact_key), ("normalize", norm_key)):
        g = collections.OrderedDict()
        for r in cur:
            g.setdefault(kf(r["text"]), []).append(r)
        keep, dup_same, conflict_groups, conflict_rows, ornek = [], 0, 0, 0, []
        cat_pairs = collections.Counter()
        for k, rs in g.items():
            labs = {r["label"] for r in rs}
            if len(labs) > 1:
                conflict_groups += 1
                conflict_rows += len(rs)
                cat_pairs[" / ".join(sorted({r["label_text"] for r in rs}))] += 1
                if len(ornek) < 5:
                    ornek.append({"metin": rs[0]["text"][:120], "idler": [r["id"] for r in rs]})
                continue
            keep.append(rs[0])
            dup_same += len(rs) - 1
        rapor[ad] = {"girdi": len(cur), "ayni_etiketli_fazla_kopya_dusuldu": dup_same,
                     "siniflar_arasi_catisan_grup": conflict_groups,
                     "siniflar_arasi_catisan_satir_cikarildi": conflict_rows,
                     "catisma_sinif_ciftleri": dict(cat_pairs), "catisma_ornekleri": ornek,
                     "cikti": len(keep)}
        cur = keep
    rapor["toplam_dusulen"] = len(rows) - len(cur)
    rapor["kaynak"] = kaynak_adi
    return cur, rapor


# ----------------------------------------------------------------------------- split
def stratified_split(rows: list[dict], oranlar: dict[str, float], seed: int) -> dict[str, list[str]]:
    rng = np.random.default_rng(seed)
    by = collections.defaultdict(list)
    for r in sorted(rows, key=lambda r: r["id"]):
        by[r["label"]].append(r["id"])
    out = {k: [] for k in oranlar}
    for lab in sorted(by):
        ids = [by[lab][i] for i in rng.permutation(len(by[lab]))]
        n = len(ids)
        n_test = int(round(n * oranlar.get("test", 0)))
        n_val = int(round(n * oranlar.get("val", 0)))
        if "test" in oranlar:
            out["test"] += ids[:n_test]
        out["val"] += ids[n_test:n_test + n_val]
        out["train"] += ids[n_test + n_val:]
    return {k: sorted(v) for k, v in out.items()}


def fewshot_alt(val: list[dict], per_class: int, seed: int) -> list[str]:
    rng = np.random.default_rng(seed)
    by = collections.defaultdict(list)
    for r in sorted(val, key=lambda r: r["id"]):
        by[r["label"]].append(r["id"])
    out = []
    for lab in sorted(by):
        ids = by[lab]
        if len(ids) <= per_class:
            out += ids
        else:
            out += [ids[i] for i in sorted(rng.choice(len(ids), per_class, replace=False))]
    return sorted(out)


def split_dosyasi(ad: str, uret, yeniden: bool, ek: dict) -> dict:
    p = SPLITS / f"{ad}_seed{SEED}.json"
    if p.exists() and not yeniden:
        return json.loads(p.read_text(encoding="utf-8"))
    sp = uret()
    obj = {"set": ad, "seed": SEED, **ek, "uretim_tarihi": dt.date.today().isoformat(),
           "ids": sp, "sayilar": {k: len(v) for k, v in sp.items()}}
    SPLITS.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    return obj


# ----------------------------------------------------------------------------- denetim/istatistik
def sizinti(splits: dict[str, list[dict]]) -> dict:
    out = {}
    names = [n for n in ("train", "val", "test") if n in splits]
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            for ad, kf in (("tam", exact_key), ("normalize", norm_key)):
                ka = {kf(r["text"]) for r in splits[a]}
                n_b = sum(1 for r in splits[b] if kf(r["text"]) in ka)
                kb = {kf(r["text"]) for r in splits[b]}
                n_a = sum(1 for r in splits[a] if kf(r["text"]) in kb)
                out[f"{a}∩{b}_{ad}"] = {f"{a}_satir": n_a, f"{b}_satir": n_b}
    for n in names:  # bolme ici tekrar
        for ad, kf in (("tam", exact_key), ("normalize", norm_key)):
            c = collections.Counter(kf(r["text"]) for r in splits[n])
            out[f"{n}_ici_fazla_kopya_{ad}"] = sum(v - 1 for v in c.values() if v > 1)
    return out


def uzunluk(rows: list[dict]) -> dict:
    ch = sorted(len(r["text"]) for r in rows)
    wd = sorted(len(r["text"].split()) for r in rows)

    def q(a, p):
        return a[min(len(a) - 1, int(round(p * (len(a) - 1))))]
    f = lambda a: {"ort": round(statistics.fmean(a), 1), "medyan": q(a, .5), "p90": q(a, .9),
                   "p95": q(a, .95), "p99": q(a, .99), "min": a[0], "max": a[-1]}
    return {"karakter": f(ch), "kelime": f(wd),
            "kelime>128_orani": round(sum(w > 128 for w in wd) / len(wd), 4),
            "kelime>256_orani": round(sum(w > 256 for w in wd) / len(wd), 4),
            "kelime>384_orani": round(sum(w > 384 for w in wd) / len(wd), 4)}


def dagilim(rows: list[dict]) -> dict:
    c = collections.Counter(r["label_text"] for r in rows)
    return dict(sorted(c.items()))


# ----------------------------------------------------------------------------- ana akis
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--yeniden-split", action="store_true", help="split dosyalarini yeniden uret (DIKKAT)")
    args = ap.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)

    # 1) indirme + kilit
    dosyalar = {}
    for ad, lst in KAYNAK.items():
        for url, rel in lst:
            indir(url, RAW / rel)
            dosyalar[rel] = url
    lock = kilit_dogrula(dosyalar)

    man = {"olusturma": dt.datetime.now().isoformat(timespec="seconds"), "seed": SEED,
           "oranlar": ORAN, "fewshot_per_class": FEWSHOT_PER_CLASS, "betik": "scripts/veri_hazirla.py",
           "ortam": {"python": sys.version.split()[0], "numpy": np.__version__}, "ham_kilit": lock,
           "setler": {}}
    try:
        import huggingface_hub
        man["ortam"]["huggingface_hub"] = huggingface_hub.__version__
    except ImportError:
        pass

    def yaz_set(ad, splits, label_names, ek):
        out = {"label_eslemesi": {i: n for i, n in enumerate(label_names)} if label_names else None,
               **ek, "bolmeler": {}}
        for sn, rs in splits.items():
            p = DATA / ad / f"{sn}.jsonl"
            yaz_jsonl(p, sorted(rs, key=lambda r: r["id"]))
            out["bolmeler"][sn] = {"satir": len(rs), "dagilim": dagilim(rs), "sha256": sha256(p),
                                   "dosya": str(p.relative_to(WS)).replace("\\", "/"),
                                   "uzunluk": uzunluk(rs)}
        out["sizinti"] = sizinti({k: v for k, v in splits.items() if k != "val_fewshot"})
        man["setler"][ad] = out

    # 2) TTC-3600 ve TSATweets: tekillestir -> seed'li stratified 80/10/10
    for ad, okuyucu in (("ttc3600", oku_ttc), ("tsatweets", oku_tsat)):
        rows, bilgi = okuyucu()
        ham_dagilim = dagilim(rows)
        temiz, trap = tekillestir(rows, ad)
        by_id = {r["id"]: r for r in temiz}
        sp = split_dosyasi(ad, lambda: stratified_split(temiz, ORAN, SEED), args.yeniden_split,
                           {"yontem": "sinif bazli (stratified) rastgele; numpy default_rng(42).permutation, "
                                      "her sinifta ilk round(0.1n) test, sonraki round(0.1n) val, kalan train",
                            "oranlar": ORAN})
        assert set(sum(sp["ids"].values(), [])) == set(by_id), f"{ad}: split id'leri veriyle uyusmuyor"
        splits = {k: [by_id[i] for i in v] for k, v in sp["ids"].items()}
        fs = fewshot_alt(splits["val"], FEWSHOT_PER_CLASS, SEED)
        splits["val_fewshot"] = [by_id[i] for i in fs]
        yaz_set(ad, splits, LABELS[ad], {"okuma": bilgi, "ham_ornek": len(rows), "ham_dagilim": ham_dagilim,
                                         "tekillestirme": trap, "split_dosyasi": f"data/splits/{ad}_seed{SEED}.json"})

    # 3) OffensEval-TR: resmi test degismez; train tekillestir + test ile cakisanlari cikar; val=train'den %10
    tr, te, bilgi = oku_offenseval()
    tr_clean, trap = tekillestir(tr, "offenseval_tr/train")
    tek = {norm_key(r["text"]) for r in te}
    tex = {r["text"] for r in te}
    cikan = [r for r in tr_clean if r["text"] in tex or norm_key(r["text"]) in tek]
    tr_clean = [r for r in tr_clean if not (r["text"] in tex or norm_key(r["text"]) in tek)]
    trap["test_ile_cakisan_train_satiri_cikarildi"] = {"sayi": len(cikan), "idler": [r["id"] for r in cikan],
                                                       "tam_eslesen": sum(r["text"] in tex for r in cikan)}
    trap["resmi_bolmeler_arasi_cakisma_ham"] = sizinti({"train": tr, "test": te})
    by_id = {r["id"]: r for r in tr_clean}
    sp = split_dosyasi("offenseval_tr", lambda: stratified_split(tr_clean, {"train": 0.9, "val": 0.1}, SEED),
                       args.yeniden_split,
                       {"yontem": "resmi test aynen; val = temizlenmis resmi train'den sinif bazli %10 "
                                  "(numpy default_rng(42).permutation)", "oranlar": {"train": 0.9, "val": 0.1}})
    assert set(sum(sp["ids"].values(), [])) == set(by_id)
    splits = {k: [by_id[i] for i in v] for k, v in sp["ids"].items()}
    splits["test"] = te
    splits["val_fewshot"] = [by_id[i] for i in fewshot_alt(splits["val"], FEWSHOT_PER_CLASS, SEED)]
    yaz_set("offenseval_tr", splits, LABELS["offenseval_tr"],
            {"okuma": bilgi, "ham_dagilim": {"train": dagilim(tr), "test": dagilim(te)}, "tekillestirme": trap,
             "split_dosyasi": f"data/splits/offenseval_tr_seed{SEED}.json"})

    # 4) Kapi A: SetFit/sst5 (+ yedek SentEval-CR) — revizyon pinli, resmi bolmeler, dokunulmaz
    for ad in ("sst5", "sentevalcr"):
        splits, meta = oku_hf(ad)
        labs = sorted({(r["label"], r["label_text"]) for rs in splits.values() for r in rs})
        yaz_set(ad, splits, None, {"hf": meta, "label_eslemesi_kaynak": {str(a): b for a, b in labs},
                                   "not": "resmi bolmeler aynen; dev -> val.jsonl"})

    (DATA / "data_manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    tablolar(man)
    print("[OK] data/data_manifest.json + data/_tablolar.md yazildi")


def tablolar(man: dict) -> None:
    L = ["<!-- scripts/veri_hazirla.py tarafindan otomatik uretildi; elle duzenleme -->", ""]
    for ad, s in man["setler"].items():
        L.append(f"### {ad}")
        if s.get("label_eslemesi"):
            L.append("Etiket eslemesi: " + ", ".join(f"{k}={v}" for k, v in s["label_eslemesi"].items()))
        elif s.get("label_eslemesi_kaynak"):
            L.append("Etiket eslemesi (kaynak): " + ", ".join(f"{k}={v}" for k, v in s["label_eslemesi_kaynak"].items()))
        L += ["", "| bolum | satir | sinif dagilimi | sha256 (ilk 16) |", "|---|---:|---|---|"]
        for sn, b in s["bolmeler"].items():
            L.append(f"| {sn} | {b['satir']} | " + ", ".join(f"{k} {v}" for k, v in b["dagilim"].items())
                     + f" | `{b['sha256'][:16]}` |")
        L += ["", "| bolum | kar. ort | kar. medyan | kar. p95 | kar. max | kel. ort | kel. medyan | kel. p95 | "
                  "kel. p99 | kel. max | >128 kel. | >256 kel. |", "|---|" + "---:|" * 11]
        for sn, b in s["bolmeler"].items():
            u = b["uzunluk"]; c = u["karakter"]; w = u["kelime"]
            L.append(f"| {sn} | {c['ort']} | {c['medyan']} | {c['p95']} | {c['max']} | {w['ort']} | {w['medyan']} | "
                     f"{w['p95']} | {w['p99']} | {w['max']} | {u['kelime>128_orani']:.2%} | {u['kelime>256_orani']:.2%} |")
        L += ["", "Sizinti (satir sayisi; tam / normalize):", ""]
        z = s["sizinti"]
        for k, v in z.items():
            L.append(f"- {k}: {v}")
        L.append("")
    (DATA / "_tablolar.md").write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    main()
