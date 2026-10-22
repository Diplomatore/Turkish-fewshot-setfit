#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H06a — k-means k-shot seçimi, gömme uzayı mmpnet → emrecan (kart: hipotezler/H06a.md "Değişen tek şey"). CPU; GPU'ya DOKUNMAZ.

Tanım (karttan): H02 `sec.py` ile aynı işlem zinciri, yalnız gömme kaynağı değişir:
  havuz(set,k,seed) = setfit.data.create_samples(df_train, 10·k, seed)          (H02 sec.havuzlar — içe aktarılır, değişmez)
  her sınıf c: X_c = emrecan/bert-base-turkish-cased-mean-nli-stsb-tr @7e10e2fb ön-eğitimli (SetFit-öncesi) gömmeleri,
     max_seq_length 256, mean pooling, L2-normalize;  KMeans(n_clusters=k, n_init=10, random_state=seed);
     her küme merkezine en yakın GERÇEK üye (H02 sec.kmeans_sec — içe aktarılır, değişmez).
  Yalnız train metni + sınıf etiketi; val/test okunmaz.
Gömme kapsamı: H02 ile aynı daraltma — 5 seed × k=32 havuzlarının birleşimi (küçük k havuzları bunların öneki; H02
sec.havuzlar bunu assert eder). KMeans yalnız havuz noktalarını gördüğünden seçim tüm-train gömmesiyle aynıdır.
Varyant H02 dosyalarını DEĞİŞTİRMEZ (yalnız `sec` modülünü içe aktarır; H02 önbelleği/kshot'u yalnız okunur — burada okunmaz bile,
yalnız ortak id oranı için H02 kshot dosyaları okunur).

