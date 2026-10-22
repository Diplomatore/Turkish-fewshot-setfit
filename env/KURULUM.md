# Ortam Kurulumu — 1.8 (hedef A: bu makine, GPU)

Donanım: NVIDIA GeForce GTX 1650 4 GB, sürücü 555.97 · RAM 15.9 GB · Windows 11 (`env/ortam-yerel.md`).
Not: sistem Python 3.13 bozuk (Lib\ yok) → uv-yönetimli Python 3.11.16 kullanılır.

```bash
# uv (bir kez): powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
UV=uv
$UV python install 3.11
$UV venv env/.venv -p 3.11
$UV pip install --python env/.venv/Scripts/python.exe torch --index-url https://download.pytorch.org/whl/cu121
$UV pip install --python env/.venv/Scripts/python.exe "setfit==1.2.0" "transformers<5" "sentence-transformers[train]<6" \
    "huggingface_hub<1" "datasets<5" scikit-learn scipy pandas accelerate
# tam tekrar: $UV pip install --python env/.venv/Scripts/python.exe -r env/requirements.lock --index-url https://download.pytorch.org/whl/cu121 --extra-index-url https://pypi.org/simple
```

Doğrulama (2026-09-30):
```
$ env/.venv/Scripts/python.exe -c "import torch,setfit,transformers,sentence_transformers as st; ..."
2.5.1+cu121 True NVIDIA GeForce GTX 1650 1.2.0 4.57.6 5.7.0
```
Pinler: torch 2.5.1+cu121 · setfit 1.2.0 · transformers 4.57.6 · sentence-transformers 5.7.0 · datasets 4.8.5 ·
huggingface-hub 0.36.2 · scikit-learn 1.9.1 · accelerate 1.15.0 (tamamı `env/requirements.lock`, 56 paket).

Veri araçları ayrı ortamda: `env/.venv-veri` (bkz. `scripts/veri_hazirla.py`).

Koşum kuralları:
- Kuyruk komutlarında `python` DEĞİL `env/.venv/Scripts/python.exe` kullanılır (sistem python bozuk).
- Orkestra betikleri: `python`, `PYTHONIOENCODING=utf-8`.
- HF önbelleği: `HF_HOME=WS/data/hf_cache`.

K3 eklemeleri (2026-10-01, rakip-kurucu): `bitsandbytes==0.49.2` (SetFit gövdelerinde 8-bit AdamW — XLM-R tabanlı
paraphrase-multilingual-mpnet'in 32-bit AdamW durumu 4 GB'a sığmaz; ayrıntı `rakip/KURULUM.md` §5) ve `hf-xet==1.6.0`
(HF indirme hızı). `env/requirements.lock` yeniden üretildi (58 paket).
```bash
$UV pip install --python env/.venv/Scripts/python.exe "bitsandbytes>=0.45,<0.50" hf_xet
```
Kuyruk başlatma notu: `kuyruk.py kos` **deney venv'inin Python'u ile** çağrılmalı (`env/.venv/Scripts/python.exe SK/kuyruk.py ...`):
kuyruk, kosum.py'yi kendi `sys.executable`'ı ile çalıştırır ve `--gpu-zorunlu` denetimi `import torch` yapar; orkestra Python'unda torch
yok → her koşum rc=97 "GPU yok" ile durur (2026-10-01'de scratch kökte doğrulandı).
