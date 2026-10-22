#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
cpu_durdurucu.py — varyant sarmalayıcısının VERİ AKIŞINI CPU'da, GPU'ya dokunmadan sınar (eğitim YOK).

Yöntem: gerçek CUDA hiç sorgulanmaz (aşağıdaki GPU KORUMASI notu); köprünün baştaki CUDA denetimi için torch.cuda'nın birkaç fonksiyonu sahte
değer döndürür; `SetFitModel.from_pretrained` bir durdurucuyla değiştirilir. Böylece sarmalayıcı → gerçek
`rakip_kos.main()` → veri okuma, k-shot seçimi (create_samples / yamalı seçici), kshot_ids.json yazımı,
değerlendirme bölmelerinin okunması — hepsi gerçek kodla koşar ve model yüklenmeden HEMEN ÖNCE durur.
Durma anında rakip_kos.main()'in yerel değişkenleri (tr_text, tr_y, tr, deg, yol) yakalanır ve raporlanır.

Kullanım (WS kökü):  env/.venv/Scripts/python.exe varyantlar/_ortak/cpu_durdurucu.py <varyant_kos.py> <köprü argv...>
--out bir geçici klasöre verilmeli (runs/ DEĞİL).
"""
import importlib.util
import json
import os
import sys
from pathlib import Path

# GPU KORUMASI: CUDA_VISIBLE_DEVICES'e güvenilmez — Windows'ta os.environ[X] = "" değişkeni SİLER (2026-10-01'de CUDA
# görünür kaldı), "-1" ile gerçek CUDA sorgusu ise sonraki import'larda erişim ihlali (segfault) veriyor. Bunun yerine
# torch.cuda.is_available/device_count saf Python düzeyinde "cihaz yok" döndürür; sürücüye hiç gidilmez.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ortak  # noqa: E402,F401  (HF ortamı setfit içe aktarılmadan önce)
sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)


class Durdu(Exception):
    pass


def kur():
    import torch

    class _P:
        total_memory = 4 * 2**30

    torch.cuda.is_available = lambda: True
    torch.cuda.get_device_name = lambda i=0: "SAHTE-CPU-KONTROL"
    torch.cuda.get_device_properties = lambda i=0: _P()
    torch.cuda.manual_seed_all = lambda s: None
    torch.cuda.reset_peak_memory_stats = lambda *a, **k: None
    import setfit
    yakalanan = {}
    _ONCEKI.setdefault("fp", setfit.SetFitModel.__dict__.get("from_pretrained"))

    def durdurucu(*a, **k):
        f = sys._getframe(1)
        while f is not None and "tr_text" not in f.f_locals:   # sarmalayıcı yakalayıcıları araya girebilir
            f = f.f_back
        if f is None:
            raise SystemExit("HATA: rakip_kos.main çerçevesi bulunamadı")
        yakalanan.update({kk: f.f_locals.get(kk) for kk in ("tr_text", "tr_y", "tr", "deg", "yol")})
        raise Durdu()

    setfit.SetFitModel.from_pretrained = staticmethod(durdurucu)
    return yakalanan


_ONCEKI = {}


def cuda_yok():
    """torch.cuda'yı "cihaz yok" olarak sabitler (sürücü çağrısı yok). Bundan sonra kütüphaneler CPU seçer."""
    import torch
    torch.cuda.is_available = lambda: False
    torch.cuda.device_count = lambda: 0


def geri_al():
    """SetFitModel.from_pretrained ve torch.cuda sahtelerini özgün hâline döndürür (durdurucu + sarmalayıcı yamaları)."""
    import setfit
    cuda_yok()
    if _ONCEKI.get("fp") is None:
        if "from_pretrained" in setfit.SetFitModel.__dict__:
            delattr(setfit.SetFitModel, "from_pretrained")
    else:
        setfit.SetFitModel.from_pretrained = _ONCEKI["fp"]


def calistir(betik: str, argv):
    yak = kur()
    spec = importlib.util.spec_from_file_location("varyant_kos", betik)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["varyant_kos"] = mod
    spec.loader.exec_module(mod)
    sys.argv = [betik] + list(argv)
    try:
        rc = mod.main()
        raise SystemExit(f"HATA: durdurucuya ulaşılmadı (rc={rc})")
    except Durdu:
        pass
    return yak


if __name__ == "__main__":
    y = calistir(sys.argv[1], sys.argv[2:])
    print(json.dumps({"n_train": len(y["tr_text"]), "yol": str(y["yol"]),
                      "val": len(y["deg"]["val"] or []), "valfs": len(y["deg"]["valfs"] or [])}, ensure_ascii=False))
