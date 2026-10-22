# -*- coding: utf-8 -*-
"""
varyantlar/_ortak/varyant_kosum.py — tur-2+ sarmalayıcıları için "tamamlanmış varyant koşumunu bul" yardımcısı.

Neden ayrı dosya: `ortak.py` tur-1 sarmalayıcılarının (H01/H02/H03; H03 kuyruğu koşarken her koşum onu yeniden içe
aktarır) donmuş bağımlılığıdır → dokunulmaz. Bu modül yalnız EKLER; ortak.py'deki hiçbir davranışı değiştirmez.

kosum_bul(varyant, seed) : config.varyant TAM eşleşme + aynı seed + .done rc=0 + metrics_var → tam bir koşum klasörü.
                           (duman_*/kontrol_* ve yetim/başarısız koşumlar elenir; 0 veya >1 aday → hata.)
kshot_ids(run_dir)       : koşumun kshot_ids.json id listesi (sıra korunur).
"""
import json
from pathlib import Path

WS = Path(__file__).resolve().parents[2]


def kosum_bul(varyant: str, seed: int) -> Path:
    adaylar = []
    for d in sorted((WS / "runs").glob(f"*_{varyant}_s{seed}")):
        cfg, done = d / "config.json", d / ".done"
        if not (cfg.exists() and done.exists()):
            continue
        c = json.loads(cfg.read_text(encoding="utf-8"))
        j = json.loads(done.read_text(encoding="utf-8"))
        if c.get("varyant") == varyant and str(c.get("seed")) == str(seed) and j.get("rc") == 0 and j.get("metrics_var"):
            adaylar.append(d)
    if len(adaylar) != 1:
        raise SystemExit(f"HATA: {varyant} s{seed} için {len(adaylar)} başarılı koşum bulundu (1 bekleniyordu): "
                         f"{[a.name for a in adaylar]}")
    return adaylar[0]


def kshot_ids(run_dir: Path):
    return list(json.loads((run_dir / "kshot_ids.json").read_text(encoding="utf-8"))["ids"])


def metrics(run_dir: Path) -> dict:
    return json.loads((run_dir / "metrics.json").read_text(encoding="utf-8"))
