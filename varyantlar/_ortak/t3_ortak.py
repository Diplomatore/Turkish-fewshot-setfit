# -*- coding: utf-8 -*-
"""
varyantlar/_ortak/t3_ortak.py — K4 tur-3 sarmalayıcılarının (H05a, H05b, H06a, H06b) ortak parçaları.

YENİ dosya (yalnız ekler). H01–H04 sarmalayıcıları, `ortak.py`, `varyant_kosum.py`, `scripts/rakip_kos.py` ve `rakip/`
DEĞİŞTİRİLMEZ, içe de aktarılmaz (H04'ün fonksiyonları burada KOPYA olarak durur; satır satır aynı mantık, kaynak notu her
fonksiyonda). Böylece donmuş tur-1/tur-2 eserlerine bağımlılık yoktur.

İçerik
- secim_yamala(...)       : H04 `create_samples_yamala` (= H02 seçicisi) kopyası — havuz create_samples(df,10·k,seed),
                            seçim dosyadan; mekanik denetim (havuz içinde, train'de, sınıf başına tam k, yinelenen yok).
                            Tek fark: `ort_uz` burada hesaplanmaz (önekli metinden yanlış çıkardı) → `ham_ort_uzunluk`.
- secim_dosyasi_oku(p)    : dosyayı TEK okumayla hem sha256'lar hem ayrıştırır (H04 deseni).
- onek_okuyucu_kur(...)   : `rk.oku_jsonl`'ı sarar (H03 deseni): ilgili setin train/val/val_fewshot satırlarının `text`
                            alanına `onek_uygula` (saf, etiketsiz, deterministik). onek == "" → metin bit-bit aynı.
                            test.jsonl okunmaya çalışılırsa koşum düşer (test kilidi).
- onek_uygula(metin, onek): saf fonksiyon: onek + metin.
- gozlemci_kur()          : SetFitModel.from_pretrained'ı SARAR (aynı nesne; H01/H04 yakalayıcısı) + GÖZLEMCİLER:
                            setfit.Trainer.__init__ (train_dataset["text"]) ve SetFitModel.predict_proba (girdi metinleri)
                            → modele GERÇEKTEN giden metinler kaydedilir; hiçbir değer değiştirilmez.
- govde_ozellikleri(m)    : H04/H01 alanları + govde_moduller (modül sınıf adları, "A,B,C") + govde_normalize (1/0).
- preds_uzunluk_ham(...)  : preds_val.jsonl `uzunluk_kar` = ÖZGÜN metin uzunluğu (ebeveynle aynı anlam; H03 deseni),
                            modele giden uzunluk `uzunluk_kar_girdi`. Yalnız önek ≠ "" iken dosyaya yazar.
- ham_metinler(set_adi)   : data/<set>/train.jsonl id → özgün metin (salt-okunur).
"""
import hashlib
import json
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
BOLMELER = ("train", "val", "val_fewshot")


# ───────────────────────── seçim ─────────────────────────
def secim_dosyasi_oku(dosya: Path):
    ham = Path(dosya).read_bytes()
    return hashlib.sha256(ham).hexdigest(), json.loads(ham.decode("utf-8"))


