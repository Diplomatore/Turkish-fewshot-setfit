#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
analiz_tur1_secim_ortusme.py — tur-2 birleşim tasarım sorusu için kanıt (CPU; eğitim YOK, GPU'ya dokunmaz).

Soru: H01 gövdesi (emrecan) + H02 seçimi birleşiminde k-means hangi gömmeyle yapılmalı?
  (A) H02'nin mevcut seçim dosyaları (mmpnet gömmesi) aynen;  (B) aynı algoritma, emrecan ön-eğitimli gömmesiyle.
Ölçüm: aynı havuz (create_samples(df,10k,seed)), aynı KMeans(k, n_init=10, random_state=seed), yalnız gömme farklı →
  (B) seçimi ile (A) seçimi arasındaki id örtüşmesi + seçilenlerin uzunluk/URL/check-in bileşimi. Yalnız train.
Önce (A) mmpnet önbelleğinden yeniden seçilip mevcut kshot dosyalarıyla birebir eşleştiği denetlenir.
Gömme önbelleği (emrecan) scratch dizinine yazılır (--cache).

Kullanım (WS kökü): PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/analiz_tur1_secim_ortusme.py --cache <npz yolu>
Çıktı: sonuclar/tur1_secim_ortusme.csv + özet stdout
"""
import argparse, csv, json, re, sys, time
from pathlib import Path

import torch
torch.cuda.is_available = lambda: False   # GPU KORUMASI (Windows'ta CUDA_VISIBLE_DEVICES güvenilmez; günlük 14:49)
torch.cuda.device_count = lambda: 0

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "varyantlar" / "H02_kmeans"))
import sec  # noqa: E402  (HF ortamı + havuzlar + kmeans_sec — H02'nin birebir kodu)
import numpy as np  # noqa: E402

EMRECAN = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
EMRECAN_SHA = "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--cache", required=True); ap.add_argument("--thread", type=int, default=4)
    a = ap.parse_args()
    torch.set_num_threads(a.thread)
    cache = Path(a.cache)
    E2 = {}
    if cache.exists():
        z = np.load(cache, allow_pickle=False); E2 = dict(zip([str(x) for x in z["ids"]], z["emb"]))
    rows = []
    model = None
    for set_adi, kisa in sec.SETLER.items():
        df, H = sec.havuzlar(set_adi)
        metin = dict(zip(df["id"], df["text"])); etiket = dict(zip(df["id"], df["label"]))
        gerek = sorted(set().union(*[set(h["id"]) for h in H.values()]))
        eksik = [i for i in gerek if i not in E2]
        if eksik:
            if model is None:
                from huggingface_hub import snapshot_download
                from sentence_transformers import SentenceTransformer
                yol = snapshot_download(EMRECAN, revision=EMRECAN_SHA, local_files_only=True,
                                        allow_patterns=["*.json", "*.txt", "*.safetensors"])
                model = SentenceTransformer(yol, device="cpu"); model.max_seq_length = 256
                assert [type(m).__name__ for m in model] == ["Transformer", "Pooling"]
            t0 = time.time()
            X = model.encode([metin[i] for i in eksik], batch_size=64, normalize_embeddings=True, convert_to_numpy=True,
                             show_progress_bar=False).astype(np.float32)
            E2.update(zip(eksik, X)); ids = sorted(E2)
            np.savez(cache, ids=np.array(ids), emb=np.stack([E2[i] for i in ids]))
            print(f"[gomme] {set_adi}: {len(eksik)} emrecan gömmesi {time.time() - t0:.0f} s", flush=True)
        E1 = sec.cache_oku(set_adi)
        siniflar = list(df["label"].unique())
        for seed in sec.SEEDLER:
            for k in sec.KLAR:
                hv = H[(k, seed)]
                mevcut = json.loads((sec.KSHOT / f"{set_adi}_k{k}_s{seed}.json").read_text(encoding="utf-8"))["ids"]
                selA, selB = [], []
                for c in siniflar:
                    pid = list(hv[hv.label == c]["id"])
                    for E, out in [(E1, selA), (E2, selB)]:
                        X = np.stack([E[i] for i in pid]).astype(np.float64)
                        s_, _, _ = sec.kmeans_sec(X, k, seed); out += [pid[i] for i in s_]
                eb = [i for c in siniflar for i in list(hv[hv.label == c]["id"])[:k]]
                assert selA == mevcut, f"(A) yeniden üretim tutmadı {set_adi} k{k} s{seed}"
                pos = lambda L: [i for i in L if etiket[i] == 2]
                url = lambda L: float(np.mean([bool(re.search(r"\bURL\b", metin[i])) for i in L])) if L else None
                cin = lambda L: float(np.mean([bool(re.search(r"\(@ |I['’]m at", metin[i])) for i in L])) if L else None
                r = dict(set=kisa, k=k, seed=seed, n=len(selA), ortak_A_B=len(set(selA) & set(selB)),
                         ortak_A_eb=len(set(selA) & set(eb)), ortak_B_eb=len(set(selB) & set(eb)),
                         uzunluk_A=float(np.mean([len(metin[i]) for i in selA])), uzunluk_B=float(np.mean([len(metin[i]) for i in selB])),
                         uzunluk_eb=float(np.mean([len(metin[i]) for i in eb])))
                if kisa == "offe":
                    off = lambda L: float(np.mean([len(metin[i]) for i in L if etiket[i] == 1]))
                    r.update(uzunluk_OFF_A=off(selA), uzunluk_OFF_B=off(selB), uzunluk_OFF_eb=off(eb))
                else:
                    r.update(pos_url_A=url(pos(selA)), pos_url_B=url(pos(selB)), pos_url_eb=url(pos(eb)),
                             pos_checkin_A=cin(pos(selA)), pos_checkin_B=cin(pos(selB)), pos_checkin_eb=cin(pos(eb)))
                rows.append(r)
    keys = list(dict.fromkeys(k_ for r in rows for k_ in r))
    with open(WS / "sonuclar" / "tur1_secim_ortusme.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    print("(A) mmpnet seçimi mevcut kshot dosyalarını 50/50 yeniden üretti")
    for kisa in ["offe", "tsat"]:
        for k in sec.KLAR:
            rr = [r for r in rows if r["set"] == kisa and r["k"] == k]
            n = rr[0]["n"]
            msg = f"{kisa} k={k}: ortak(A,B) {np.mean([r['ortak_A_B'] for r in rr]):.1f}/{n}  ortak(A,eb) {np.mean([r['ortak_A_eb'] for r in rr]):.1f}  ortak(B,eb) {np.mean([r['ortak_B_eb'] for r in rr]):.1f}  uzunluk A/B/eb {np.mean([r['uzunluk_A'] for r in rr]):.0f}/{np.mean([r['uzunluk_B'] for r in rr]):.0f}/{np.mean([r['uzunluk_eb'] for r in rr]):.0f}"
            if kisa == "offe":
                msg += f"  OFF uz A/B/eb {np.mean([r['uzunluk_OFF_A'] for r in rr]):.0f}/{np.mean([r['uzunluk_OFF_B'] for r in rr]):.0f}/{np.mean([r['uzunluk_OFF_eb'] for r in rr]):.0f}"
            else:
                msg += f"  posURL A/B/eb {np.mean([r['pos_url_A'] for r in rr]):.2f}/{np.mean([r['pos_url_B'] for r in rr]):.2f}/{np.mean([r['pos_url_eb'] for r in rr]):.2f}  posCheckin A/B/eb {np.mean([r['pos_checkin_A'] for r in rr]):.2f}/{np.mean([r['pos_checkin_B'] for r in rr]):.2f}/{np.mean([r['pos_checkin_eb'] for r in rr]):.2f}"
            print(msg)
    tot = sum(r["n"] for r in rows)
    print(f"TOPLAM ortak(A,B) {sum(r['ortak_A_B'] for r in rows)}/{tot}; ortak(A,eb) {sum(r['ortak_A_eb'] for r in rows)}; ortak(B,eb) {sum(r['ortak_B_eb'] for r in rows)}")


if __name__ == "__main__":
    main()
