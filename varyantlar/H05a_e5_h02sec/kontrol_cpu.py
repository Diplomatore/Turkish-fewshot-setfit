#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""H05a CPU kontrolü (eğitim yok, GPU'ya HİÇ dokunulmaz; H04 koşumlarına BAKILMAZ). WS kökünden:
  env/.venv/Scripts/python.exe varyantlar/H05a_e5_h02sec/kontrol_cpu.py <geçici_klasör>
Ayrıntı: varyantlar/_ortak/t3_e5_kontrol.py (H05b ile ortak). Kontrol kipi: --govde emrecan --onek "" (pin @7e10e2fb).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
import t3_e5_kontrol as K  # noqa: E402

if __name__ == "__main__":
    sys.exit(K.kontrol(HERE / "varyant_kos.py", "H05a", "emrecan", "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr",
                       "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe", "k4-t3-H05a"))