def secim_yamala(set_adi, k, seed, secim_kaydi, havuz_carpan=10):
    """varyantlar/H04_emrecan_h02sec/varyant_kos.py::create_samples_yamala KOPYASI (= H02 seçicisi, satır satır).
    secim_kaydi None → havuzun sınıf başına ilk k'sı (= create_samples(df,k,seed))."""
    import pandas as pd
    import setfit.data as sd
    asil = getattr(sd, "_asil_create_samples", sd.create_samples)   # aynı süreçte ikinci yamada zincirlenmesin
    sd._asil_create_samples = asil
    durum = {}

    def secici(df, sample_size, seed_):
        if sample_size != k or seed_ != seed:
            raise SystemExit(f"HATA: beklenmeyen create_samples çağrısı ({sample_size}, {seed_})")
        havuz = asil(df, havuz_carpan * k, seed)
        siniflar = list(df["label"].unique())
        if secim_kaydi is not None:
            if [int(c) for c in siniflar] != secim_kaydi["sinif_sirasi"] or secim_kaydi["k"] != k:
                raise SystemExit("HATA: seçim dosyası bu (set,k) ile uyuşmuyor")
            hedef = {str(int(c)): set(secim_kaydi["ids_sinif"][str(int(c))]) for c in siniflar}
        else:
            hedef = {str(int(c)): set(havuz[havuz.label == c]["id"].iloc[:k]) for c in siniflar}
        parcalar = []
        for c in siniflar:
            hv = havuz[havuz.label == c]
            parcalar.append(hv[hv["id"].isin(hedef[str(int(c))])])   # havuz (= ebeveyn örnekleyicisi) sırası korunur
        sec = pd.concat(parcalar)
        ids = list(sec["id"])
        tr_ids = set(df["id"])
        gecerli = (len(ids) == len(set(ids)) == k * len(siniflar)
                   and all((sec["label"] == c).sum() == k for c in siniflar)
                   and set(ids) <= set(havuz["id"]) and set(ids) <= tr_ids)
        if not gecerli:
            raise SystemExit(f"HATA: seçim mekanik denetimi geçmedi ({set_adi} k={k} s={seed})")
        durum.update(ids=ids, n_sinif=len(siniflar), gecerli=gecerli,
                     havuz_sinif={str(int(c)): list(havuz[havuz.label == c]["id"]) for c in siniflar})
        return sec

    sd.create_samples = secici
    return durum


def ham_metinler(set_adi):
    with open(WS / "data" / set_adi / "train.jsonl", encoding="utf-8") as f:
        return {r["id"]: r["text"] for r in map(json.loads, f) if r}


def ham_ort_uzunluk(set_adi, ids):
    m = ham_metinler(set_adi)
    return float(sum(len(m[i]) for i in ids) / len(ids))


# ───────────────────────── önek ─────────────────────────
def onek_uygula(metin: str, onek: str) -> str:
    """Saf, etiketsiz, deterministik: modele giden metin = önek + özgün metin. onek "" → metin aynen (aynı nesne)."""
    return onek + metin if onek else metin


def onek_okuyucu_kur(rk, set_adi, onek):
    """rk.oku_jsonl'ı sarar (H03 okuyucu deseni). → kayit: bolme → {id: (ham_metin, girdi_metni)}"""
    veri_dizin = (WS / "data" / set_adi).resolve()
    asil_oku = rk.oku_jsonl
    kayit = {}

    def sarili_oku(yol):
        yol = Path(yol)
        if yol.name == "test.jsonl":
            raise SystemExit("HATA: test bölmesi okunamaz (test kilidi, K5'e kadar)")
        rows = asil_oku(yol)
        bolme = yol.stem
        if yol.resolve().parent != veri_dizin or bolme not in BOLMELER:
            return rows
        kb = kayit.setdefault(bolme, {})
        for r in rows:
            ham = r["text"]
            yeni = onek_uygula(ham, onek)
            kb[r["id"]] = (ham, yeni)
            r["text"] = yeni
        return rows

    rk.oku_jsonl = sarili_oku          # main() içindeki tüm okumalar modül global'i üzerinden bu fonksiyona gelir
    return kayit


