#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
K5 — aday (b) H06a (`H06a_setfit_emrecan_emsec`) için TTC-3600 k-shot seçim dosyaları. CPU; GPU'ya DOKUNMAZ.

H06a'nın seçim algoritması = H02 k-means zinciri, gömme emrecan@7e10e2fb. Bu betik `H06a_emrecan_emsec/sec_emrecan.py`'yi (o da H02
`sec.py`'yi) DEĞİŞTİRMEDEN içe aktarır ve `cmd_gomme` / `cmd_sec` fonksiyonlarını AYNEN çağırır; yalnız modül-düzeyi değişkenler
yönlendirilir:
  h02sec.SETLER     = {"ttc3600": "ttc"}           (algoritma/parametreler aynı)
  sec_emrecan.CACHE = bu klasörün cache/            (H06a önbelleği okunmaz/yazılmaz)
  sec_emrecan.KSHOT = bu klasörün kshot/            (H06a seçim dosyaları okunmaz/yazılmaz)
  h02sec.KSHOT      = varyantlar/K5_H04_ttc/kshot/  (YALNIZ BİLGİ: sec_emrecan her dosyaya mmpnet-uzayı seçimiyle örtüşmeyi
                                                     `h02_ids`/`ortak_H02` olarak yazar; TTC'de bunun karşılığı K5_H04_ttc seçimidir.
                                                     Seçimi ETKİLEMEZ. Bu yüzden önce K5_H04_ttc/sec_ttc.py sec koşulmuş olmalı.)
Havuz create_samples(df_train, 10·k, seed), KMeans(k, n_init=10, random_state=seed), merkeze en yakın üye, gömme emrecan@7e10e2fb ·
max_seq_length 256 · mean pooling · L2-normalize · CPU — H06a ile BİREBİR. Yalnız TTC train okunur. İş parçacığı ≤ 2.

Kullanım (WS kökü, deney venv'i):
  env/.venv/Scripts/python.exe varyantlar/K5_H06a_ttc/sec_ttc.py gomme
  env/.venv/Scripts/python.exe varyantlar/K5_H06a_ttc/sec_ttc.py sec
"""
import os
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "2"

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
sys.path.insert(0, str(WS / "varyantlar" / "H06a_emrecan_emsec"))
import sec_emrecan  # noqa: E402  (H06a'nın birebir kodu; salt-okunur içe aktarma)

h02sec = sec_emrecan.h02sec
SET_TTC = {"ttc3600": "ttc"}
H04_TTC_KSHOT = WS / "varyantlar" / "K5_H04_ttc" / "kshot"


def yonlendir():
    h02sec.SETLER = dict(SET_TTC)
    h02sec.KSHOT = H04_TTC_KSHOT
    sec_emrecan.CACHE = HERE / "cache"
    sec_emrecan.KSHOT = HERE / "kshot"


def main():
    import argparse
    sec_emrecan.gpu_koruma()
    yonlendir()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    sp.add_parser("gomme")
    sp.add_parser("sec")
    a = p.parse_args()
    if a.cmd == "gomme":
        a.thread = 2
        return sec_emrecan.cmd_gomme(a)
    return sec_emrecan.cmd_sec(a)


if __name__ == "__main__":
    sys.exit(main())
