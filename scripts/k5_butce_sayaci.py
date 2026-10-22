#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
k5_butce_sayaci.py — K5 kapanışı bütçe sayacı (CPU; runs/ salt-okunur).

Gerçekleşen süre iki kaynaktan:
  (a) kuyruk damgaları `runs/kuyruklar/<ad>.KUYRUK.done` → `sure_sn` (duvar saati; aşama kapısı süreleri dahil),
  (b) damgası OLMAYAN kuyrukların / kuyruksuz koşumların koşum damgaları `runs/*/.done` → `sure_sn` toplamı
      (config.kuyruk alanına göre gruplanır; yalnız koşum süresi, aradaki boşluk dahil değil → alt sınır).
Damgalı kuyruklara ait koşumlar (b)'de İKİNCİ KEZ sayılmaz.
K1 duman/ölçüm (runs/ dışı, `sonuclar/k3_duman`) ve kurulum için günlükteki tahmin (≈1.0 sa) ayrıca eklenir (betik dışı).

Çıktı: sonuclar/butce_sayaci.csv ; stdout'a özet.
Kullanım (WS kökü): PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/k5_butce_sayaci.py
"""
import csv, json, sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]


def faz(ad):
    if ad.startswith("k3-"):
        return "K3"
    if ad.startswith("k4-"):
        return "K4"
    if ad.startswith("k5-test-"):
        return "K5-test"
    if ad.startswith("k5-"):
        return "K5-TTC-val"
    return "diğer"


def main():
    rows, damgali = [], set()
    for p in sorted((WS / "runs" / "kuyruklar").glob("*.KUYRUK.done")):
        j = json.loads(p.read_text(encoding="utf-8"))
        ad = j["kuyruk"]; damgali.add(ad)
        rows.append(dict(kaynak="kuyruk_damgasi", kalem=ad, faz=faz(ad), kosulan=j.get("koşulan"), basarili=j.get("basarili"),
                         basarisiz=j.get("basarisiz"), sure_sn=j["sure_sn"], sa=round(j["sure_sn"] / 3600, 3), bitis=j.get("bitis"),
                         durduruldu_asama=j.get("durduruldu_asama")))
    g = defaultdict(lambda: dict(n=0, sn=0.0, bas=None, bit=None, rc=defaultdict(int)))
    for d in sorted((WS / "runs").iterdir()):
        cp, dp = d / "config.json", d / ".done"
        if not (cp.exists() and dp.exists()):
            continue
        c = json.loads(cp.read_text(encoding="utf-8")); dn = json.loads(dp.read_text(encoding="utf-8"))
        k = c.get("kuyruk") or "(kuyruksuz)"
        if k in damgali:
            continue
        x = g[k]; x["n"] += 1; x["sn"] += float(dn.get("sure_sn") or 0.0); x["rc"][dn.get("rc")] += 1
        x["bas"] = min(x["bas"] or d.name[:15], d.name[:15]); x["bit"] = max(x["bit"] or "", dn.get("bitis") or "")
    for k, x in sorted(g.items()):
        rows.append(dict(kaynak="kosum_damgalari_toplami", kalem=k, faz=faz(k) if k != "(kuyruksuz)" else "K1/K3-elle",
                         kosulan=x["n"], basarili=x["rc"].get(0, 0), basarisiz=x["n"] - x["rc"].get(0, 0), sure_sn=round(x["sn"], 1),
                         sa=round(x["sn"] / 3600, 3), bitis=x["bit"], durduruldu_asama=f"ilk koşum {x['bas']}; rc={dict(x['rc'])}"))
    p = WS / "sonuclar" / "butce_sayaci.csv"
    keys = list(rows[0].keys())
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    print("yazıldı", p.relative_to(WS), len(rows))
    tf = defaultdict(float)
    for r in rows:
        tf[r["faz"]] += r["sa"]
        print(f"{r['faz']:12s} {r['kaynak']:24s} {r['kalem']:28s} n={r['kosulan']!s:4s} {r['sa']:7.3f} sa  {r['bitis']}")
    print({k: round(v, 3) for k, v in tf.items()}, "TOPLAM", round(sum(tf.values()), 3))


if __name__ == "__main__":
    main()
