#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""k5_test_yk_kshot.py — TANIMLAYICI teşhis (karara girmez): test yakın kopyalarının train'deki "ikizi" k-shot kümesinde mi?

Soru: TTC testinde yakın kopyalar çıkarılınca H04 − SetFit-mmpnet farkı +2.14 → +1.63 puana iniyor (k5_test_tablo.py).
Hipotez: H04'ün k-means seçimi yoğun bölgeleri (portallar arası tekrar eden ajans haberleri) temsil eden belgeleri seçtiği için
test yakın kopyalarının train ikizi k-shot kümesine rastgele seçimden daha sık giriyor.

Yöntem: yakın kopya tanımı ve train indeksi `scripts/yakin_kopya_olc.py` (sha 8f10c719…) içinden aynen içe aktarılır
(TrainIndeks, olc, oku_metin; yalnız id+text). Her test yakın kopyası (yk0.8) için "ikiz kümesi" = üç TF-IDF temsilinin her birinde
en yakın train belgesi (en fazla 3 id). Her test koşumu için kshot_ids.json okunur: ikizi k-shot'ta olan yakın kopya sayısı ve
bu belgelerde / diğer yakın kopyalarda doğruluk (preds_test.jsonl). runs/ altına yazılmaz; yeniden koşum yok; CPU ≤2 thread.

Kullanım: env/.venv/Scripts/python.exe scripts/k5_test_yk_kshot.py  → sonuclar/k5_test_yk_kshot.json
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "2"
import json
import re
import sys
from pathlib import Path

import numpy as np

WS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WS / "scripts"))
import yakin_kopya_olc as yko  # noqa: E402

SET = {"ttc": "ttc3600", "offe": "offenseval_tr", "tsat": "tsatweets"}
YONT = {"baseline_setfit_mmpnet": "setfit_mmpnet", "baseline_ft_berturk": "ft_berturk", "H04_setfit_emrecan_h02sec": "H04"}
AD_RE = re.compile(r"^\d{8}-\d{6}_test_(?P<var>.+)_(?P<set>offe|tsat|ttc)_k(?P<k>\d+)_s(?P<seed>\d+)$")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ykj = json.load(open(WS / "sonuclar" / "yakin_kopya_idleri.json", encoding="utf-8"))
    out = {"betik": "scripts/k5_test_yk_kshot.py", "yko_sha256": yko.sha256(WS / "scripts" / "yakin_kopya_olc.py"), "setler": {}}
    for kisa, st in SET.items():
        D = WS / "data" / st
        train = yko.oku_metin(D / "train.jsonl")
        tid = [r["id"] for r in train]
        test = yko.oku_metin(D / "test.jsonl")
        yk = set(ykj[st]["test"]["yk0.8"])
        ev = [r for r in test if r["id"] in yk]
        idx = yko.TrainIndeks(train)
        T, ic, YK = yko.olc(idx, ev)
        if int(YK[0.8].sum()) != len(ev):
            print(f"UYARI {st}: yeniden ölçülen yk {int(YK[0.8].sum())} != {len(ev)}")
        ikiz = {r["id"]: {tid[int(T[ad]["nn"][j])] for ad in T} for j, r in enumerate(ev)}
        kos = {}
        for d in sorted((WS / "runs").iterdir()):
            m = AD_RE.match(d.name)
            if not m or m["set"] != kisa or m["var"] not in YONT:  # keşifsel E2/E3 varyantları (2026-10-22 eki) dışarıda
                continue
            y = YONT[m["var"]]
            ks = set(json.load(open(d / "kshot_ids.json", encoding="utf-8"))["ids"])
            pr = {}
            with open(d / "preds_test.jsonl", encoding="utf-8") as f:
                for ln in f:
                    r = json.loads(ln)
                    if r["id"] in yk:
                        pr[r["id"]] = int(r["y"] == r["tahmin"])
            ic_ks = [i for i in yk if ikiz[i] & ks]
            dis = [i for i in yk if not (ikiz[i] & ks)]
            kos.setdefault(y, []).append(dict(run=d.name, k=int(m["k"]), seed=int(m["seed"]), n_ikiz_kshotta=len(ic_ks),
                                              dogru_ikiz_kshotta=sum(pr[i] for i in ic_ks), dogru_diger=sum(pr[i] for i in dis),
                                              n_diger=len(dis)))
        oz = {}
        for y, L in kos.items():
            n_ic = sum(r["n_ikiz_kshotta"] for r in L)
            oz[y] = dict(kosum=len(L), ort_ikiz_kshotta_kosum_basina=n_ic / len(L),
                         ikiz_kshotta_k={k: float(np.mean([r["n_ikiz_kshotta"] for r in L if r["k"] == k])) for k in (2, 4, 8, 16, 32)},
                         dogruluk_ikiz_kshotta=(sum(r["dogru_ikiz_kshotta"] for r in L) / n_ic) if n_ic else None,
                         dogruluk_diger=sum(r["dogru_diger"] for r in L) / max(1, sum(r["n_diger"] for r in L)))
        out["setler"][kisa] = dict(n_yk=len(ev), ozet=oz, kosumlar=kos)
        print(kisa, len(ev), json.dumps(oz, ensure_ascii=False))
    with open(WS / "sonuclar" / "k5_test_yk_kshot.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