Alt komutlar (WS kökü, deney venv'i):
  python varyantlar/H06a_emrecan_emsec/sec_emrecan.py gomme [--thread 4]   # eksik gömmeler, set başına TEK encode çağrısı
  python varyantlar/H06a_emrecan_emsec/sec_emrecan.py sec                  # 50 seçim dosyası + kshot/_ozet.json
Çıktı: cache/<set>_emrecan7e10e2fb_L256.{npz,meta.json} · kshot/<set>_k<k>_s<seed>.json · kshot/_ozet.json
"""
import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
sys.path.insert(0, str(WS / "varyantlar" / "H02_kmeans"))
import sec as h02sec  # noqa: E402  (HF ortamı + havuzlar + kmeans_sec — H02'nin birebir kodu; salt-okunur içe aktarma)

GOVDE = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
GOVDE_SHA = "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"
MAX_LEN = 256
CACHE = HERE / "cache"
KSHOT = HERE / "kshot"
SECIM_GOMME = f"emrecan@{GOVDE_SHA[:8]}"


def cache_yol(set_adi):
    return CACHE / f"{set_adi}_emrecan{GOVDE_SHA[:8]}_L{MAX_LEN}.npz"


def cache_oku(set_adi):
    import numpy as np
    p = cache_yol(set_adi)
    if not p.exists():
        return {}
    z = np.load(p, allow_pickle=False)
    return dict(zip([str(x) for x in z["ids"]], z["emb"]))


def cmd_gomme(a):
    import numpy as np
    import torch
    torch.set_num_threads(a.thread)
    from huggingface_hub import snapshot_download
    from sentence_transformers import SentenceTransformer
    CACHE.mkdir(exist_ok=True)
    yol = snapshot_download(GOVDE, revision=GOVDE_SHA, local_files_only=True,
                            allow_patterns=["*.json", "*.txt", "*.safetensors"])
    model = None
    for set_adi in h02sec.SETLER:
        df, H = h02sec.havuzlar(set_adi)
        gerek = sorted(set().union(*[set(h["id"]) for h in H.values()]))
        metin = dict(zip(df["id"], df["text"]))
        var = cache_oku(set_adi)
        eksik = [i for i in gerek if i not in var]
        print(f"[gomme] {set_adi}: havuz birleşimi {len(gerek)} id, önbellekte {len(var)}, eksik {len(eksik)}", flush=True)
        if not eksik:
            continue
        if model is None:
            model = SentenceTransformer(yol, device="cpu")
            model.max_seq_length = MAX_LEN
            assert [type(m).__name__ for m in model] == ["Transformer", "Pooling"], model
            assert model[1].get_config_dict().get("pooling_mode", "mean") == "mean", model[1].get_config_dict()
            assert str(model.device) == "cpu", model.device
        t0 = time.time()
        E = model.encode([metin[i] for i in eksik], batch_size=64, normalize_embeddings=True,
                         convert_to_numpy=True, show_progress_bar=False).astype(np.float32)
        var.update(zip(eksik, E))
        ids = sorted(var)
        np.savez(cache_yol(set_adi), ids=np.array(ids), emb=np.stack([var[i] for i in ids]))
        meta = {"govde": GOVDE, "sha": GOVDE_SHA, "max_seq_length": MAX_LEN, "pooling": "mean", "l2_normalize": True,
                "cihaz": "cpu", "thread": a.thread, "torch": torch.__version__, "n": len(ids),
                "kapsam": "5 seed x k=32 havuz birlesimi (yalniz train)", "guncelleme": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "sure_sn": round(time.time() - t0, 1)}
        cache_yol(set_adi).with_suffix(".meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[gomme] {set_adi}: +{len(eksik)} gömme {time.time() - t0:.0f} s; önbellek {len(ids)}/{len(gerek)}", flush=True)
    return 0


def cmd_sec(a):
    import numpy as np
    KSHOT.mkdir(exist_ok=True)
    ozet = []
    for set_adi, kisa in h02sec.SETLER.items():
        df, H = h02sec.havuzlar(set_adi)
        E = cache_oku(set_adi)
        metin = dict(zip(df["id"], df["text"]))
        etiket = dict(zip(df["id"], df["label"]))
        siniflar = list(df["label"].unique())
        for seed in h02sec.SEEDLER:
            for k in h02sec.KLAR:
                hv = H[(k, seed)]
                ids_sinif, inert, dold = {}, {}, 0
                for c in siniflar:
                    pid = list(hv[hv.label == c]["id"])
                    eksik = [i for i in pid if i not in E]
                    if eksik:
                        raise SystemExit(f"HATA: {set_adi} {len(eksik)} havuz id'sinin emrecan gömmesi yok → önce `gomme`")
                    X = np.stack([E[i] for i in pid]).astype(np.float64)
                    secr, d_, inr = h02sec.kmeans_sec(X, k, seed)
                    ids_sinif[str(int(c))] = [pid[i] for i in secr]
                    inert[str(int(c))] = round(inr, 8)
                    dold += d_
                ids = [i for c in siniflar for i in ids_sinif[str(int(c))]]
                eb = [i for c in siniflar for i in list(hv[hv.label == c]["id"])[:k]]
                h02 = json.loads((h02sec.KSHOT / f"{set_adi}_k{k}_s{seed}.json").read_text(encoding="utf-8"))["ids"]
                assert len(ids) == len(set(ids)) == k * len(siniflar)
                assert all(etiket[i] == int(c) for c in siniflar for i in ids_sinif[str(int(c))])
                assert set(ids) <= set(hv["id"])
                kayit = {"set": set_adi, "k": k, "seed": seed, "yontem": "kmeans_merkez_en_yakin_uye",
                         "havuz": f"create_samples(df_train, {h02sec.HAVUZ_CARPAN}*k, seed)",
                         "havuz_boyutu_sinif": h02sec.HAVUZ_CARPAN * k,
                         "gomme": {"govde": GOVDE, "sha": GOVDE_SHA, "max_seq_length": MAX_LEN, "pooling": "mean",
                                   "l2_normalize": True, "cihaz": "cpu"},
                         "secim_gomme": SECIM_GOMME,
                         "kmeans": {"n_clusters": k, "n_init": 10, "random_state": seed},
                         "sinif_sirasi": [int(c) for c in siniflar], "ids_sinif": ids_sinif, "ids": ids,
                         "ebeveyn_ids": eb, "ayni_ebeveyn": ids == eb, "ebeveynden_farkli_id": len(set(ids) - set(eb)),
                         "h02_ids": h02, "ayni_H02": ids == h02, "ortak_H02": len(set(ids) & set(h02)),
                         "bos_kume_doldurma": dold, "inertia_sinif": inert}
                p = KSHOT / f"{set_adi}_k{k}_s{seed}.json"
                p.write_text(json.dumps(kayit, ensure_ascii=False, indent=1), encoding="utf-8")
                pos = [i for i in ids if etiket[i] == 2] if kisa == "tsat" else []
                url = lambda L: round(sum(bool(re.search(r"\bURL\b", metin[i])) for i in L) / len(L), 3) if L else None  # noqa: E731
                cin = lambda L: round(sum(bool(re.search(r"\(@ |I['’]m at", metin[i])) for i in L) / len(L), 3) if L else None  # noqa: E731
                off = [len(metin[i]) for i in ids if etiket[i] == 1] if kisa == "offe" else []
                ozet.append({"set": kisa, "k": k, "seed": seed, "n": len(ids), "ortak_H02": kayit["ortak_H02"],
                             "ayni_H02": kayit["ayni_H02"], "farkli_id_ebeveyn": kayit["ebeveynden_farkli_id"],
                             "bos_kume": dold, "ort_uzunluk_sec": round(float(np.mean([len(metin[i]) for i in ids])), 2),
                             "ort_uzunluk_OFF": round(float(np.mean(off)), 2) if off else None,
                             "pos_url_sec": url(pos), "pos_checkin_sec": cin(pos),
                             "dosya": p.name, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()})
    (KSHOT / "_ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1), encoding="utf-8")
    top_n = sum(r["n"] for r in ozet)
    top_o = sum(r["ortak_H02"] for r in ozet)
    print(f"[sec] {len(ozet)} seçim dosyası → {KSHOT}; H02 ile ortak id {top_o}/{top_n} = %{100 * top_o / top_n:.1f}; "
          f"H02 ile birebir aynı dosya {sum(r['ayni_H02'] for r in ozet)}; boş küme {sum(r['bos_kume'] for r in ozet)}")
    return 0


def gpu_koruma():
    """GPU KORUMASI: torch.cuda saf Python düzeyinde "cihaz yok" (Windows'ta CUDA_VISIBLE_DEVICES güvenilmez; günlük 14:49)."""
    import torch
    torch.cuda.is_available = lambda: False
    torch.cuda.device_count = lambda: 0


def main():
    gpu_koruma()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    g = sp.add_parser("gomme")
    g.add_argument("--thread", type=int, default=4)
    sp.add_parser("sec")
    a = p.parse_args()
    return cmd_gomme(a) if a.cmd == "gomme" else cmd_sec(a)


if __name__ == "__main__":
    sys.exit(main())
