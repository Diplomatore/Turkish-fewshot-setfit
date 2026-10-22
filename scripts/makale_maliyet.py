#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
makale_maliyet.py — (makale için sonradan eklendi, 2026-10-04; deney-gelistirici, makale-uret Faz 1.5 madde M6)

Hesaplama maliyeti tablosu: yöntem × set × k için eğitim süresi ve GPU bellek tepesi. CPU; salt okuma.
Birincil kaynak: sonuclar/leaderboard_kosum.csv (val koşumları; `test_` hariç). Koşum seçimi: varyant TAM eşleşme
`<önek>_<offe|tsat|ttc>_k<k>`, asama ∈ {2,3}, kisaltilmis = 0 (duman/kontrol/tekrar satırları kalıpla eşleşmez).
Hücre başına 5 seed beklenir (assert). k="tum" satırı 25 koşumun medyanıdır; orada bayraksız medyan BOŞ bırakılır
(bayraklı koşumları atmak k bileşimini değiştirir).
CPU eşzamanlılık bayrağı (manifest Belirsizlik 9; gunluk/deney-gunlugu.md satır ~172, ~194, ~227): koşum aralığı
[run_id zaman damgası, bitis] aşağıdaki pencerelerden biriyle kesişirse `cpu_bayrak=1`. Bu koşumların egitim_sure_sn'i
şişmiş olabilir (doğruluk etkilenmez). Medyan hem tümü hem bayraksız verilir.
Ek çapraz denetim sütunu: test koşumlarının metrics.json egitim_sure_sn medyanı (aynı yapılandırmanın yeniden eğitimi; K5 test
kuyrukları GPU'da seri koştu — gunluk ~291). Test koşum listesi M1 çıktısından (sonuclar/makale/test_kosum.csv) alınır.
Çıktı: sonuclar/makale/maliyet.csv
Kullanım (DY kökü): PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/makale_maliyet.py
"""
import csv, json, re, sys
from datetime import datetime
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
OUT = WS / "sonuclar" / "makale"
ONEK = {"baseline_setfit_mmpnet": "setfit_mmpnet", "baseline_ft_berturk": "ft_berturk", "H01_setfit_emrecan": "H01",
        "H02_setfit_mmpnet_kmeans": "H02", "H03_setfit_mmpnet_metasil": "H03", "H04_setfit_emrecan_h02sec": "H04",
        "H05a_setfit_e5_h02sec": "H05a", "H06a_setfit_emrecan_emsec": "H06a"}
TEST_YONTEM = {"setfit_mmpnet": "setfit_mmpnet", "ft_berturk": "ft_berturk", "H04": "H04"}
PENCERE = [("H04 GPU + CPU seçim gömmesi", "2026-10-01T23:59:00", "2026-10-02T00:35:00"),
           ("H05a GPU + CPU e5 gömmesi", "2026-10-02T00:55:00", "2026-10-02T01:10:00"),
           ("TTC baseline GPU + CPU gömme", "2026-10-02T03:59:00", "2026-10-02T04:45:00")]
KS, SETLER = [2, 4, 8, 16, 32], ["offe", "tsat", "ttc"]


def fl(x):
    return None if x in (None, "") else float(x)


def med(xs):
    xs = [x for x in xs if x is not None]
    return round(float(np.median(xs)), 2) if xs else None


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pen = [(a, datetime.fromisoformat(b), datetime.fromisoformat(c)) for a, b, c in PENCERE]
    R = {}
    for r in csv.DictReader(open(WS / "sonuclar" / "leaderboard_kosum.csv", encoding="utf-8")):
        m = re.fullmatch(r"(.+)_(offe|tsat|ttc)_k(\d+)", r["varyant"])
        if not m or m.group(1) not in ONEK or r["asama"] not in ("2", "3") or r["kisaltilmis"] != "0":
            continue
        bas = datetime.strptime(r["run_id"][:15], "%Y%m%d-%H%M%S"); bit = datetime.fromisoformat(r["bitis"])
        r["_bayrak"] = [a for a, p0, p1 in pen if bas <= p1 and bit >= p0]
        key = (ONEK[m.group(1)], m.group(2), int(m.group(3)))
        R.setdefault(key, []).append(r)
    # test koşumları (çapraz denetim)
    TS = {}
    for t in csv.DictReader(open(OUT / "test_kosum.csv", encoding="utf-8")):
        met = json.loads((WS / "runs" / t["kosum_id"] / "metrics.json").read_text(encoding="utf-8"))
        TS.setdefault((TEST_YONTEM[t["yontem"]], t["set"], int(t["k"])), []).append(
            (met.get("egitim_sure_sn"), met.get("gpu_bellek_tepe_mb")))
    rows = []
    for (y, s, k), rr in sorted(R.items(), key=lambda x: (list(ONEK.values()).index(x[0][0]), SETLER.index(x[0][1]), x[0][2])):
        seeds = sorted(int(r["seed"]) for r in rr)
        assert seeds == [0, 1, 2, 3, 4], (y, s, k, seeds)
    def satir(y, s, k, rr, ts):
        bay = [r for r in rr if r["_bayrak"]]
        temiz = [r for r in rr if not r["_bayrak"]]
        return dict(yontem=y, set=s, k=k, n_kosum=len(rr),
                    egitim_sure_sn_medyan=med([fl(r["egitim_sure_sn"]) for r in rr]),
                    egitim_sure_sn_medyan_bayraksiz=med([fl(r["egitim_sure_sn"]) for r in temiz]),
                    n_cpu_bayrakli=len(bay), cpu_pencere=";".join(sorted({a for r in bay for a in r["_bayrak"]})),
                    toplam_sure_sn_medyan=med([fl(r["toplam_sure_sn"]) for r in rr]),
                    n_adim_medyan=med([fl(r["n_adim"]) for r in rr]),
                    gpu_bellek_tepe_mb_medyan=med([fl(r["gpu_bellek_tepe_mb"]) for r in rr]),
                    gpu_bellek_tepe_mb_maks=max(fl(r["gpu_bellek_tepe_mb"]) for r in rr),
                    gpu_bellek_rezerv_tepe_mb_maks=max(fl(r["gpu_bellek_rezerv_tepe_mb"]) for r in rr),
                    gpu_tasma_n=sum(int(float(r["gpu_tasma"] or 0)) for r in rr),
                    param_sayisi=fl(rr[0]["param_sayisi"]), egitilen_param=fl(rr[0]["egitilen_param"]),
                    test_kosum_n=len(ts), test_kosum_egitim_sure_sn_medyan=med([a for a, _ in ts]),
                    kaynak="leaderboard_kosum.csv (val, asama 2-3); test_ sütunları runs/test_*/metrics.json")
    for y in ONEK.values():
        for s in SETLER:
            ks = [k for k in KS if (y, s, k) in R]
            if not ks:
                continue
            for k in ks:
                rows.append(satir(y, s, k, R[(y, s, k)], TS.get((y, s, k), [])))
            t_ = satir(y, s, "tum", [r for k in ks for r in R[(y, s, k)]], [x for k in ks for x in TS.get((y, s, k), [])])
            # k'lar karışık havuzda bayraklı koşumları atmak k bileşimini değiştirir (medyan yanlı) → "tum" satırında boş bırakılır
            t_["egitim_sure_sn_medyan_bayraksiz"] = None
            rows.append(t_)
    p = OUT / "maliyet.csv"
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"yazıldı {p.relative_to(WS)}: {len(rows)} satır; bayraklı koşum toplamı "
          f"{sum(r['n_cpu_bayrakli'] for r in rows if r['k'] != 'tum')}")
    for r in rows:
        if r["k"] == "tum":
            print(r["yontem"], r["set"], r["n_kosum"], r["egitim_sure_sn_medyan"], r["egitim_sure_sn_medyan_bayraksiz"], r["n_cpu_bayrakli"],
                  r["gpu_bellek_tepe_mb_maks"], r["test_kosum_egitim_sure_sn_medyan"])


if __name__ == "__main__":
    main()
