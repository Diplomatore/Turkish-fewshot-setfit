#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
K5 — aday (a) H04 (`H04_setfit_emrecan_h02sec`) için TTC-3600 k-shot seçim dosyaları. CPU; GPU'ya DOKUNMAZ.

H04'ün seçim algoritması = H02'nin k-means seçimi (mmpnet@4328cf26 gömmesi). Bu betik H02 `sec.py`'yi DEĞİŞTİRMEDEN içe aktarır
ve onun `cmd_gomme` / `cmd_sec` fonksiyonlarını AYNEN çağırır; yalnız üç modül-düzeyi değişkeni yönlendirir:
  h02sec.SETLER = {"ttc3600": "ttc"}     (H02 yalnız offe/tsat tanıyordu; algoritma/parametreler aynı)
  h02sec.CACHE  = bu klasörün cache/      (H02 önbelleği okunmaz/yazılmaz)
  h02sec.KSHOT  = bu klasörün kshot/      (H02 seçim dosyaları okunmaz/yazılmaz)
Böylece havuz = setfit.data.create_samples(df_train, 10·k, seed), KMeans(k, n_init=10, random_state=seed), merkeze en yakın üye,
gömme mmpnet@4328cf26 · max_seq_length 256 · mean pooling · L2-normalize · CPU — H02/H04 ile BİREBİR (kod aynı fonksiyonlar).
Yalnız TTC train okunur (val/test okunmaz). İş parçacığı ≤ 2 (OMP/MKL/torch).

Kullanım (WS kökü, deney venv'i):
  env/.venv/Scripts/python.exe varyantlar/K5_H04_ttc/sec_ttc.py gomme     # TTC havuz birleşimi gömmeleri → cache/
  env/.venv/Scripts/python.exe varyantlar/K5_H04_ttc/sec_ttc.py sec       # 25 dosya → kshot/ttc3600_k<k>_s<seed>.json + kshot/_ozet.json
"""
import os
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "2"                       # sklearn KMeans / numpy — sec.py içe aktarılmadan ÖNCE

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
sys.path.insert(0, str(WS / "varyantlar" / "H02_kmeans"))
import sec as h02sec  # noqa: E402  (H02'nin birebir kodu; salt-okunur içe aktarma)

SET_TTC = {"ttc3600": "ttc"}


def yonlendir():
    h02sec.SETLER = dict(SET_TTC)
    h02sec.CACHE = HERE / "cache"
    h02sec.KSHOT = HERE / "kshot"


def gpu_koruma():
    import torch
    torch.cuda.is_available = lambda: False
    torch.cuda.device_count = lambda: 0


def main():
    import argparse
    gpu_koruma()
    yonlendir()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    sp.add_parser("gomme")
    sp.add_parser("sec")
    a = p.parse_args()
    if a.cmd == "gomme":
        a.en_cok, a.thread = 3000, 2          # TTC train 2727 belge ≤ 3000 → tek çağrı; 2 iş parçacığı (GPU kuyruğu koşarken)
        return h02sec.cmd_gomme(a)
    return h02sec.cmd_sec(a)


if __name__ == "__main__":
    sys.exit(main())
