#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
h07_muafiyet_kontrol.py — H07 kartının (hipotezler/H07.md) sabit-tahminci muafiyetiyle `farkli_seedler_farkli` ve
`kollar_farkli` denetimleri. beklenti_kontrol.py muafiyet desteklemediği için (teşhis: sonuclar/teshis-e3-H07-val-asama2.md)
bu iki kural H07 beklentilerinden çıkarıldı ve yerine bu betik koşar.

Kural: bir hücrede (varyant) iki seed'in valfs_macro_f1'i ya da iki kolun aynı (k, seed) değeri bit-bit eşitse, eşitliğe
katılan HER koşum "dejenere" olmalıdır: egitilemedi=1 (sabit tahminci) ya da valfs karışıklık matrisinde tek bir tahmin
sütunu dolu (tüm valfs örnekleri tek sınıfa). Ayrıca her hücrede seed'lerin kshot_ids'i birbirinden farklı olmalıdır
(seed bağlanmış). Düzeltme 2026-10-23 04:45: valfs skorları eşit ama preds_val.jsonl farklıysa eşitlik rastlantısaldır
(200 örnekte aynı karışıklık matrisi; ör. H07 offe k16 s3/s4) ve ihlal sayılmaz — "seed bağlanmamış"ın ölçütü tahminlerin
aynılığıdır. İhlal → rc=2.

Kullanım: python scripts/h07_muafiyet_kontrol.py [--onek test_]   (varsayılan: val koşumları)
"""
import glob
import hashlib
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
KOLLAR = ("H07_setfit_emrecan_etksiz", "H07R_setfit_emrecan_etkrast", "H07T_setfit_emrecan_etksiz_tamam")


def dejenere(r, m):
    if m.get("egitilemedi") == 1:
        return True
    k = json.loads((r / "karisiklik.json").read_text(encoding="utf-8")).get("valfs")
    dolu = [j for j in range(len(k[0])) if any(satir[j] for satir in k)]
    return len(dolu) == 1


def main():
    onek = sys.argv[sys.argv.index("--onek") + 1] if "--onek" in sys.argv else ""
    kayit = {}
    for kol in KOLLAR:
        for d in glob.glob(str(WS / "runs" / f"*_{onek}{kol}_*_k*_s*")):
            r = Path(d)
            ad = r.name.split("_", 1)[1]
            if not ad.startswith(onek + kol + "_") or not (r / "metrics.json").exists():
                continue
            v, s = ad.rsplit("_s", 1)
            hucre = v[len(onek + kol) + 1:]  # <set>_k<k>
            m = json.loads((r / "metrics.json").read_text(encoding="utf-8"))
            ids = json.loads((r / "kshot_ids.json").read_text(encoding="utf-8")) if (r / "kshot_ids.json").exists() else None
            pv = r / "preds_val.jsonl"
            ph = hashlib.sha256(pv.read_bytes()).hexdigest() if pv.exists() else r.name
            kayit[(kol, hucre, s)] = (m["valfs_macro_f1"], dejenere(r, m), json.dumps(ids, sort_keys=True), r.name, ph)
    ihlal = []
    # (1) seed'ler: eşit değer yalnız dejenere koşumlar arasında; kshot farklı
    hucreler = defaultdict(list)
    for (kol, h, s), x in kayit.items():
        hucreler[(kol, h)].append((s, x))
    for (kol, h), lst in hucreler.items():
        if len({x[2] for _, x in lst}) != len(lst):
            ihlal.append(f"kshot ayni: {kol} {h} seedler {[s for s, _ in lst]}")
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                a, b = lst[i][1], lst[j][1]
                if a[0] == b[0] and not (a[1] and b[1]) and a[4] == b[4]:
                    ihlal.append(f"seed esit, dejenere degil: {a[3]} / {b[3]}")
    # (2) kollar: aynı (hücre, seed) için eşit değer yalnız dejenere koşumlar arasında
    for (kol, h, s), a in kayit.items():
        for kol2 in KOLLAR:
            if kol2 <= kol or (kol2, h, s) not in kayit:
                continue
            b = kayit[(kol2, h, s)]
            if a[0] == b[0] and not (a[1] and b[1]) and a[4] == b[4]:
                if kol2 == KOLLAR[2] and a[2] == b[2]:
                    continue  # H07T tetiklenmemiş üçlü = H07 (kart: t_ayni=1)
                ihlal.append(f"kol esit, dejenere degil: {a[3]} / {b[3]}")
    n_dej = sum(1 for x in kayit.values() if x[1])
    print(f"H07-MUAFIYET koşum={len(kayit)} dejenere={n_dej} ihlal={len(ihlal)}")
    for x in ihlal:
        print("  IHLAL", x)
    sys.exit(2 if ihlal else 0)


if __name__ == "__main__":
    main()
