#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
K5 TTC TEST sarmalayıcısı (önerilen yol: varyantlar/K5_H04_ttc_test/varyant_kos.py).

Dondurulmuş varyantlar/K5_H04_ttc/varyant_kos.py'yi DEĞİŞTİRMEDEN modül olarak yükler ve onun main()'ini çağırır.
Tek fark: o sarmalayıcının `test_kilidi_kur` koruması (val doğrulaması sırasında test.jsonl okunursa koşumu düşürür)
etkisizleştirilir. Bu yalnız --k5-test ile çalışır; test kilidi o durumda koşturucunun kendi denetimleriyle korunur:
sonuclar/test-kilidi.json acik=true şartı, --val-referans (set,k,seed) uyumu ve val/valfs metriklerinin bit-bit eşleşmesi
(eşleşmezse test değerlendirilmez, rc=98). Eğitim yolu, seçim, gövde ve tüm argümanlar K5_H04_ttc ile aynıdır.
"""
import importlib.util
import sys
from pathlib import Path

if "--k5-test" not in sys.argv[1:]:
    raise SystemExit("HATA: K5_H04_ttc_test yalnız --k5-test ile çalışır (val doğrulaması için K5_H04_ttc kullanılır)")

KAYNAK = Path(__file__).resolve().parents[1] / "K5_H04_ttc" / "varyant_kos.py"
spec = importlib.util.spec_from_file_location("k5_h04_ttc_dondurulmus", KAYNAK)
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
spec.loader.exec_module(m)          # __name__ != "__main__" → onun main()'i burada çağrılmaz

m.test_kilidi_kur = lambda rk: None  # main() bu adı çağrı anında modül globalinden okur

if __name__ == "__main__":
    sys.exit(m.main())
