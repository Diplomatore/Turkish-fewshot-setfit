# Turkish-Fewshot-Setfit

## Summary

This repository accompanies the paper
*"SetFit for Turkish Few-Shot Text Classification: A Language-Specific Sentence Encoder and Clustering-Based Sample Selection"*
(submitted manuscript; not yet published). The experiments keep
SetFit's training procedure as it is and change two components only: the sentence encoder and the way the few labelled
training examples are drawn. Evaluation covers three Turkish datasets (OffensEval-TR, TSATweets, TTC-3600), five
values of k between 2 and 32 per class and five seeds. Every hypothesis was registered before it was run; the
repository contains code, pre-registration cards, frozen k-shot selections, split ID lists and per-run metrics, but
**no dataset text**.

## Purpose

This repository holds the experiment code and evidence files of the paper
*"SetFit for Turkish Few-Shot Text Classification: A Language-Specific Sentence Encoder and Clustering-Based Sample Selection"*
(submitted manuscript; not yet published). The question is: leaving SetFit's training objective untouched, how much does changing only two
steps improve macro-F1 in Turkish few-shot classification? The two steps are the **sentence encoder** (multilingual
`paraphrase-multilingual-mpnet` → Turkish NLI-STS `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr`) and **k-shot
example selection** (random → from a pool of 10k candidates per class, the member closest to the centroid of
within-class k-means in the multilingual encoder's space). The final configuration is **H04** (the combination of both
changes); the baselines are vanilla SetFit, run with the official code, and standard BERTurk fine-tuning (FT).

**Real-world scenario (in brief):** An organisation facing a new Turkish classification need (e.g. detecting insults in
customer messages, news categorisation) can label only a few dozen examples per class and works with a single consumer
GPU (4 GB). Through a seed-matched, pre-registered comparison, this code shows such a team which encoder to start with
and which examples to take from a small labelled pool for training.

The experimental process is pre-registered: each hypothesis card (`hipotezler/`) was written before its runs, with the
expected effect and a kill rule; the test set was kept locked until the selection loop had finished
(`sonuclar/test-kilidi.json`, the `ÖN-KAYIT` (pre-registration) section of `konu.md` and its dated addenda).

## Installation

Requirements: **Python 3.11** (experiments were run with 3.11.16), NVIDIA GPU + CUDA 12.1 driver (analysis scripts
run on CPU; training runs are refused under `--gpu-zorunlu`).

```bash
python -m venv .venv          # or: uv venv .venv -p 3.11
source .venv/Scripts/activate # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

`requirements.txt` pins the exact versions of the 58 packages in `env/requirements.lock` (torch 2.5.1+cu121,
setfit 1.2.0, transformers 4.57.6, sentence-transformers 5.7.0, scikit-learn 1.9.1). Note: on Windows, the code and
queue records use the path `env/.venv/Scripts/python.exe` as the default virtual environment (only the queue generators
and `scripts/ayrik_baslat.py`); it is sufficient either to create the virtual environment at this path or to run the
commands with `python` from the active environment.

**The baseline (SetFit) code is not copied into this repository.** The version used is PyPI `setfit==1.2.0`, which is
identical to the `v1.2.0` tag of the official repository, commit `6cb5556359ca558c6321e34986cf0b37320042af`
(`rakip/KURULUM.md`). Because `scripts/k3_beklenti_yaz.py`, which produces the gate A expectations, reads the SetFit
authors' archived results, clone the official repository at the pinned commit for that step only:

```bash
mkdir -p rakip/setfit && cd rakip/setfit && git init -q \
  && git remote add origin https://github.com/huggingface/setfit.git \
  && git fetch -q --depth 1 origin 6cb5556359ca558c6321e34986cf0b37320042af && git checkout -q FETCH_HEAD && cd ../..
