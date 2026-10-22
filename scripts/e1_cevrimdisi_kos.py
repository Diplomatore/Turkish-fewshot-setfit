"""E1 — çevrimdışı duman testi (konu.md TARİHLİ EK 2026-10-22).

H04'ü ağ erişimi engellenmiş bir süreçte koşar:
  (1) HF_HUB_OFFLINE / TRANSFORMERS_OFFLINE / HF_DATASETS_OFFLINE = 1,
  (2) socket.connect / getaddrinfo yerel adres dışındaki her hedef için hata fırlatır
      ve her deneme `ag_denemeleri` listesine yazılır.
Koşum bitince denemeler metrics.json'un yanına `ag_denetimi.json` olarak yazılır.
Kullanım: python scripts/e1_cevrimdisi_kos.py <varyant_kos.py> <argümanlar...>
"""
import json
import os
import runpy
import socket
import sys
from pathlib import Path

for _ad in ("HF_HUB_OFFLINE", "TRANSFORMERS_OFFLINE", "HF_DATASETS_OFFLINE"):
    os.environ[_ad] = "1"
os.environ["WANDB_DISABLED"] = "true"
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"

ag_denemeleri = []
_YEREL = ("127.0.0.1", "::1", "localhost")


def _yerel_mi(hedef):
    return isinstance(hedef, tuple) and hedef and str(hedef[0]) in _YEREL


_asil_connect = socket.socket.connect
_asil_connect_ex = socket.socket.connect_ex
_asil_getaddrinfo = socket.getaddrinfo


def _connect(self, adres):
    if not _yerel_mi(adres):
        ag_denemeleri.append({"tur": "connect", "hedef": repr(adres)})
        raise OSError("E1: ağ erişimi engellendi -> %r" % (adres,))
    return _asil_connect(self, adres)


def _connect_ex(self, adres):
    if not _yerel_mi(adres):
        ag_denemeleri.append({"tur": "connect_ex", "hedef": repr(adres)})
        return 111
    return _asil_connect_ex(self, adres)


def _getaddrinfo(host, *a, **k):
    if str(host) not in _YEREL:
        ag_denemeleri.append({"tur": "getaddrinfo", "hedef": str(host)})
        raise socket.gaierror("E1: DNS engellendi -> %s" % host)
    return _asil_getaddrinfo(host, *a, **k)


socket.socket.connect = _connect
socket.socket.connect_ex = _connect_ex
socket.getaddrinfo = _getaddrinfo


def main():
    betik, argumanlar = sys.argv[1], sys.argv[2:]
    cikti = Path(argumanlar[argumanlar.index("--out") + 1]).parent
    sys.argv = [betik] + argumanlar
    rc = 0
    try:
        runpy.run_path(betik, run_name="__main__")
    except SystemExit as e:
        rc = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    finally:
        cikti.mkdir(parents=True, exist_ok=True)
        (cikti / "ag_denetimi.json").write_text(
            json.dumps({"rc": rc, "ag_denemesi_sayisi": len(ag_denemeleri),
                        "ag_denemeleri": ag_denemeleri,
                        "ortam": {k: os.environ[k] for k in ("HF_HUB_OFFLINE", "TRANSFORMERS_OFFLINE", "HF_DATASETS_OFFLINE")}},
                       ensure_ascii=False, indent=2), encoding="utf-8")
    sys.exit(rc)


if __name__ == "__main__":
    main()
