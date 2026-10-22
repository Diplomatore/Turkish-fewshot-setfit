#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
k3_kuyruk_olustur.py — K3 kuyruklarını (kuyruk/k3-*.jsonl) SK/kuyruk.py `ekle` arayüzüyle yazar.
Kuyrukları BAŞLATMAZ (kosum-izleme.md K1: uzun koşumu yalnız şef başlatır).
Beklenti dosyaları (kuyruk/k3-*.beklenti.json) ayrı betikle (k3_beklenti_yaz.py) koşumdan ÖNCE yazılır.

Kullanım (WS kökünden, orkestra Python'u ile):
  $PY scripts/k3_kuyruk_olustur.py [--sil]      # --sil: henüz koşulmamış k3-* kuyruk dosyalarını sıfırdan yazar
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
SK = WS / "orkestra"  # depo düzeni (README "Dizin haritası")
VENV_PY = str((WS / "env" / ".venv" / "Scripts" / "python.exe").resolve())
KOS = "scripts/rakip_kos.py"

M_MPNET = "sentence-transformers/paraphrase-mpnet-base-v2"
M_MMPNET = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
M_BERTURK = "dbmdz/bert-base-turkish-cased"
SET_KISA = {"ttc3600": "ttc", "tsatweets": "tsat", "offenseval_tr": "offe"}
KLAR = [2, 4, 8, 16, 32]
SEEDLER = [0, 1, 2, 3, 4]

# Duman ölçümünden (KURULUM.md "Ölçülen süreler") türetilen koşum başına zaman sınırı (dk): ~3× ölçülen/tahmin, en az 15.
ZS = {
    ("setfit", "ttc3600"): {2: 15, 4: 20, 8: 30, 16: 55, 32: 110},   # ölçülen 4.4 s/adım, adım = 15k
    ("setfit", "tsatweets"): {2: 15, 4: 15, 8: 15, 16: 15, 32: 15},  # 0.55 s/adım, k=32 ≈ 2.6 dk
    ("setfit", "offenseval_tr"): {2: 15, 4: 15, 8: 15, 16: 15, 32: 15},  # 0.8 s/adım, k=32 ≈ 2.8 dk
    ("ft", "ttc3600"): {2: 15, 4: 15, 8: 15, 16: 30, 32: 50},        # 0.40 s/adım, k=32 2400 adım ≈ 16.5 dk
    ("ft", "tsatweets"): {2: 15, 4: 15, 8: 15, 16: 15, 32: 15},      # 0.14 s/adım
    ("ft", "offenseval_tr"): {2: 15, 4: 15, 8: 15, 16: 15, 32: 15},  # 0.15 s/adım
}
KURAL_KSHOT = {"nan_kes": True, "sabit_sn": 900, "ilerleme_zorunlu_sn": 900}


def ekle(ad, varyant, seed, asama, etiket, zs_dk, kural, argv, gpu=True):
    cmd = [sys.executable, str(SK / "kuyruk.py"), "--kok", str(WS), "ekle", ad, "--varyant", varyant,
           "--seed", str(seed), "--asama", str(asama), "--etiket", etiket, "--zaman-siniri-dk", str(zs_dk),
           "--kural", json.dumps(kural)]
    if gpu:
        cmd.append("--gpu-zorunlu")
    cmd += ["--", VENV_PY, KOS] + argv + ["--seed", str(seed), "--out", "{RUN_DIR}/metrics.json"]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit(f"ekle başarısız: {r.stdout}\n{r.stderr}")


def kapiA():
    ad = "k3-kapiA"
    sst = ["--yontem", "setfit", "--model", M_MPNET, "--set", "sst5", "--k", "8", "--max-len", "256"]
    cr = ["--yontem", "setfit", "--model", M_MPNET, "--set", "sentevalcr", "--k", "8", "--max-len", "256"]
    # aşama 1 — duman: 10 adım, 300 test örneği (kod yolu)
    ekle(ad, "kapiA_duman", 0, 1, "SetFit SST-5 k=8 duman (10 adım)", 15, KURAL_KSHOT,
         sst + ["--makale-birebir", "--max-steps", "10", "--eval-limit", "300"])
    # aşama 2 — ön-uçuş: R=5 (kısaltılmış; arşivlenmiş makale R=5 sonuçlarıyla kıyaslanır), seed 0-1, tüm kollar
    for s in (0, 1):
        ekle(ad, "kapiA_onucus_sst5_R5", s, 2, "SetFit SST-5 k=8 R=5 makale-birebir", 15, KURAL_KSHOT,
             sst + ["--makale-birebir", "--num-iterations", "5"])
        ekle(ad, "kapiA_onucus_sst5_R5_trcfg", s, 2, "SetFit SST-5 k=8 R=5 TR SetFit ayarı (gömme dondurulmuş)", 15, KURAL_KSHOT,
             sst + ["--num-iterations", "5"])
        ekle(ad, "kapiA_onucus_cr_R5", s, 2, "SetFit CR k=8 R=5 makale-birebir", 15, KURAL_KSHOT,
             cr + ["--makale-birebir", "--num-iterations", "5"])
    # aşama 3 — tam: 5 seed × {SST-5 makale-birebir (KAPI), SST-5 TR ayarı, CR makale-birebir (yedek kapı)}
    for s in SEEDLER:
        ekle(ad, "kapiA_setfit_sst5_k8", s, 3, "SetFit resmî protokol SST-5 k=8 (makale-birebir)", 20, KURAL_KSHOT,
             sst + ["--makale-birebir"])
        ekle(ad, "kapiA_setfit_sst5_k8_trcfg", s, 3, "SetFit SST-5 k=8, TR SetFit ayarı (sözcük gömmesi dondurulmuş)", 20,
             KURAL_KSHOT, sst)
        ekle(ad, "kapiA2_setfit_cr_k8", s, 3, "SetFit resmî protokol CR k=8 (makale-birebir, yedek kapı)", 20,
             KURAL_KSHOT, cr + ["--makale-birebir"])


def kapiB():
    ad = "k3-kapiB"
    b = ["--yontem", "ft", "--model", M_BERTURK, "--set", "offenseval_tr", "--k", "full", "--max-len", "256",
         "--grad-birikim", "2"]   # etkin batch 32 = 2×16 (fp32 batch 32 VRAM'i taşırıyor; matematik aynı)
    # aşama 1 — duman: 2000 tweet, 1 epoch, 500 val; TEST OKUNMAZ
    ekle(ad, "kapiB_duman", 0, 1, "BERTurk FT OffensEval duman (2k tweet, 1 epoch)", 15, KURAL_KSHOT,
         b + ["--train-limit", "2000", "--epochs", "1", "--eval-limit", "500"])
    # aşama 2 — ön-uçuş: tam veri, 1 epoch, 2 seed; TEST OKUNMAZ (yalnız val)
    kural2 = {**KURAL_KSHOT, "min_adim": 800, "alt_sinir": {"val_macro_f1": 0.50}}
    for s in (0, 1):
        ekle(ad, "kapiB_onucus_1ep", s, 2, "BERTurk FT OffensEval tam veri 1 epoch (ön-uçuş)", 40, kural2,
             b + ["--epochs", "1"])
    # aşama 3 — tam: 3 seed, Mukayese tarifi (15 epoch üst sınır, en iyi epoch val makro-F1, sabır 3), resmî test rep_*
    kural3 = {**KURAL_KSHOT, "min_adim": 800, "alt_sinir": {"val_macro_f1": 0.50}}
    for s in (0, 1, 2):
        ekle(ad, "kapiB_ft_berturk_offe_full", s, 3, "BERTurk FT OffensEval tam veri (Mukayese tarifi), kapı B",
             ZS_KAPIB_DK, kural3, b + ["--rep-test"])


def baseline(ad, setler):
    yont = {"setfit": ("setfit_mmpnet", M_MMPNET), "ft": ("ft_berturk", M_BERTURK)}

    def argv(y, st, k):
        return ["--yontem", y, "--model", yont[y][1], "--set", st, "--k", str(k), "--max-len", "256"]

    # aşama 1 — duman: her yöntemden 1 kısaltılmış koşum (kuyruğun en uzun metinli seti)
    st0 = setler[0]
    ekle(ad, f"duman_setfit_mmpnet_{SET_KISA[st0]}_k2", 0, 1, f"SetFit mmpnet {st0} k=2 duman", 15, KURAL_KSHOT,
         argv("setfit", st0, 2) + ["--max-steps", "10", "--eval-limit", "120"])
    ekle(ad, f"duman_ft_berturk_{SET_KISA[st0]}_k2", 0, 1, f"BERTurk FT {st0} k=2 duman", 15, KURAL_KSHOT,
         argv("ft", st0, 2) + ["--epochs", "2", "--eval-limit", "120"])
    # aşama 2 — ön-uçuş: TAM PROTOKOL, bütün kollar (2 yöntem × setler), k∈{2 (en zor), 8}, seed 0-1.
    # Bu koşumlar aşama 3'ün parçasıdır (aynı varyant adları; aşama 3 bunları tekrar koşmaz).
    on = set()
    for s in (0, 1):
        for k in (2, 8):
            for st in setler:
                for y in ("setfit", "ft"):
                    v = f"baseline_{yont[y][0]}_{SET_KISA[st]}_k{k}"
                    ekle(ad, v, s, 2, f"{y} {yont[y][1]} {st} k={k} (ön-uçuş, tam protokol)", ZS[(y, st)][k],
                         KURAL_KSHOT, argv(y, st, k))
                    on.add((v, s))
    # aşama 3 — tam: kalan hücreler; seed-major sıra (kesilirse tamamlanmış seed'ler kalır)
    for s in SEEDLER:
        for k in KLAR:
            for st in setler:
                for y in ("setfit", "ft"):
                    v = f"baseline_{yont[y][0]}_{SET_KISA[st]}_k{k}"
                    if (v, s) in on:
                        continue
                    ekle(ad, v, s, 3, f"{y} {yont[y][1]} {st} k={k}", ZS[(y, st)][k], KURAL_KSHOT, argv(y, st, k))


ZS_KAPIB_DK = 240   # ölçülen ~12.6 dk/epoch × en çok 15 epoch ≈ 190 dk + son değerlendirme


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sil", action="store_true")
    p.add_argument("--yalniz", nargs="*", default=["k3-kapiA", "k3-kapiB", "k3-baseline", "k3-baseline-ttc"])
    a = p.parse_args()
    for ad, fn in (("k3-kapiA", kapiA), ("k3-kapiB", kapiB),
                   ("k3-baseline", lambda: baseline("k3-baseline", ["offenseval_tr", "tsatweets"])),
                   ("k3-baseline-ttc", lambda: baseline("k3-baseline-ttc", ["ttc3600"]))):
        if ad not in a.yalniz:
            continue
        j = WS / "kuyruk" / f"{ad}.jsonl"
        if (WS / "runs" / "kuyruklar" / f"{ad}.baslat.json").exists():
            raise SystemExit(f"HATA: {ad} başlatılmış; yeniden yazılamaz (yeni ad kullan: {ad}-v2)")
        if j.exists():
            if not a.sil:
                raise SystemExit(f"HATA: {j} var (--sil ile sıfırdan yaz)")
            j.unlink()
        fn()
        n = sum(1 for l in j.read_text(encoding="utf-8").splitlines() if l.strip())
        print(f"{ad}: {n} satır → {j}")


if __name__ == "__main__":
    main()
