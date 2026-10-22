#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
rakip_kos.py — K3 metrik köprüsü (tek giriş noktası). Rakip koduna DOKUNMAZ; pinli paketleri
(setfit==1.2.0 = WS/rakip/setfit @ 6cb5556, transformers 4.57.6) import eder.

Yöntemler
  setfit : SetFit makale protokolü (Tunstall ve ark. 2022; resmî betik scripts/setfit/run_fewshot.py
           ve arşivlenmiş final_results/.../train_script.py): CosineSimilarityLoss, num_iterations=20
           (2·R·|D| çift), 1 epoch, batch 16, gövde lr 2e-5 (KURULUM.md "lr kararı"), warmup %10,
           AdamW wd 0.01, başlık LogisticRegression (sklearn varsayılanı), max_seq_length --max-len.
  ft     : standart ince ayar (AutoModelForSequenceClassification).
           k-shot : SetFit reposunun FineTune baseline'ı (scripts/transformers/run_fewshot.py):
                    lr 2e-5, batch 4, wd 0.01, doğrusal çizelge warmup 0; epoch SABİT 50 (fp32: GTX 1650 AMP yavaş)
                    (resmî betik [25,75] aralığında 10 denemelik Optuna araması yapar; arama yok →
                    aralığın orta noktası; KURULUM.md "Protokol farkları").
           full   : kapı B (OffensEval-TR tam veri) — Mukayese BERTurk tarifi (alisafaya/mukayese
                    text-classification/src/main.py @ b3074fa): lr 3e-5, batch 32, 15 epoch, warmup 0,
                    grad clip 1.0, en iyi epoch val makro-F1 ile; + erken durdurma sabrı 3; kuyrukta --grad-birikim 2 (2×16)
                    (SetFit reposu run_full.py) — KURULUM.md.