```

Models (Hugging Face, fixed revisions; runs operate in **offline** mode by default, so download them first):

| Model | Revision | Role |
|---|---|---|
| `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` | `4328cf26390c` | vanilla SetFit encoder + k-means selection space |
| `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr` | `7e10e2fbd762` | proposed Turkish encoder (H01/H04) |
| `dbmdz/bert-base-turkish-cased` | `b6e1de16c983` | BERTurk fine-tuning baseline (FT) |
| `intfloat/multilingual-e5-base` | `d12875059715` | H05a/H05b (killed cards) |
| `sentence-transformers/paraphrase-mpnet-base-v2` | `6cc9279c672d` | gate A (English replication) |

```bash
export HF_HOME="$PWD/data/hf_cache" PYTHONIOENCODING=utf-8
python -c "from huggingface_hub import snapshot_download as d
for m, s in [
    ('sentence-transformers/paraphrase-multilingual-mpnet-base-v2', '4328cf26390c98c5e3c738b4460a05b95f4911f5'),
    ('emrecan/bert-base-turkish-cased-mean-nli-stsb-tr', '7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe'),
    ('dbmdz/bert-base-turkish-cased', 'b6e1de16c983e0f2c70664591ea3f22810072608'),
    ('intfloat/multilingual-e5-base', 'd128750597153bb5987e10b1c3493a34e5a4502a'),
    ('sentence-transformers/paraphrase-mpnet-base-v2', '6cc9279c672dc57f94445ef259b28a1b736fec8f')]:
    print(d(m, revision=s, allow_patterns=['*.json', '*.txt', '*.model', '*.safetensors']))"
```

## Data

The data are not redistributed (TSATweets has no licence and the tweets contain personal data). Only the split **ID
lists**, a sha256 lock of the raw files and the download/split code are included. Details:
[`data/README.md`](data/README.md).

```bash
python scripts/veri_hazirla.py     # downloads, verifies sha256, builds the splits from the data/splits/*.json IDs
```

## Reproducing a run

Example: H04 (Turkish encoder + frozen k-means selection), TSATweets, k = 8, seed 0, validation:

```bash
python orkestra/kosum.py --kok . --varyant H04_setfit_emrecan_h02sec_tsat_k8 --seed 0 --gpu-zorunlu -- \
  python varyantlar/H04_emrecan_h02sec/varyant_kos.py --secim kmeans --yontem setfit \
    --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set tsatweets --k 8 --max-len 256 \
    --seed 0 --out {RUN_DIR}/metrics.json
```

The vanilla SetFit baseline in the same cell:

```bash
python orkestra/kosum.py --kok . --varyant baseline_setfit_mmpnet_tsat_k8 --seed 0 --gpu-zorunlu -- \
  python scripts/rakip_kos.py --yontem setfit --model sentence-transformers/paraphrase-multilingual-mpnet-base-v2 \
    --set tsatweets --k 8 --max-len 256 --seed 0 --out {RUN_DIR}/metrics.json
