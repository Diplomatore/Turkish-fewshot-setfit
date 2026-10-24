#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
gece_zinciri.py — kuyrukları şef yokken de boşluksuz art arda başlatır (2026-10-22 gecesi, kullanıcı 06:00'da PC'yi kapatacak).

Her kuyruk için: zaten başarıyla bittiyse geç; başlatılmamışsa `ayrik_baslat.py <ad> --ilk-hatada-dur` ile başlat;
bitmesini bekle (.KUYRUK.done). Başarı = basarisiz 0 ve durduruldu_asama null. Başarısızlıkta zincir DURUR (sonraki
kuyruk başlamaz; şef teşhis eder). `--son-baslatma HH:MM` sonrasında yeni kuyruk başlatılmaz.
Olaylar runs/kuyruklar/gece_zinciri.log'a yazılır (Monitor bu dosyayı izler).

Kullanım: env/.venv/Scripts/python.exe scripts/gece_zinciri.py --ayrik --son-baslatma 05:30 <kuyruk1> <kuyruk2> ...
"""
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
PY = WS / "env" / ".venv" / "Scripts" / "python.exe"
KD = WS / "runs" / "kuyruklar"
LOG = KD / "gece_zinciri.log"
DETACHED_PROCESS, CREATE_NEW_PROCESS_GROUP = 0x00000008, 0x00000200


def yaz(mesaj):
    satir = f"{datetime.now().isoformat(timespec='seconds')} ZINCIR {mesaj}"
    with LOG.open("a", encoding="utf-8") as f:
        f.write(satir + "\n")


def durum(ad):
    done = KD / f"{ad}.KUYRUK.done"
    if not done.exists():
        return "baslatildi" if (KD / f"{ad}.baslat.json").exists() else "yok"
    j = json.loads(done.read_text(encoding="utf-8"))
    return "basarili" if j.get("basarisiz") == 0 and j.get("durduruldu_asama") is None else "basarisiz"


def main():
    args = sys.argv[1:]
    if "--ayrik" in args:
        args.remove("--ayrik")
        p = subprocess.Popen([str(PY), str(Path(__file__).resolve())] + args, cwd=str(WS),
                             creationflags=DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
        print(f"ZINCIR-AYRIK pid={p.pid} log={LOG.relative_to(WS)}")
        return
    son = None
    if "--son-baslatma" in args:
        i = args.index("--son-baslatma"); son = args[i + 1]; del args[i:i + 2]
    yaz(f"BASLADI kuyruklar={args} son_baslatma={son}")
    for ad in args:
        d = durum(ad)
        if d == "basarili":
            yaz(f"GECILDI {ad} (zaten basarili)"); continue
        if d == "basarisiz":
            yaz(f"DURDU {ad} basarisiz — zincir sonlandi"); return
        if d == "yok":
            if son and datetime.now().strftime("%H:%M") >= son:
                yaz(f"SAAT-SINIRI {ad} baslatilmadi (>= {son}) — zincir sonlandi"); return
            r = subprocess.run([str(PY), str(WS / "scripts" / "ayrik_baslat.py"), ad, "--ilk-hatada-dur"],
                               cwd=str(WS), capture_output=True, text=True, encoding="utf-8", errors="replace")
            yaz(f"BASLATILDI {ad} rc={r.returncode} {r.stdout.strip()[:200]}")
            if r.returncode != 0:
                yaz(f"DURDU {ad} baslatma hatasi — zincir sonlandi"); return
        while durum(ad) not in ("basarili", "basarisiz"):
            time.sleep(60)
        d = durum(ad)
        yaz(f"BITTI {ad} {d}")
        if d != "basarili":
            yaz("ZINCIR-SONU basarisiz kuyruk — sonraki baslatilmadi"); return
    yaz("ZINCIR-SONU tum kuyruklar basarili")


if __name__ == "__main__":
    main()