def preds_uzunluk_ham(run_dir: Path, kayit, onek):
    """preds_val.jsonl: uzunluk_kar = özgün metin uzunluğu (ebeveynle aynı anlam), uzunluk_kar_girdi = modele giden."""
    if not onek:
        return 0
    p = run_dir / "preds_val.jsonl"
    preds = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    tmp = p.with_suffix(".jsonl.tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        for pr in preds:
            ham, yeni = kayit[pr["bolme"]][pr["id"]]
            pr["uzunluk_kar"] = len(ham)
            pr["uzunluk_kar_girdi"] = len(yeni)
            f.write(json.dumps(pr, ensure_ascii=False) + "\n")
    tmp.replace(p)
    return len(preds)


# ───────────────────────── model yakalayıcı + gözlemciler ─────────────────────────
def gozlemci_kur():
    """from_pretrained SARILIR (aynı nesne döner; H01/H04 yakalayıcısıyla aynı). Gözlemciler yalnız KAYDEDER:
    yak["egitim_metin"] : setfit.Trainer'a verilen train_dataset["text"] (liste kopyası)
    yak["cikarim_metin"]: SetFitModel.predict_proba'ya giden metinler (çağrı sırasıyla, birleşik)."""
    import setfit
    yak = {"egitim_metin": [], "cikarim_metin": [], "n_predict": 0}
    asil_fp = setfit.SetFitModel.from_pretrained

    def sarili_fp(*a, **k):
        m = asil_fp(*a, **k)
        yak["model"] = m
        return m

    setfit.SetFitModel.from_pretrained = staticmethod(sarili_fp)

    asil_init = setfit.Trainer.__init__

    def sarili_init(self, *a, **k):
        ds = k.get("train_dataset")
        if ds is not None and "text" in getattr(ds, "column_names", []):
            yak["egitim_metin"] = list(ds["text"])
        return asil_init(self, *a, **k)

    setfit.Trainer.__init__ = sarili_init

    asil_pp = setfit.SetFitModel.predict_proba

    def sarili_pp(self, inputs, *a, **k):
        if isinstance(inputs, (list, tuple)) and (not inputs or isinstance(inputs[0], str)):
            yak["cikarim_metin"].extend(inputs)
            yak["n_predict"] += 1
        return asil_pp(self, inputs, *a, **k)

    setfit.SetFitModel.predict_proba = sarili_pp
    return yak


def onek_ozeti(yak, onek, n_train_beklenen, n_cikarim_beklenen):
    """Modele giden metinlerin önek denetimi (kart: eğitim ve çıkarım metinlerinin TAMAMI önekle başlar)."""
    E, C = yak["egitim_metin"], yak["cikarim_metin"]
    e_ok = sum(1 for t in E if onek and t.startswith(onek))
    c_ok = sum(1 for t in C if onek and t.startswith(onek))
    tam = bool(onek) and len(E) == n_train_beklenen and len(C) == n_cikarim_beklenen and e_ok == len(E) and c_ok == len(C)
    return {"onek": onek, "onek_uygulandi": int(tam), "onek_n_egitim_metin": len(E), "onek_n_egitim_onekli": e_ok,
            "onek_n_cikarim_metin": len(C), "onek_n_cikarim_onekli": c_ok,
            "onek_cift": int(any(t.startswith(onek + onek) for t in E + C)) if onek else 0}


def govde_ozellikleri(model):
    """H01/H04 ile AYNI alanlar + govde_moduller + govde_normalize (yüklenen modülden okunur, argüman yankısı değil)."""
    body = model.model_body
    tr = body[0]
    am = tr.auto_model
    pool = body[1].get_config_dict() if len(body) > 1 else {}
    moduller = [type(m).__name__ for m in body]
    return {"govde_max_seq_length": int(body.max_seq_length), "govde_mimari": type(am).__name__,
            "govde_tokenizer": type(tr.tokenizer).__name__, "govde_sozluk": int(am.get_input_embeddings().weight.shape[0]),
            "govde_havuzlama": pool.get("pooling_mode", "?"), "govde_modul_sayisi": len(body),
            "govde_gomme_donuk": int(not am.get_input_embeddings().weight.requires_grad),
            "govde_grad_ckpt": int(bool(getattr(am, "is_gradient_checkpointing", False))),
            "govde_moduller": ",".join(moduller), "govde_normalize": int("Normalize" in moduller)}


def kshot_karsilastir(kosum_ids, ref_run):
    """ref_run (Path) koşumunun kshot_ids.json'ı ile sıra dahil karşılaştırma."""
    r_ids = list(json.loads((ref_run / "kshot_ids.json").read_text(encoding="utf-8"))["ids"])
    return int(list(kosum_ids) == r_ids), len(set(kosum_ids) - set(r_ids))


def metrik_ayni(m, ref_run):
    r = json.loads((ref_run / "metrics.json").read_text(encoding="utf-8"))
    return int(r.get("valfs_macro_f1") == m.get("valfs_macro_f1") and r.get("val_macro_f1") == m.get("val_macro_f1"))


def stdout_utf8():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
    except Exception:
        pass
