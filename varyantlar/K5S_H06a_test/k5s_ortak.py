# -*- coding: utf-8 -*-
"""
K5S_H06a_test ortak denetimleri (kart hipotezler/H06a-K5S.md; konu.md TARİHLİ EK 2026-10-22, E2).
Yalnız DENETİM: eğitim yolunu değiştirmez, model/veri yüklemez, GPU'ya dokunmaz, test skoru OKUMAZ.

  test_kilidi()         : sonuclar/test-kilidi.json acik=true şartı (rakip_kos --k5-test ile aynı şart) → sha256
  kisaltma_yok(argv)    : kısaltma bayrakları yok (rakip_kos'un `kisaltilmis` koşulunun bayrak düzeyi karşılığı)
  butce_denetle()       : (D5) E2 kümülatif duvar süresi (.done sure_sn; kuyruk k5s-test-H06a-* + duman_/kontrol_K5S_H06a*) > 7.5 sa → DUR
"""
import hashlib
import json
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
KART = "H06a-K5S"
KUYRUK_ONEK = "k5s-test-H06a"
ADHOC_ONEK = ("duman_K5S_H06a", "kontrol_K5S_H06a")
BUTCE_SA = 9.0                       # kart D5 tavanı
KISALTMA_BAYRAK = ("--max-steps", "--eval-limit", "--train-limit", "--num-iterations", "--epochs")


def test_kilidi():
    kp = WS / "sonuclar" / "test-kilidi.json"
    if not kp.exists() or not json.loads(kp.read_text(encoding="utf-8")).get("acik"):
        raise SystemExit("HATA: test kilidi kapalı (sonuclar/test-kilidi.json yok ya da acik≠true) — başlatılmadı")
    return hashlib.sha256(kp.read_bytes()).hexdigest()


def kisaltma_yok(argv):
    v = [b for b in KISALTMA_BAYRAK if b in argv]
    if v:
        raise SystemExit(f"HATA: K5S test kipi kısaltılmamış koşum ister; bayrak(lar) {v} — başlatılmadı")


def e2_sure_sn():
    """E2 koşumlarının toplam duvar süresi (yalnız config.json + .done okunur; metrik okunmaz)."""
    top = 0.0
    for d in (WS / "runs").iterdir():
        c, dn = d / "config.json", d / ".done"
        if not (d.is_dir() and c.exists() and dn.exists()):
            continue
        cfg = json.loads(c.read_text(encoding="utf-8"))
        if str(cfg.get("kuyruk") or "").startswith(KUYRUK_ONEK) or str(cfg.get("varyant", "")).startswith(ADHOC_ONEK):
            top += float(json.loads(dn.read_text(encoding="utf-8")).get("sure_sn") or 0.0)
    return top


def butce_denetle():
    s = e2_sure_sn()
    if s > BUTCE_SA * 3600:
        raise SystemExit(f"HATA (D5): E2 kümülatif süre {s / 3600:.2f} sa > tavan {BUTCE_SA} sa — koşum başlatılmadı; "
                         "eksik hücreler 'koşulmadı' raporlanır (kart H06a-K5S, öldürme kuralı D5)")
    return round(s / 3600, 3)


def sha256(p: Path):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def jload(p: Path):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def metrics_ekle(out: Path, ek: dict):
    """ortak.metrics_guncelle ile aynı kurallar (test_ öneki yasak, köprü alanı ezilmez)."""
    import os
    m = jload(out)
    for kk in ek:
        if kk.startswith("test_"):
            raise SystemExit("HATA: metrics.json'a test_ anahtarı yazılamaz (test sonuçları metrics_test.json'da)")
        if kk in m:
            raise SystemExit(f"HATA: '{kk}' metrics.json'da zaten var; üzerine yazılmaz")
    m.update(ek)
    tmp = out.with_suffix(out.suffix + ".tmp")
    tmp.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, out)