```

Output is written under `runs/<time>_<variant>_s<seed>/` (`metrics.json`, the `.done` stamp, `kshot_ids.json`,
`preds_val.jsonl`). In the same environment the same seed gives a **bit-identical** validation metric; for comparison,
see the record `runs/*_H04_setfit_emrecan_h02sec_tsat_k8_s0/metrics.json` in the repository. The wrappers locate parent
runs from the `config.json` + `.done` records under `runs/` and check the sha256 of the H02 selection file before
training, so do not delete the `runs/` records in the repository. Test mode (`--k5-test --val-referans <val
metrics.json>`) does not evaluate the test set unless it first reproduces the corresponding validation run
bit-identically.

The full grid (3 datasets × 5 k × 5 seeds × method) was run through queues: `kuyruk/*.jsonl` (one run per line;
commands are relative to the repository root, `python` is the active virtual environment) + `kuyruk/*.beklenti.json`
(expectations written before the runs). Running a queue: `python orkestra/kuyruk.py --kok <work-root> kos
<queue-name>`; expectation check: `python orkestra/beklenti_kontrol.py --kok <root> --kuyruk <name> --asama <1|2|3>`.
The queue generators (`scripts/k3_*`, `scripts/k4_t*_kuyruk_olustur.py`, `scripts/k5_*_kuyruk_olustur.py`) check the
queue stamps of the previous stage (`runs/kuyruklar/*.KUYRUK.done`) as a precondition.

## Reproducing the tables

All scripts run from the repository root on CPU (`OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8` recommended).

| Output | Script | Input |
|---|---|---|
| `sonuclar/ablasyon.*`, `leaderboard*.csv/md` | `scripts/k5_ablasyon_leaderboard.py` | `runs/*/metrics*.json` + prediction files |
| `sonuclar/k5_test_ana_tablo.csv/.tex`, `k5_test_*` | `scripts/k5_test_tablo.py` | test runs (`runs/*_test_*`) |
| `sonuclar/makale/tur1_*` | `scripts/makale_tur1_istatistik.py` | round-1 runs |
| `sonuclar/makale/maliyet.csv` | `scripts/makale_maliyet.py` | `runs/*/metrics.json` |
| `sonuclar/makale/tur_delta.csv` | `scripts/makale_tur_delta.py` | run metrics |
| `sonuclar/makale/ttc_k4_analiz.*` | `scripts/makale_ttc_k4.py` | TTC runs |
| `sonuclar/makale/test_kosum.csv`, `offe_kucukk_test_vekil.*` | `scripts/makale_test_kosum.py`, `scripts/makale_offe_vekil_test.py` | test predictions |
| `sonuclar/tur*_*.csv/json`, inputs of `tahlil-*.md` | `scripts/analiz_tur1.py`, `analiz_tur2.py`, `analiz_tur3_h05a.py`, `analiz_tur3_h06a.py` | round runs |
| `sonuclar/hata_kirilim_*`, `hata-kirilim-kazanan*` | `scripts/analiz_hata_kirilim.py`, `scripts/hata_kirilim_kazanan.py` | predictions + data |
| `sonuclar/yakin_kopya_*` | `scripts/yakin_kopya_olc.py`, `scripts/k5_test_yk_kshot.py` | data |

**Important:** Per-run prediction files (`preds_val.jsonl`, `preds_test.jsonl`; ID + label + probability only, about
206 MB in total) are not in the repository because of their size. Only the scripts fed by `metrics*.json` (cost, round
delta, TTC K4 summary) run directly from the repository; for prediction-based tables (macro-F1 recomputation,
bootstrap, ECE, error breakdown), regenerate the relevant runs with the commands above. The summary CSVs in the
repository (`sonuclar/`) are the source of every number in the paper.

## Repository layout

```
README.md · LICENSE · CITATION.cff · requirements.txt
konu.md                 topic card + ÖN-KAYIT (pre-registration) + dated protocol addenda
hipotezler/             pre-registered hypothesis cards (H01–H06b) + SIRALAMA.md
gunluk/                 experiment log
env/                    KURULUM.md + requirements.lock (full package lock)
rakip/KURULUM.md        SetFit/BERTurk pins, protocol mapping (baseline code not copied)
data/                   README + split IDs + raw-file lock + manifest (no text)
scripts/                veri_hazirla.py · rakip_kos.py (baseline bridge) · queue generators · analysis/table scripts
varyantlar/
  _ortak/               shared helpers of the wrappers
  H01_setfit_emrecan/   Turkish encoder
  H02_kmeans/           k-means selection (sec.py) + frozen kshot/*.json
  H03_metasil/          preprocessing (killed)
  H04_emrecan_h02sec/   FINAL: Turkish encoder + H02 selection
  H05a/H05b_e5_*        multilingual-e5 encoder (killed)
  H06a/H06b_*           selection variants
  K5_*_ttc[_test]/      K5 TTC generalisation and test wrappers
orkestra/               kosum.py (run wrapper + stamp) · kuyruk.py · beklenti_kontrol.py · leaderboard.py ·
                        replikasyon_kapisi.py · ortam_raporu.py
kuyruk/                 run queues (*.jsonl) + pre-registered expectations (*.beklenti.json)
runs/                   per-run config/metrics/metrics_test/kshot_ids/karisiklik + .done stamp
sonuclar/               leaderboard, ablation, test tables, analysis/decision reports, sonuclar/makale/
```

Folder and file names are kept in Turkish because the code paths and the pre-registration records refer to them.
English equivalents:

| Name | English | Contents |
|---|---|---|
| `konu.md` | topic | topic card, pre-registration (`ÖN-KAYIT`) and dated protocol addenda |
| `hipotezler/` | hypotheses | pre-registered hypothesis cards |
| `gunluk/` | log | chronological experiment log |
| `rakip/` | baseline | pins and setup notes for the baseline methods (`KURULUM.md` = setup) |
| `varyantlar/` | variants | wrappers implementing each hypothesis (`_ortak/` = shared) |
| `orkestra/` | orchestration | run wrapper, queue runner, expectation checker, leaderboard |
| `kuyruk/` | queue | run queues and their pre-registered expectations (`*.beklenti.json` = expectation) |
| `sonuclar/` | results | summary tables, analysis and decision reports; `sonuclar/makale/` = paper tables |
| `runs/` | runs | one folder per run with configuration, metrics and stamp |

Pre-registration cards, experiment logs and script output messages are kept in their original Turkish form, as they
are time-stamped pre-registration records.

Machine-specific absolute paths in the records were converted to relative paths during export (placeholders `<proje>/`,
`~/`, `<makine>`, `<gecici>`; the virtual environment interpreter is `python`). In the source workspace the
orchestration scripts lived under `.claude/skills/konudan-makale/scripts/`; in the repository they are in `orkestra/`,
and the path line in 7 queue scripts was changed accordingly (`WS / "orkestra"`) — there are no other code changes.

## Hardware

All runs were performed on a single **NVIDIA GeForce GTX 1650 (4 GB)** (driver 555.97, Windows 11, 15.9 GB RAM). To fit
into 4 GB, the encoder's input word embeddings are kept frozen and gradient checkpointing is used in the SetFit arms
(`--dondur-gomme`, `--grad-ckpt`; their effect was measured in gate A, `sonuclar/replikasyon-*.md`). Since AMP is slow on
the GTX 1650, FP32 was used. Per-run time and peak memory are in `runs/*/metrics.json` and
`sonuclar/makale/maliyet.csv`.

## Licence

Code and documentation: **MIT** (`LICENSE`), © 2026 Kürşat Küçükay, Ufuk Asil.

| Data / component | Licence | In the repository |
|---|---|---|
| OffensEval-TR 2020 (Çöltekin 2020) | CC-BY | IDs + sha256 only |
| TTC-3600 (Kılınç et al. 2017) | CC BY 4.0 | IDs + sha256 only |
| TSATweets (Külcü, GitHub) | not specified — research use; not redistributed | IDs + sha256 only |
| SetFit/sst5, SetFit/SentEval-CR | not specified on the HF card (SST: Socher et al. 2013; CR: Hu & Liu 2004) | sha256 only |
| SetFit (Tunstall et al. 2022) | Apache-2.0 | not copied; `setfit==1.2.0` |
| Encoder models | licences on the model cards | not copied |

## Citation

The paper has not been published yet; the full reference will be added upon acceptance. For now, please use
`CITATION.cff`:

```bibtex
@unpublished{kucukay2026setfitturkce,
  title  = {SetFit for Turkish Few-Shot Text Classification: A Language-Specific Sentence Encoder and Clustering-Based Sample Selection},
  author = {K{\"u}{\c{c}}{\"u}kay, K{\"u}r{\c{s}}at and Asil, Ufuk},
  note   = {Submitted manuscript; not yet published. OST{\.I}M Technical University},
  year   = {2026}
}
```

Contact: Kürşat Küçükay (corresponding author) — 250801012@ostimteknik.edu.tr

---
<sub>Repository contents: 7313 files, 20.0 MB. Exported with `scripts/repo_disa_aktar.py` (in the authors' workspace)
using a whitelist, and scanned for dataset-text leakage.</sub>
