#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""H05b CPU kontrolü (eğitim yok, GPU'ya HİÇ dokunulmaz). WS kökünden:
  env/.venv/Scripts/python.exe varyantlar/H05b_e5_h02sec/kontrol_cpu.py <geçici_klasör>
Ayrıntı: varyantlar/_ortak/t3_e5_kontrol.py (H05a ile ortak). Kontrol kipi: --govde mmpnet --onek "" (pin @4328cf26).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_ortak"))
import t3_e5_kontrol as K  # noqa: E402

if __name__ == "__main__":
    sys.exit(K.kontrol(HERE / "varyant_kos.py", "H05b", "mmpnet", "sentence-transformers/paraphrase-multilingual-mpnet-base-v2",
                       "4328cf26390c98c5e3c738b4460a05b95f4911f5", "k4-t3-H05b"))
