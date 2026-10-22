# -*- coding: utf-8 -*-
"""
varyantlar/_ortak/ortak.py — K4 varyant sarmalayıcılarının ortak yardımcıları.

Tasarım: varyantlar `scripts/rakip_kos.py`'yi DEĞİŞTİRMEZ; onu modül olarak içe aktarır, yalnız kartın
değişkenine karşılık gelen tek noktayı (model pini / örnek seçici / metin okuyucu) çalışma anında sarar ve
`rk.main()`'i ebeveynle aynı argümanlarla çağırır. Varsayılan köprü davranışı dosya düzeyinde aynen kalır.

İçerik
- rakip_kos_yukle()    : scripts/rakip_kos.py'yi `rk` modülü olarak yükler (HF_HOME vb. ortam ayarları onunla gelir).
- ebeveyn_run(...)     : (set, k, seed) → ebeveyn `baseline_setfit_mmpnet_<offe|tsat>_k<k>` koşumunun klasörü
                         (yalnız .done rc=0 + metrics_var; duman_* ve yetim koşumlar elenir).
- metrics_guncelle(...): {RUN_DIR}/metrics.json'a ek alan yazar (atomik; test_ anahtarı reddedilir).
- K4_SETLER            : K4 seçim setleri (konu.md ÖN-KAYIT madde 1-2: TTC K4'te KULLANILMAZ).
"""
import importlib.util
import json
import os
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[2]

# Ortam: rakip_kos.py modül başında + main() başında yaptığının AYNISI, ama setfit/huggingface_hub/transformers
# İÇE AKTARILMADAN ÖNCE (bu kütüphaneler HF_HOME ve *_OFFLINE değerlerini import anında okur; sarmalayıcı
# setfit'i köprüden önce içe aktarırsa önbellek yolu ve çevrimdışı kip ebeveynden farklı olurdu — CPU kontrolünde
# yakalandı). Değerler köprüyle birebir; setdefault → köprünün kendi setdefault'ları etkisiz kalır (aynı değer).
os.environ.setdefault("HF_HOME", str(WS / "data" / "hf_cache"))
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
os.environ.setdefault("WANDB_DISABLED", "true")
if "--cevrimici" not in sys.argv:
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")

SET_KISA = {"offenseval_tr": "offe", "tsatweets": "tsat"}
K4_SETLER = set(SET_KISA)          # ttc3600 bilerek YOK (ön-kayıt: K4'te TTC'de varyant koşulmaz)
EBEVEYN_KALIP = "baseline_setfit_mmpnet_{kisa}_k{k}"
M_MMPNET = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"


def rakip_kos_yukle():
    yol = WS / "scripts" / "rakip_kos.py"
    spec = importlib.util.spec_from_file_location("rakip_kos", yol)
    rk = importlib.util.module_from_spec(spec)
    sys.modules["rakip_kos"] = rk
    spec.loader.exec_module(rk)
    return rk


def k4_set_denetle(set_adi: str):
    if set_adi not in K4_SETLER:
        raise SystemExit(f"HATA: '{set_adi}' K4 seçim seti değil (izinli: {sorted(K4_SETLER)}). "
                         "konu.md ÖN-KAYIT madde 2: K4 boyunca TTC'de varyant koşulmaz.")


def ebeveyn_run(set_adi: str, k: int, seed: int) -> Path:
    """Ebeveyn koşum klasörü. Tam olarak bir başarılı koşum beklenir (yoksa/fazlaysa hata)."""
    varyant = EBEVEYN_KALIP.format(kisa=SET_KISA[set_adi], k=k)
    adaylar = []
    for d in sorted((WS / "runs").glob(f"*_{varyant}_s{seed}")):
        cfg, done = d / "config.json", d / ".done"
        if not (cfg.exists() and done.exists()):
            continue
        c = json.loads(cfg.read_text(encoding="utf-8"))
        j = json.loads(done.read_text(encoding="utf-8"))
        if c.get("varyant") == varyant and str(c.get("seed")) == str(seed) and j.get("rc") == 0 and j.get("metrics_var"):
            adaylar.append(d)
    if len(adaylar) != 1:
        raise SystemExit(f"HATA: {varyant} s{seed} için {len(adaylar)} başarılı ebeveyn koşumu bulundu (1 bekleniyordu): "
                         f"{[a.name for a in adaylar]}")
    return adaylar[0]


def ebeveyn_kshot_ids(set_adi: str, k: int, seed: int):
    d = ebeveyn_run(set_adi, k, seed)
    j = json.loads((d / "kshot_ids.json").read_text(encoding="utf-8"))
    return d.name, list(j["ids"])


def metrics_guncelle(out: Path, ek: dict):
    m = json.loads(out.read_text(encoding="utf-8"))
    for kk in ek:
        if kk.startswith("test_"):
            raise SystemExit("HATA: test_ anahtarı yazılamaz (K5'e kadar test kilidi)")
        if kk in m:
            raise SystemExit(f"HATA: '{kk}' köprünün yazdığı bir alan; varyant üzerine yazamaz")
    m.update(ek)
    tmp = out.with_suffix(out.suffix + ".tmp")
    tmp.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, out)


def argv_ayir(ozel_parser, argv):
    """Varyanta özgü bayrakları ayıklar; kalanlar (köprü argümanları) aynen rakip_kos'a gider."""
    ozel, kalan = ozel_parser.parse_known_args(argv)
    return ozel, kalan


def kopru_arg(kalan, ad, zorunlu=True):
    """Köprü argv'sinden bir değeri okur (değiştirmez)."""
    if ad in kalan:
        return kalan[kalan.index(ad) + 1]
    if zorunlu:
        raise SystemExit(f"HATA: köprü argümanı {ad} eksik")
    return None
