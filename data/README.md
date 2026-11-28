# Data — download and preparation

This repository contains **no dataset text.** It holds only the following:

| File | Contents |
|---|---|
| `raw/raw_lock.json` | Pinned (commit-bound) URLs of the raw files and their measured sha256 values |
| `splits/<set>_seed42.json` | train/val/test(/val_fewshot) **ID lists** generated with seed 42 (no text) |
| `data_manifest.md`, `data_manifest.json` | Download, preprocessing, deduplication, leakage check, licence; quoted/example texts removed |
| `_tablolar.md` | Automatically generated distribution/length tables |

## Downloading and preparing the data

```bash
# from the repository root, with the virtual environment activated (see "Installation" in the main README)
export PYTHONIOENCODING=utf-8 HF_HOME="$PWD/data/hf_cache"
python scripts/veri_hazirla.py
```

The script is idempotent: it downloads the raw files from the URLs in `raw_lock.json`, **checks each sha256 against
the lock** (mismatch = error), **does not regenerate the splits but reads them from the ID lists**, since
`splits/*.json` exists, and writes `data/<set>/{train,val,test,val_fewshot}.jsonl` (one `{"id","text","label","label_text"}` per line).
The sha256 values of the generated jsonl files can be compared with `data_manifest.json → setler.<set>.bolmeler.<bölüm>.sha256`.

| Dataset | Source (pinned version) | Licence |
|---|---|---|
| OffensEval-TR 2020 | coltekin.github.io/offensive-turkish (zip, sha256-locked) | CC-BY |
| TTC-3600 | github.com/denopas/TTC-3600 @ `e72a02dc` (UCI: DOI 10.24432/C5P32W) | CC BY 4.0 |
| TSATweets | github.com/sercankulcu/sentiment-analysis-of-tweets-in-Turkish @ `9647a08a` | **not specified** — research use only; texts are not redistributed |
| SetFit/sst5, SetFit/SentEval-CR (gate A, English) | Hugging Face, pinned revision | source licences |

Notes: the TTC-3600 `.rar` file is extracted with the built-in `tar.exe` (bsdtar) on Windows; other systems need
`bsdtar` or `pip install rarfile` + `unrar`. In TSATweets, `@user → @USER` and URL → `URL` masking is applied.
No source requires a Hugging Face account or licence acceptance.
