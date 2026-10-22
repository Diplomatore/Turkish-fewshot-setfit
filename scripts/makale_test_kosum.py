#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
makale_test_kosum.py — (makale için sonradan eklendi, 2026-10-04; deney-gelistirici, makale-uret Faz 1.5 madde M1)

Seed düzeyi TEST tablosu: 225 `test_` koşumunun (3 yöntem × 3 set × 5 k × 5 seed) metrics_test.json değerleri tek CSV'de.
CPU; model çalıştırmaz, test'e YENİ tahmin üretmez; runs/ ve sonuclar/ salt-okunur. Mevcut hiçbir dosya değiştirilmez.

Koşum seçimi: config.varyant = `test_<önek>_<set>_k<k>` TAM eşleşme, .done rc=0 + metrics_var, metrics_test.json mevcut.
Aynı (yöntem,set,k,seed) için ikinci koşum → HATA. Eksik hücre → HATA.
Doğrulamalar (assert):
  (1) test_macro_f1 = preds_test.jsonl'den yeniden hesap (hata_kirilim_kazanan/analiz_hata_kirilim mf1 tanımı), fark ≤ 1e-12;
  (2) hücre ortalaması ve std (ddof=1; ort5k/uc_set satırlarında seed başına ortalamanın std'si, k5_test_tablo.py tanımı) —`sonuclar/k5_test_ana_tablo.csv` 6 haneye yuvarlı olduğundan sözleşme
      round(değer, 6) ile CSV arasında |fark| ≤ 1e-9 olarak uygulanır (45 hücre + 9 set-ort5k + 3 uc_set satırı);
  (3) val_bitbit = 1 (225/225).
Çıktı: sonuclar/makale/test_kosum.csv
  sütunlar: set,k,yontem,seed,test_macro_f1,val_macro_f1,valfs_macro_f1,val_bitbit,kosum_id
Kullanım (DY kökü): PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/makale_test_kosum.py
"""
import csv, json, re, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hata_kirilim_kazanan as HK  # noqa: E402  (yalnız yardımcılar: SETS, jl, mf1; main çağrılmaz)

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = HK.WS
OUT = WS / "sonuclar" / "makale"
YONTEM = {"baseline_setfit_mmpnet": "setfit_mmpnet", "baseline_ft_berturk": "ft_berturk", "H04_setfit_emrecan_h02sec": "H04"}
KS, SEEDS, SETLER = HK.KS, HK.SEEDS, list(HK.SETS)


def topla_test():
    out = {}
    for d in sorted((WS / "runs").iterdir()):
        cp, dp = d / "config.json", d / ".done"
        if not (cp.exists() and dp.exists()):
            continue
        c = json.loads(cp.read_text(encoding="utf-8")); dn = json.loads(dp.read_text(encoding="utf-8"))
        m = re.fullmatch(r"test_(.+)_(offe|tsat|ttc)_k(\d+)", c.get("varyant", ""))
        if not m or m.group(1) not in YONTEM:
            continue
        if dn.get("rc") != 0 or not dn.get("metrics_var") or not (d / "metrics_test.json").exists():
            continue
        key = (m.group(2), int(m.group(3)), YONTEM[m.group(1)], int(c["seed"]))
        if key in out:
            sys.exit(f"HATA çift test koşumu {key}: {out[key].name} / {d.name}")
        out[key] = d
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    R = topla_test()
    beklenen = [(s, k, y, sd) for s in SETLER for k in KS for y in YONTEM.values() for sd in SEEDS]
    eksik = [x for x in beklenen if x not in R]
    assert not eksik, f"eksik test koşumu: {eksik[:5]} ({len(eksik)})"
    assert len(R) == 225, len(R)
    rows, maxfark = [], 0.0
    for key in beklenen:
        s, k, y, sd = key; d = R[key]
        mt = json.loads((d / "metrics_test.json").read_text(encoding="utf-8"))
        P = [p for p in HK.jl(d / "preds_test.jsonl") if p["bolme"] == "test"]
        yy = np.array([p["y"] for p in P]); yh = np.array([p["tahmin"] for p in P])
        f = HK.mf1(yy, yh, len(HK.SETS[s][1]))
        maxfark = max(maxfark, abs(f - mt["test_macro_f1"]))
        assert len(P) == mt["n_test"], (d.name, len(P), mt["n_test"])
        rows.append(dict(set=s, k=k, yontem=y, seed=sd, test_macro_f1=mt["test_macro_f1"], val_macro_f1=mt["val_macro_f1"],
                         valfs_macro_f1=mt["valfs_macro_f1"], val_bitbit=mt["val_bitbit"], kosum_id=d.name))
    assert maxfark <= 1e-12, f"preds yeniden hesap farkı {maxfark}"
    assert all(r["val_bitbit"] == 1 for r in rows), "val_bitbit != 1"

    # ---- ana tabloyla eşleşme (6 hane yuvarlı CSV → round(·,6) üzerinde 1e-9) ----
    ana = {(r["set"], r["k"], r["yontem"]): r for r in csv.DictReader(open(WS / "sonuclar" / "k5_test_ana_tablo.csv", encoding="utf-8"))}
    n_kontrol, maxsapma = 0, 0.0
    def kontrol(anahtar, vals, seed_ort=None):
        # ort: tüm değerlerin ortalaması; std: hücrede seed'ler arası (ddof=1); ort5k/uc_set'te k5_test_tablo.py tanımı
        # gereği seed başına ortalamanın seed'ler arası std'si (n_seed=5) — `seed_ort` ile verilir.
        nonlocal n_kontrol, maxsapma
        a = ana[anahtar]; v = np.array(vals, float)
        sd_ = np.array(seed_ort, float).std(ddof=1) if seed_ort is not None else v.std(ddof=1)
        for ad, x in [("test_f1_ort", v.mean()), ("test_f1_std", sd_)]:
            sap = abs(round(float(x), 6) - float(a[ad]))
            maxsapma = max(maxsapma, sap)
            assert sap <= 1e-9, f"ana tablo uyuşmazlığı {anahtar} {ad}: {x} vs {a[ad]}"
        assert int(a["n"]) == len(v), (anahtar, a["n"], len(v))
        n_kontrol += 1
    def seed_ortalari(filtre):
        return [np.mean([r["test_macro_f1"] for r in rows if filtre(r) and r["seed"] == sd]) for sd in SEEDS]
    for s in SETLER:
        for y in YONTEM.values():
            for k in KS:
                kontrol((s, str(k), y), [r["test_macro_f1"] for r in rows if (r["set"], r["k"], r["yontem"]) == (s, k, y)])
            fl = lambda r, s=s, y=y: (r["set"], r["yontem"]) == (s, y)
            kontrol((s, "ort5k", y), [r["test_macro_f1"] for r in rows if fl(r)], seed_ortalari(fl))
    for y in YONTEM.values():
        fl = lambda r, y=y: r["yontem"] == y
        kontrol(("uc_set", "ort5k", y), [r["test_macro_f1"] for r in rows if fl(r)], seed_ortalari(fl))
    assert n_kontrol == len(ana) == 57, (n_kontrol, len(ana))

    p = OUT / "test_kosum.csv"
    keys = ["set", "k", "yontem", "seed", "test_macro_f1", "val_macro_f1", "valfs_macro_f1", "val_bitbit", "kosum_id"]
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    print(f"yazıldı {p.relative_to(WS)}: {len(rows)} satır; preds yeniden hesap max fark {maxfark:.2e}; "
          f"ana tablo {n_kontrol}/57 satır eşleşti (round6 max sapma {maxsapma:.1e}); val_bitbit 225/225")


if __name__ == "__main__":
    main()
