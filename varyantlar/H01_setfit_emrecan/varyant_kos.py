#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H01 — SetFit gövdesi mmpnet → emrecan/bert-base-turkish-cased-mean-nli-stsb-tr (kart: hipotezler/H01.md).

Ebeveynden tek fark: --model. Bu sarmalayıcı yalnız yeni gövdenin sha pinini köprünün MODEL_SHA tablosuna
ekler (pinli yerel anlık görüntü, çevrimdışı) ve gövdeyi/seti denetler; geri kalan her şey (create_samples,
R=20, 1 epoch, batch 16, lr 2e-5, LR başlığı, max_len 256, fp32, sözcük gömmesi donuk, grad ckpt) köprünün
ebeveynle aynı varsayılan yolu ile çalışır. scripts/rakip_kos.py DEĞİŞTİRİLMEZ.

Kullanım (kuyruk satırı; ebeveyn satırıyla birebir aynı argümanlar, yalnız betik yolu ve --model farklı):
  env/.venv/Scripts/python.exe varyantlar/H01_setfit_emrecan/varyant_kos.py --yontem setfit \
      --model emrecan/bert-base-turkish-cased-mean-nli-stsb-tr --set tsatweets --k 2 --max-len 256 \
      --seed 0 --out {RUN_DIR}/metrics.json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "_ortak"))
import ortak  # noqa: E402

GOVDE = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
GOVDE_SHA = "7e10e2fbd7627fd0228eb2dbdc9e9da264442bbe"   # HF API 2026-10-01 (kart H01 "Değişen tek şey")


def main():
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)  # kısaltma YOK: "--k" "--kshot-dizin"e yutulmasın
    _, kalan = ortak.argv_ayir(p, sys.argv[1:])
    if ortak.kopru_arg(kalan, "--model") != GOVDE:
        raise SystemExit(f"HATA: H01 gövdesi {GOVDE} olmalı")
    if ortak.kopru_arg(kalan, "--yontem") != "setfit":
        raise SystemExit("HATA: H01 yalnız SetFit")
    ortak.k4_set_denetle(ortak.kopru_arg(kalan, "--set"))
    rk = ortak.rakip_kos_yukle()
    rk.MODEL_SHA[GOVDE] = GOVDE_SHA          # pinli sha → köprü snapshot_download(revision=sha, local_files_only)
    yak = model_yakalayici_kur()
    sys.argv = [str(ortak.WS / "scripts" / "rakip_kos.py")] + kalan
    rc = rk.main()
    if rc == 0:
        ek = {"kart": "H01", **govde_ozellikleri(yak["model"])}
        ortak.metrics_guncelle(Path(ortak.kopru_arg(kalan, "--out")).resolve(), ek)
        print("[H01] " + str(ek), flush=True)
    return rc


def model_yakalayici_kur():
    """SetFitModel.from_pretrained'i SARAR (aynı nesneyi döndürür, hiçbir şeyi değiştirmez); köprünün yüklediği
    modeli koşum sonunda okuyabilmek için referansını saklar. Amaç: kart "max_seq_length=75 → 256 ezildi mi"yi
    argüman yankısından (metrics max_len) değil, yüklenen modülün kendisinden doğrulamak."""
    import setfit
    asil = setfit.SetFitModel.from_pretrained
    yak = {}

    def sarili(*a, **k):
        m = asil(*a, **k)
        yak["model"] = m
        return m

    setfit.SetFitModel.from_pretrained = staticmethod(sarili)
    return yak


def govde_ozellikleri(model):
    body = model.model_body
    tr = body[0]
    am = tr.auto_model
    pool = body[1].get_config_dict() if len(body) > 1 else {}
    return {"govde_max_seq_length": int(body.max_seq_length), "govde_mimari": type(am).__name__,
            "govde_tokenizer": type(tr.tokenizer).__name__, "govde_sozluk": int(am.get_input_embeddings().weight.shape[0]),
            "govde_havuzlama": pool.get("pooling_mode", "?"), "govde_modul_sayisi": len(body),
            "govde_gomme_donuk": int(not am.get_input_embeddings().weight.requires_grad),
            "govde_grad_ckpt": int(bool(getattr(am, "is_gradient_checkpointing", False)))}


if __name__ == "__main__":
    sys.exit(main())
