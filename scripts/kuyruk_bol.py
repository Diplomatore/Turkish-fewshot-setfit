"""kuyruk_bol.py — Uzun bir kuyruğu, Claude Code arka plan Bash sınırına (2 sa) sığan parçalara böler.

Neden: Kanal 1 (`Bash(bg) kuyruk.py kos`) en çok 2 saat yaşar; süre dolunca kuyruk süreci ve o an koşan
koşum öldürülür (2026-10-01, k3-baseline). Koşum satırları DEĞİŞMEZ; yalnız ayrı kuyruk dosyalarına dağıtılır.

Kurallar:
- Zaten başarıyla bitmiş (.done rc=0) (varyant, seed) satırları atlanır (yeniden koşum yok).
- Süre tahmini = zaman_siniri_dk / 3 (rakip-kurucu sınırı ölçülen sürenin ~3 katı yazdı; rakip/KURULUM.md).
- Aşama 1–2 satırları ilk parçada kalır (aşama kapıları orada çalışır); parçalar sırayla doldurulur.
- Her parça için kaynak beklenti dosyası BİREBİR kopyalanır (ön-kayıt içeriği ve _yazildi zaman damgası korunur).
- Kaynak kuyruk dosyası kuyruk/_bolunmus/ altına taşınır (kuyruk.py liste'de BAŞLATILMAMIŞ kalmasın).

Kullanım: python scripts/kuyruk_bol.py <kaynak_ad> [--butce-dk 60] [--on-ek <ad>] [--kuru]
"""
import argparse
import json
import shutil
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]


def bitmis_ciftler():
    ciftler = set()
    for d in (KOK / "runs").iterdir():
        done, cfg = d / ".done", d / "config.json"
        if not (d.is_dir() and done.exists() and cfg.exists()):
            continue
        if json.loads(done.read_text(encoding="utf-8")).get("rc") != 0:
            continue
        c = json.loads(cfg.read_text(encoding="utf-8"))
        ciftler.add((c.get("varyant"), str(c.get("seed"))))
    return ciftler


def main():
    p = argparse.ArgumentParser()
    p.add_argument("kaynak")
    p.add_argument("--butce-dk", type=float, default=60.0)
    p.add_argument("--on-ek", default=None)
    p.add_argument("--kuru", action="store_true")
    a = p.parse_args()

    kq = KOK / "kuyruk" / f"{a.kaynak}.jsonl"
    kb = KOK / "kuyruk" / f"{a.kaynak}.beklenti.json"
    satirlar = [json.loads(s) for s in kq.read_text(encoding="utf-8").splitlines() if s.strip()]
    bitti = bitmis_ciftler()
    kalan = [j for j in satirlar if (j["varyant"], str(j["seed"])) not in bitti]
    kalan.sort(key=lambda j: int(j.get("asama", 3)))  # stabil: aşama sırası korunur

    parcalar, cur, cur_dk = [], [], 0.0
    for j in kalan:
        dk = float(j.get("zaman_siniri_dk", 15)) / 3.0
        erken = int(j.get("asama", 3)) < 3
        if cur and not erken and cur_dk + dk > a.butce_dk:
            parcalar.append((cur, cur_dk)); cur, cur_dk = [], 0.0
        cur.append(j); cur_dk += dk
    if cur:
        parcalar.append((cur, cur_dk))

    on_ek = a.on_ek or a.kaynak
    print(f"{a.kaynak}: {len(satirlar)} satır, {len(satirlar) - len(kalan)} zaten bitti, {len(kalan)} kalan → {len(parcalar)} parça")
    for i, (ps, dk) in enumerate(parcalar, 1):
        ad = f"{on_ek}-p{i:02d}"
        asm = sorted(set(int(j.get("asama", 3)) for j in ps))
        print(f"  {ad}: {len(ps)} koşum, aşamalar {asm}, tahmini ≈{dk:.0f} dk (sınır toplamı {dk*3:.0f} dk)")
        if not a.kuru:
            (KOK / "kuyruk" / f"{ad}.jsonl").write_text(
                "".join(json.dumps(j, ensure_ascii=False) + "\n" for j in ps), encoding="utf-8")
            shutil.copy2(kb, KOK / "kuyruk" / f"{ad}.beklenti.json")
    if not a.kuru:
        arsiv = KOK / "kuyruk" / "_bolunmus"
        arsiv.mkdir(exist_ok=True)
        shutil.move(str(kq), arsiv / kq.name)
        shutil.copy2(kb, arsiv / kb.name)
        print(f"kaynak arşivlendi: kuyruk/_bolunmus/{kq.name}")


if __name__ == "__main__":
    main()
