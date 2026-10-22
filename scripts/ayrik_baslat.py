#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
ayrik_baslat.py — `kuyruk.py kos <ad> --kademeli`'yi Claude Code arka plan Bash'inin 2 sa sınırından
BAĞIMSIZ (DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP) bir süreç olarak başlatır.

KULLANICI ONAYLI İSTİSNA (2026-10-01): orkestra kosum-izleme.md K4 ("Start-Process/nohup yasak") kuralına
kayıtlı istisna. Gerekçe: bg Bash 2 sa sınırı süreç ağacını öldürüyor (k3-baseline 04:22); ayrık süreç
testte (scratchpad/ayrik, 3/3) ebeveyn öldürüldükten sonra yaşadı. İzleme kanalları korunur:
  Kanal 1 = Bash(run_in_background) `kuyruk.py --kok . bekle <ad>`  (yalnız bekler; 2 sa'te kesilirse yeniden kur)
  Kanal 2 = Monitor `kuyruk.py --kok . izle <ad>`
Durdurma: `taskkill /PID <pid> /T /F` (pid: runs/kuyruklar/<ad>.baslat.json), ardından `kosum.py --yetim-damgala durum`.

Kullanım:  env/.venv/Scripts/python.exe scripts/ayrik_baslat.py <kuyruk-adi> [--kademeli-degil] [--ilk-hatada-dur] [--kok <deneme-WS>]
"""
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
KUYRUK = WS / "orkestra" / "kuyruk.py"  # depo düzeni
PY = WS / "env" / ".venv" / "Scripts" / "python.exe"
if "--kok" in sys.argv:  # yalnız deneme için (başka bir WS kökü); kuyruk.py ve Python bu WS'ninki kalır
    i = sys.argv.index("--kok"); WS = Path(sys.argv[i + 1]).resolve(); del sys.argv[i:i + 2]
DETACHED_PROCESS, CREATE_NEW_PROCESS_GROUP = 0x00000008, 0x00000200


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ad = sys.argv[1]
    kademeli = "--kademeli-degil" not in sys.argv[2:]
    if not (WS / "kuyruk" / f"{ad}.jsonl").exists():
        sys.exit(f"HATA: kuyruk/{ad}.jsonl yok")
    kd = WS / "runs" / "kuyruklar"
    baslat = kd / f"{ad}.baslat.json"
    if baslat.exists() or (kd / f"{ad}.KUYRUK.done").exists():
        sys.exit(f"HATA: {ad} daha önce başlatılmış (aynı kuyruk adı tekrar koşulmaz)")
    kd.mkdir(parents=True, exist_ok=True)
    log = open(kd / f"{ad}.ayrik.log", "a", encoding="utf-8")
    log.write(f"# ayrik_baslat {datetime.now().isoformat(timespec='seconds')}\n"); log.flush()
    komut = [str(PY), str(KUYRUK), "--kok", str(WS), "kos", ad] + (["--kademeli"] if kademeli else []) + \
        (["--ilk-hatada-dur"] if "--ilk-hatada-dur" in sys.argv[2:] else [])  # K5 test: rc=98'de dur
    env = dict(__import__("os").environ, PYTHONIOENCODING="utf-8")
    p = subprocess.Popen(komut, cwd=str(WS), stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                         env=env, creationflags=DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP, close_fds=True)
    for _ in range(60):  # kuyruk.py baslat.json'u yazana kadar en çok 30 sn
        if baslat.exists():
            b = json.loads(baslat.read_text(encoding="utf-8"))
            print(f"AYRIK-BAŞLADI {ad} popen_pid={p.pid} kuyruk_pid={b.get('pid')} log=runs/kuyruklar/{ad}.ayrik.log")
            return 0
        if p.poll() is not None:
            sys.exit(f"HATA: kuyruk süreci hemen çıktı rc={p.returncode} (log: runs/kuyruklar/{ad}.ayrik.log)")
        time.sleep(0.5)
    sys.exit(f"HATA: 30 sn içinde baslat.json yazılmadı (popen_pid={p.pid}); log'a bak")


if __name__ == "__main__":
    sys.exit(main())
