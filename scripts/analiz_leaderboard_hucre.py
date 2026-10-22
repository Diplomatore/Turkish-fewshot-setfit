#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""analiz_leaderboard_hucre.py — leaderboard.md'ye set × k × yöntem hücre tablosu ekler (girdi: sonuclar/hata_kirilim_hucre.csv,
analiz_hata_kirilim.py çıktısı). leaderboard.py varyant-bazlı tabloyu üretir; bu betik onun altına hücre tablosunu yazar.
Kullanım (WS kökü): env/.venv/Scripts/python.exe scripts/analiz_leaderboard_hucre.py"""
import csv, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
WS = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(WS / "sonuclar/hata_kirilim_hucre.csv", encoding="utf-8")))
f = lambda r, k: f"{float(r[k+'_ort']):.3f} ± {float(r[k+'_std']):.3f}"
out = ["", "## Hücre bazlı tablo (set × k × yöntem; n=5 seed, ort ± std) — `scripts/analiz_leaderboard_hucre.py`", "",
       "Ana metrik `valfs_macro_f1` (val_fewshot, sınıf-dengeli; OffE 200, TSAT 300). `val_*` = tam val (doğal sınıf önseli; OffE 3.174, TSAT 593).",
       "Süre = `egitim_sure_sn` (yalnız eğitim, GTX 1650).", "",
       "| set | k | yöntem | n | valfs makro-F1 | val makro-F1 | valfs acc | val acc | eğitim s |", "|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    out.append(f"| {r['set']} | {r['k']} | {r['yontem']} | {r['n']} | {f(r,'valfs_macro_f1')} | {f(r,'val_macro_f1')} | "
               f"{f(r,'valfs_accuracy')} | {f(r,'val_accuracy')} | {float(r['egitim_sure_sn_ort']):.0f} |")
import statistics as st
for y in sorted({r['yontem'] for r in rows}):
    v = [float(r['valfs_macro_f1_ort']) for r in rows if r['yontem'] == y]
    out.append(f"\n**Ana metrik (ön-kayıt: 2 set × 5 k eşit ağırlık) — {y}: {st.mean(v):.4f}**")
md = WS / "sonuclar/leaderboard.md"
t = md.read_text(encoding="utf-8").split("\n## Hücre bazlı tablo")[0].rstrip("\n")
md.write_text(t + "\n" + "\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