k-shot alt kümesi: setfit.data.create_samples(df, k, seed) — resmî run_fewshot.py'nin kullandığı
create_fewshot_splits ile birebir aynı örnekleyici (sınıf-dengeli, seed'e bağlı; paper split i = seed i).

Değerlendirme
  Türkçe setler: val (tam) + val_fewshot → val_accuracy, val_macro_f1, valfs_accuracy, valfs_macro_f1,
                 alt_grup (sınıf bazlı F1), karisiklik.json, preds_val.jsonl. TEST'E DOKUNULMAZ.
  sst5 / sentevalcr (kapı A, İngilizce): literatür resmî TEST'te bildirildiği için rep_accuracy,
                 rep_macro_f1 resmî test üzerinden (Türkçe test kilidinden bağımsız). sst5'te dev → val_*.
  offenseval_tr --k full --yontem ft --rep-test (kapı B): rep_macro_f1, rep_accuracy resmî test üzerinden
                 (TEST KİLİDİNE BELGELİ İSTİSNA; test tahminleri diske YAZILMAZ). k-shot koşumlarında
                 OffensEval testi hiç okunmaz.

Kullanım
  python scripts/rakip_kos.py --yontem setfit --model sentence-transformers/paraphrase-mpnet-base-v2 \
      --set sst5 --k 8 --seed 0 --out {RUN_DIR}/metrics.json
Duman için kısaltma: --max-steps N, --eval-limit N, --train-limit N, --num-iterations R, --epochs E
(herhangi biri verilirse metrics.json'a kisaltilmis=1 yazılır).
"""
import argparse
import json
import math
import os
import random
import sys
import time
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
os.environ.setdefault("HF_HOME", str(WS / "data" / "hf_cache"))
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
os.environ.setdefault("WANDB_DISABLED", "true")

sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)

SETLER = {  # sınıf sayısı + bölmeler
    "sst5": {"C": 5, "val": "val", "valfs": None, "rep": "test"},
    "sentevalcr": {"C": 2, "val": None, "valfs": None, "rep": "test"},
    "ttc3600": {"C": 6, "val": "val", "valfs": "val_fewshot", "rep": None},
    "tsatweets": {"C": 3, "val": "val", "valfs": "val_fewshot", "rep": None},
    "offenseval_tr": {"C": 2, "val": "val", "valfs": "val_fewshot", "rep": "test"},  # rep yalnız kapı B
}
KAPI_A_SETLERI = {"sst5", "sentevalcr"}
# HF model sha pinleri (literatur-cipa.md §7 + K3'te API ile doğrulandı 2026-10-01)
MODEL_SHA = {
    "sentence-transformers/paraphrase-mpnet-base-v2": "6cc9279c672dc57f94445ef259b28a1b736fec8f",
    "sentence-transformers/paraphrase-multilingual-mpnet-base-v2": "4328cf26390c98c5e3c738b4460a05b95f4911f5",
    "dbmdz/bert-base-turkish-cased": "b6e1de16c983e0f2c70664591ea3f22810072608",
}


def argumanlar():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--yontem", choices=["setfit", "ft"], required=True)
    p.add_argument("--model", required=True, help="HF model kimliği")
    p.add_argument("--set", required=True, choices=sorted(SETLER))
    p.add_argument("--k", required=True, help="sınıf başına örnek (int) veya 'full'")
    p.add_argument("--seed", type=int, required=True)
    p.add_argument("--max-len", type=int, default=256)
    p.add_argument("--out", required=True, help="{RUN_DIR}/metrics.json")
    p.add_argument("--rep-test", action="store_true",
                   help="kapı B: offenseval_tr + k=full + ft için resmî testte rep_* (belgeli test istisnası)")
    p.add_argument("--k5-test", action="store_true",
                   help="K5 test kipi (konu.md tarihli ek 2026-10-02): eğitimden SONRA Türkçe testi değerlendirir; "
                        "sonuçlar ayrı metrics_test.json'a yazılır. sonuclar/test-kilidi.json açık olmalı.")
    p.add_argument("--val-referans", default=None,
                   help="--k5-test ile zorunlu: karşılık gelen val koşumunun metrics.json yolu; val metrikleri "
                        "bit-bit eşleşmezse test değerlendirilmez, rc=98")
    # protokol (varsayılanlar = makale/resmî betik; değiştirmek protokol sapmasıdır)
    p.add_argument("--num-iterations", type=int, default=None, help="SetFit R (varsayılan 20)")
    p.add_argument("--epochs", type=int, default=None, help="FT epoch (k-shot 50, full 15)")
    p.add_argument("--lr", type=float, default=None, help="SetFit gövde lr (2e-5) / FT lr (2e-5 k-shot, 3e-5 full)")
    p.add_argument("--batch-size", type=int, default=None)
    p.add_argument("--sabir", type=int, default=3, help="full FT erken durdurma sabrı (epoch)")
    # bellek politikası (4 GB GTX 1650)
    p.add_argument("--amp", choices=["acik", "kapali"], default="kapali",
                   help="fp16 AMP (varsayılan KAPALI: GTX 1650 (TU117) üzerinde ölçüldü, BERTurk 4x256 adımı fp32 0.39 s vs AMP 1.41 s)")
    p.add_argument("--optim", choices=["adamw_torch", "adamw_bnb_8bit"], default=None,
                   help="varsayılan adamw_torch (makale). 8-bit yalnız deneme amaçlı")
    p.add_argument("--grad-ckpt", choices=["auto", "acik", "kapali"], default="auto",
                   help="gradient checkpointing (yalnız bellek; matematik aynı). auto: setfit (destekleyen gövdede) açık, FT kapalı")
    p.add_argument("--grad-birikim", type=int, default=1,
                   help="etkin batch'i N mikro-batch'e böl + gradyan biriktirme (matematik aynı, yalnız bellek). "
                        "Varsayılan 1; kapı B (full FT, batch 32) için 2")
    p.add_argument("--dondur-gomme", choices=["auto", "acik", "kapali"], default="auto",
                   help="giriş sözcük gömme matrisini dondur (yalnız bellek). auto: setfit→açık, ft→kapalı")
    p.add_argument("--makale-birebir", action="store_true",
                   help="kapı A için makale ayarı: fp32, 32-bit AdamW, grad-ckpt kapalı, gömme eğitilir")
    # kısaltma (duman / ön-uçuş)
    p.add_argument("--max-steps", type=int, default=None)
    p.add_argument("--eval-limit", type=int, default=None, help="değerlendirme bölmelerini ilk N örneğe kısalt")
    p.add_argument("--train-limit", type=int, default=None, help="k=full'da eğitim kümesini N örneğe kısalt")
    p.add_argument("--cevrimici", action="store_true", help="HF hub'a bağlanmaya izin ver (varsayılan çevrimdışı önbellek)")
    return p.parse_args()


# ───────────────────────── yardımcılar ─────────────────────────
def oku_jsonl(yol: Path):
    with open(yol, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def atomik_yaz(yol: Path, veri):
    tmp = yol.with_suffix(yol.suffix + ".tmp")
    tmp.write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, yol)


class Ilerleme:
    """{RUN_DIR}/progress.json yazıcı — kosum.py --kural canlı erken durdurma bunu okur."""

    def __init__(self, run_dir: Path):
        self.yol = run_dir / "progress.json"
        self.son = {}

    def yaz(self, **kv):
        self.son.update({k: v for k, v in kv.items() if v is not None})
        try:
            atomik_yaz(self.yol, self.son)
        except OSError:
            pass


def bellek_bosalt(trainer, model):
    """Eğitim bitti: optimizer durumu + grad'ları GPU'dan at (değerlendirmede VRAM taşmasın)."""
    import gc
    import torch
    for ad in ("optimizer", "lr_scheduler"):
        if hasattr(trainer, ad):
            setattr(trainer, ad, None)
    model.zero_grad(set_to_none=True)
    gc.collect()
    torch.cuda.empty_cache()


def seed_bagla(seed: int):
    import numpy as np
    import torch
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def metrikler(y, p, C):
    from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
    etiketler = list(range(C))
    return {
        "accuracy": float(accuracy_score(y, p)),
        "macro_f1": float(f1_score(y, p, labels=etiketler, average="macro", zero_division=0)),
        "sinif_f1": [float(x) for x in f1_score(y, p, labels=etiketler, average=None, zero_division=0)],
        "karisiklik": confusion_matrix(y, p, labels=etiketler).tolist(),
    }


def main():
    a = argumanlar()
    if not a.cevrimici:
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
    import numpy as np
    import torch

    out = Path(a.out).resolve()
    run_dir = out.parent
    run_dir.mkdir(parents=True, exist_ok=True)
    ilerleme = Ilerleme(run_dir)
    ilerleme.yaz(adim=0, faz="baslangic")

    # ── cihaz: sessiz CPU düşüşü YOK ──
    if not torch.cuda.is_available():
        print("[rakip_kos] HATA: CUDA yok — GPU konusu, CPU'ya sessiz düşüş yapılmaz.", flush=True)
        return 97
    cihaz = f"cuda:0 / {torch.cuda.get_device_name(0)}"
    GPU_TOPLAM = torch.cuda.get_device_properties(0).total_memory

    S = SETLER[a.set]
    C = S["C"]
    full = str(a.k).lower() == "full"
    k = None if full else int(a.k)
    if a.makale_birebir:
        a.amp, a.optim, a.grad_ckpt, a.dondur_gomme = "kapali", "adamw_torch", "kapali", "kapali"
    if a.optim is None:
        a.optim = "adamw_torch"
    dondur = (a.yontem == "setfit") if a.dondur_gomme == "auto" else (a.dondur_gomme == "acik")
    grad_ckpt = (a.yontem == "setfit") if a.grad_ckpt == "auto" else (a.grad_ckpt == "acik")
    if full and a.yontem == "setfit":
        raise SystemExit("HATA: SetFit k=full bu projede tanımlı değil")

    # ── test kilidi ──
    rep_bolme = None
    if a.set in KAPI_A_SETLERI:
        rep_bolme = S["rep"]                                  # İngilizce kapı A: resmî test
    elif a.rep_test:
        if not (a.set == "offenseval_tr" and full and a.yontem == "ft"):
            raise SystemExit("HATA: --rep-test yalnız kapı B (offenseval_tr, k=full, ft) için; Türkçe test kilitli")
        rep_bolme = "test"                                    # kapı B: belgeli istisna
    kisaltilmis = any(x is not None for x in (a.max_steps, a.eval_limit, a.train_limit)) or \
        (a.num_iterations is not None and a.num_iterations != 20) or \
        (a.epochs is not None and a.epochs != (15 if full else 50))
    k5_kilit = k5_ref = None
    if a.k5_test:  # yalnız denetim; eğitim yolunu değiştirmez
        if a.set in KAPI_A_SETLERI or full or a.rep_test or kisaltilmis:
            raise SystemExit("HATA: --k5-test yalnız Türkçe k-shot, kısaltılmamış koşumlarda")
        kp = WS / "sonuclar" / "test-kilidi.json"
        if not kp.exists() or not json.loads(kp.read_text(encoding="utf-8")).get("acik"):
            raise SystemExit("HATA: test kilidi kapalı (sonuclar/test-kilidi.json yok ya da acik≠true)")
        if not a.val_referans or not Path(a.val_referans).exists():
            raise SystemExit("HATA: --k5-test için --val-referans <val koşumu metrics.json> zorunlu")
        import hashlib
        k5_kilit = hashlib.sha256(kp.read_bytes()).hexdigest()
        k5_ref = json.loads(Path(a.val_referans).read_text(encoding="utf-8"))
        if (k5_ref.get("set"), str(k5_ref.get("k")), k5_ref.get("seed")) != (a.set, str(k), a.seed):
            raise SystemExit("HATA: --val-referans (set, k, seed) bu koşumla uyuşmuyor")

    seed_bagla(a.seed)
    dd = WS / "data" / a.set
    train = oku_jsonl(dd / "train.jsonl")
    etiket_adi = {}
    for r in train:
        etiket_adi[int(r["label"])] = r["label_text"]
    assert sorted(etiket_adi) == list(range(C)), f"etiketler {sorted(etiket_adi)} ≠ 0..{C-1}"

    # ── eğitim kümesi: k-shot (resmî örnekleyici) veya tam ──
    import pandas as pd
    if full:
        tr = train
        if a.train_limit:
            rng = random.Random(a.seed)
            tr = rng.sample(train, a.train_limit)
    else:
        from setfit.data import create_samples     # run_fewshot.py → create_fewshot_splits → create_samples
        df = pd.DataFrame(train)
        sdf = create_samples(df, k, a.seed)
        tr = sdf.to_dict("records")
    tr_text = [r["text"] for r in tr]
    tr_y = [int(r["label"]) for r in tr]
    atomik_yaz(run_dir / "kshot_ids.json", {"set": a.set, "k": a.k, "seed": a.seed, "n": len(tr),
                                             "ids": [r["id"] for r in tr] if not full or len(tr) <= 5000 else None})

    def bolme_oku(ad):
        if ad is None:
            return None
        rows = oku_jsonl(dd / f"{ad}.jsonl")
        if a.eval_limit:
            rows = rows[: a.eval_limit]
        return rows

    deg = {"val": bolme_oku(S["val"]), "valfs": bolme_oku(S["valfs"])}
    rep = bolme_oku(rep_bolme) if rep_bolme else None
    print(f"[rakip_kos] {a.yontem} {a.model} set={a.set} k={a.k} seed={a.seed} n_train={len(tr)} "
          f"val={len(deg['val']) if deg['val'] else 0} valfs={len(deg['valfs']) if deg['valfs'] else 0} "
          f"rep={'%s(%d)' % (rep_bolme, len(rep)) if rep else 'yok'} amp={a.amp} optim={a.optim} "
          f"grad_ckpt={grad_ckpt} dondur_gomme={int(dondur)} kisaltilmis={int(kisaltilmis)}", flush=True)

    from transformers import TrainerCallback

    class ProgressCB(TrainerCallback):
        def on_step_end(self, args, state, control, **kw):
            # Windows WDDM: VRAM dolunca OOM yerine paylaşımlı sistem belleğine sessizce taşar (~10x yavaşlama).
            rez = torch.cuda.max_memory_reserved()
            if rez > GPU_TOPLAM - 64 * 2**20:
                raise RuntimeError(f"GPU belleği taştı: rezerv tepe {rez / 2**20:.0f} MB ≥ fiziksel {GPU_TOPLAM / 2**20:.0f} MB "
                                   "(paylaşımlı belleğe düşüş → koşum geçersiz; bellek politikasını gözden geçir)")

        def on_log(self, args, state, control, logs=None, **kw):
            logs = logs or {}
            loss = next((float(v) for kk, v in logs.items() if kk.endswith("loss") and isinstance(v, (int, float))), None)
            ilerleme.yaz(adim=int(state.global_step), loss=loss, faz="egitim")

        def on_evaluate(self, args, state, control, metrics=None, **kw):
            m = metrics or {}
            if "eval_macro_f1" in m:
                ilerleme.yaz(adim=int(state.global_step), val_macro_f1=float(m["eval_macro_f1"]), faz="egitim")

    rev = MODEL_SHA.get(a.model)
    yol = a.model
    if rev and not os.path.isdir(a.model):
        # pinli sha'nın yerel anlık görüntüsü (SetFitModel.from_pretrained revision'ı gövdeye iletmiyor → yol ver)
        from huggingface_hub import snapshot_download
        yol = snapshot_download(a.model, revision=rev, local_files_only=not a.cevrimici,
                                allow_patterns=["*.json", "*.txt", "*.model", "*.safetensors"])
    torch.cuda.reset_peak_memory_stats()
    ek = {}
    t0 = time.time()

    if a.yontem == "setfit":
        from setfit import SetFitModel, Trainer, TrainingArguments
        from datasets import Dataset
        from transformers.training_args import OptimizerNames
        R = a.num_iterations if a.num_iterations is not None else 20
        lr = a.lr if a.lr is not None else 2e-5
        bs = a.batch_size or 16
        model = SetFitModel.from_pretrained(yol)
        model.model_body.max_seq_length = a.max_len
        if dondur:
            model.model_body[0].auto_model.get_input_embeddings().weight.requires_grad_(False)
        if grad_ckpt:
            am = model.model_body[0].auto_model
            if getattr(am, "supports_gradient_checkpointing", False):
                am.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
            else:
                print(f"[rakip_kos] UYARI: {am.__class__.__name__} gradient checkpointing desteklemiyor; kapalı", flush=True)
                grad_ckpt = False
        assert bs % a.grad_birikim == 0, "batch grad-birikim'e bölünmeli"
        targs = TrainingArguments(
            output_dir=str(run_dir / "ckpt"), batch_size=bs // a.grad_birikim, num_epochs=1, num_iterations=R,
            body_learning_rate=lr, seed=a.seed, max_length=a.max_len, use_amp=(a.amp == "acik"),
            max_steps=a.max_steps if a.max_steps else -1, logging_steps=10, eval_strategy="no",
            save_strategy="no", report_to="none", show_progress_bar=False)
        trainer = Trainer(model=model, args=targs, train_dataset=Dataset.from_dict({"text": tr_text, "label": tr_y}),
                          callbacks=[ProgressCB()])
        trainer.st_trainer.args.optim = OptimizerNames(a.optim)
        trainer.st_trainer.args.disable_tqdm = True
        trainer.st_trainer.args.gradient_accumulation_steps = a.grad_birikim
        trainer.train()
        egitim_sure = time.time() - t0
        n_adim = int(trainer.st_trainer.state.global_step)
        ek.update({"num_iterations": R, "lr": lr, "batch_size": bs, "grad_birikim": a.grad_birikim, "n_cift": int(n_adim * bs) if a.max_steps else 2 * R * len(tr)})
        param = sum(p.numel() for p in model.model_body.parameters())
        egitilen = sum(p.numel() for p in model.model_body.parameters() if p.requires_grad)
        egitim_tepe_rezerv = torch.cuda.max_memory_reserved()
        bellek_bosalt(trainer.st_trainer, model.model_body)
        model.model_body.eval()

        def tahmin(rows):
            texts = [r["text"] for r in rows]
            pr = model.predict_proba(texts, batch_size=32, as_numpy=True)
            pr = np.asarray(pr, dtype=np.float64)
            return pr.argmax(1), pr
    else:
        from datasets import Dataset
        from transformers import (AutoModelForSequenceClassification, AutoTokenizer, DataCollatorWithPadding,
                                  EarlyStoppingCallback, Trainer, TrainingArguments)
        tok = AutoTokenizer.from_pretrained(yol)
        id2label = {i: etiket_adi[i] for i in range(C)}
        model = AutoModelForSequenceClassification.from_pretrained(
            yol, num_labels=C, id2label=id2label, label2id={v: i for i, v in id2label.items()})
        if dondur:
            model.get_input_embeddings().weight.requires_grad_(False)
        if grad_ckpt:
            if getattr(model, "supports_gradient_checkpointing", False):
                model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
            else:
                print(f"[rakip_kos] UYARI: {model.__class__.__name__} gradient checkpointing desteklemiyor; kapalı", flush=True)
                grad_ckpt = False

        def tokle(rows_text, rows_y=None):
            d = {"text": rows_text}
            if rows_y is not None:
                d["label"] = rows_y
            ds = Dataset.from_dict(d)
            return ds.map(lambda b: tok(b["text"], truncation=True, max_length=a.max_len), batched=True,
                          remove_columns=["text"])

        ds_tr = tokle(tr_text, tr_y)
        if full:
            lr = a.lr if a.lr is not None else 3e-5
            bs = a.batch_size or 32
            ep = a.epochs if a.epochs is not None else 15
            wd = 0.0
        else:
            lr = a.lr if a.lr is not None else 2e-5
            bs = a.batch_size or 4
            ep = a.epochs if a.epochs is not None else 50
            wd = 0.01
        from sklearn.metrics import f1_score

        def cm(pred):
            yy = pred.label_ids
            pp = pred.predictions.argmax(-1)
            return {"macro_f1": float(f1_score(yy, pp, average="macro")), "accuracy": float((yy == pp).mean())}

        assert bs % a.grad_birikim == 0, "batch grad-birikim'e bölünmeli"
        kw = dict(output_dir=str(run_dir / "ckpt"), learning_rate=lr, per_device_train_batch_size=bs // a.grad_birikim,
                  gradient_accumulation_steps=a.grad_birikim,
                  per_device_eval_batch_size=32, weight_decay=wd, num_train_epochs=ep, warmup_ratio=0.0,
                  lr_scheduler_type="linear", max_grad_norm=1.0, fp16=(a.amp == "acik"), seed=a.seed,
                  data_seed=a.seed, logging_steps=10, report_to="none", optim=a.optim,
                  max_steps=a.max_steps if a.max_steps else -1, dataloader_num_workers=0,
                  disable_tqdm=True)
        cbs = [ProgressCB()]
        ds_ev = None
        if full:
            ds_ev = tokle([r["text"] for r in deg["val"]], [int(r["label"]) for r in deg["val"]])
            kw.update(eval_strategy="epoch", save_strategy="epoch", save_total_limit=1, save_only_model=True,
                      load_best_model_at_end=True, metric_for_best_model="macro_f1", greater_is_better=True)
            cbs.append(EarlyStoppingCallback(early_stopping_patience=a.sabir))
        else:
            kw.update(eval_strategy="no", save_strategy="no")
        targs = TrainingArguments(**kw)
        trainer = Trainer(model=model, args=targs, train_dataset=ds_tr, eval_dataset=ds_ev,
                          data_collator=DataCollatorWithPadding(tok), compute_metrics=cm if full else None,
                          callbacks=cbs)
        trainer.train()
        egitim_sure = time.time() - t0
        n_adim = int(trainer.state.global_step)
        ek.update({"lr": lr, "batch_size": bs, "grad_birikim": a.grad_birikim, "epochs": ep, "weight_decay": wd})
        if full:
            gecmis = [h for h in trainer.state.log_history if "eval_macro_f1" in h]
            ek["en_iyi_epoch"] = float(max(gecmis, key=lambda h: h["eval_macro_f1"])["epoch"]) if gecmis else float("nan")
            ek["kosulan_epoch"] = float(trainer.state.epoch or 0)
        param = sum(p.numel() for p in model.parameters())
        egitilen = sum(p.numel() for p in model.parameters() if p.requires_grad)
        egitim_tepe_rezerv = torch.cuda.max_memory_reserved()
        bellek_bosalt(trainer, model)
        model.eval()

        def tahmin(rows):
            ds = tokle([r["text"] for r in rows])
            logits = trainer.predict(ds).predictions
            logits = logits[0] if isinstance(logits, tuple) else logits
            logits = np.asarray(logits, dtype=np.float64)
            e = np.exp(logits - logits.max(1, keepdims=True))
            pr = e / e.sum(1, keepdims=True)
            return pr.argmax(1), pr

    # ── değerlendirme ──
    ilerleme.yaz(faz="degerlendirme")
    M = {}
    alt = {}
    karis = {"etiketler": [etiket_adi[i] for i in range(C)]}
    preds_satir = []
    onbellek = {}
    for onek, rows in (("val", deg["val"]), ("valfs", deg["valfs"])):
        if not rows:
            continue
        anahtar = tuple(r["id"] for r in rows)
        if anahtar not in onbellek:          # ttc3600: val_fewshot = val (K2 kararı) → bir kez tahmin et
            onbellek[anahtar] = tahmin(rows)
        p, pr = onbellek[anahtar]
        y = [int(r["label"]) for r in rows]
        m = metrikler(y, p.tolist(), C)
        M[f"{onek}_accuracy"] = m["accuracy"]
        M[f"{onek}_macro_f1"] = m["macro_f1"]
        for i, f in enumerate(m["sinif_f1"]):
            alt[f"{onek}_f1_{etiket_adi[i]}"] = f
        karis[onek] = m["karisiklik"]
        bolme_adi = S["val"] if onek == "val" else S["valfs"]
        for r, pi, pri in zip(rows, p.tolist(), pr.tolist()):
            preds_satir.append({"bolme": bolme_adi, "id": r["id"], "y": int(r["label"]), "tahmin": int(pi),
                                "olasilik": [round(x, 6) for x in pri], "uzunluk_kar": len(r["text"])})
    if rep:
        p, pr = tahmin(rep)
        y = [int(r["label"]) for r in rep]
        m = metrikler(y, p.tolist(), C)
        M["rep_accuracy"] = m["accuracy"]
        M["rep_macro_f1"] = m["macro_f1"]
        karis["rep_" + rep_bolme] = m["karisiklik"]
        if a.set in KAPI_A_SETLERI:  # İngilizce resmî test tahminleri (Türkçe test kilidi dışında)
            with open(run_dir / "preds_rep.jsonl", "w", encoding="utf-8") as f:
                for r, pi, pri in zip(rep, p.tolist(), pr.tolist()):
                    f.write(json.dumps({"bolme": rep_bolme, "id": r["id"], "y": int(r["label"]), "tahmin": int(pi),
                                        "olasilik": [round(x, 6) for x in pri]}, ensure_ascii=False) + "\n")
        # kapı B (OffensEval resmî test): tahminler diske YAZILMAZ (K3.5 hata analizi yalnız val'i okur)
    if preds_satir:
        with open(run_dir / "preds_val.jsonl", "w", encoding="utf-8") as f:
            for s in preds_satir:
                f.write(json.dumps(s, ensure_ascii=False) + "\n")
    atomik_yaz(run_dir / "karisiklik.json", karis)
    if a.k5_test:  # ── K5 test kipi: val tahminlerinden SONRA; önce bit-bit val denetimi ──
        anahtarlar = ("val_macro_f1", "valfs_macro_f1", "val_accuracy", "valfs_accuracy")
        fark = {kk: (M.get(kk), k5_ref.get(kk)) for kk in anahtarlar if M.get(kk) != k5_ref.get(kk)}
        if fark:
            atomik_yaz(run_dir / "k5_test_RED.json", {"neden": "val bit-bit eşleşmedi; test DEĞERLENDİRİLMEDİ",
                                                      "referans": a.val_referans, "fark": fark})
            print(f"[rakip_kos] K5-TEST RED: val bit-bit eşleşmedi {fark}", flush=True)
            return 98
        test = oku_jsonl(dd / "test.jsonl")
        p, pr = tahmin(test)
        y = [int(r["label"]) for r in test]
        m = metrikler(y, p.tolist(), C)
        mt = {"test_accuracy": m["accuracy"], "test_macro_f1": m["macro_f1"],
              **{f"test_f1_{etiket_adi[i]}": f for i, f in enumerate(m["sinif_f1"])},
              "test_karisiklik": m["karisiklik"], "n_test": len(test), "val_bitbit": 1,
              "val_referans": a.val_referans, "test_kilidi_sha256": k5_kilit,
              **{kk: M[kk] for kk in anahtarlar if kk in M}}
        atomik_yaz(run_dir / "metrics_test.json", mt)
        with open(run_dir / "preds_test.jsonl", "w", encoding="utf-8") as f:
            for r, pi, pri in zip(test, p.tolist(), pr.tolist()):
                f.write(json.dumps({"bolme": "test", "id": r["id"], "y": int(r["label"]), "tahmin": int(pi),
                                    "olasilik": [round(x, 6) for x in pri]}, ensure_ascii=False) + "\n")

    toplam = time.time() - t0
    metrics = {
        **M,
        "egitim_sure_sn": round(egitim_sure, 2),
        "toplam_sure_sn": round(toplam, 2),
        "n_train": len(tr), "k": ("full" if full else k), "set": a.set, "yontem": a.yontem, "model": a.model,
        "model_sha": rev or "", "seed": a.seed, "max_len": a.max_len, "n_adim": n_adim,
        "param_sayisi": int(param), "egitilen_param": int(egitilen),
        "gpu_bellek_tepe_mb": round(torch.cuda.max_memory_allocated() / 2**20, 1),
        "gpu_bellek_rezerv_tepe_mb": round(torch.cuda.max_memory_reserved() / 2**20, 1),
        "gpu_toplam_mb": round(torch.cuda.get_device_properties(0).total_memory / 2**20, 1),
        "gpu_egitim_rezerv_tepe_mb": round(egitim_tepe_rezerv / 2**20, 1),
        "gpu_tasma": int(torch.cuda.max_memory_reserved() > GPU_TOPLAM - 64 * 2**20),
        "cihaz": cihaz, "amp": int(a.amp == "acik"), "optim": a.optim, "grad_ckpt": int(grad_ckpt),
        "dondur_gomme": int(dondur),
        "kisaltilmis": int(kisaltilmis), **ek, "alt_grup": alt,
    }
    for kk, v in list(metrics.items()):
        if isinstance(v, float) and not math.isfinite(v) and not kk.startswith(("val_", "valfs_", "rep_")):
            metrics[kk] = None if kk != "en_iyi_epoch" else -1.0
    assert not any(kk.startswith("test_") for kk in metrics), "test_ anahtarı yazılamaz (K5'e kadar)"
    atomik_yaz(out, metrics)
    ilerleme.yaz(faz="bitti", **{kk: v for kk, v in M.items() if kk in ("val_macro_f1", "val_accuracy")})
    # checkpoint klasörünü temizle (disk)
    import shutil
    shutil.rmtree(run_dir / "ckpt", ignore_errors=True)
    print("[rakip_kos] METRICS " + json.dumps({kk: v for kk, v in metrics.items() if kk != "alt_grup"}, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
