#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
k5_ttc_kuyruk_olustur.py — K5 TTC val doğrulaması (konu.md ÖN-KAYIT madde 3) için aday başına TEK kademeli kuyruk
(`kuyruk/k5-ttc-<ADAY>.jsonl`) ve yalnız MUTLAK kurallı beklenti dosyası (`kuyruk/k5-ttc-<ADAY>.beklenti.json`). Kuyruğu BAŞLATMAZ
(kosum-izleme.md K1: yalnız şef başlatır; `scripts/ayrik_baslat.py k5-ttc-<ADAY>`). Ön-kayıt madde 3: YALNIZ kullanıcının dondurduğu
TEK aday koşulur — iki kuyruk da hazırlanır, biri başlatılır.
  env/.venv/Scripts/python.exe scripts/k5_ttc_kuyruk_olustur.py --aday H04|H06a [--sil] [--kuru]

Satırlar adayın K4 kuyruk satırlarından TÜRETİLİR: yalnız betik yolu (varyantlar/K5_<ADAY>_ttc/varyant_kos.py) ve `--set <offe> → ttc3600`
değişir; diğer bütün köprü argümanları (gövde, --max-len 256, num_iterations/lr varsayılanı → bayrak yok, --secim) birebir (assert; OffE ve
TSAT satırları set dışında aynı olmalı). gpu_zorunlu ve kural K4 satırından kopyalanır; zaman_siniri_dk TTC baseline kuyruğunun
(`kuyruk/k3-baseline-ttc.jsonl`, SetFit satırları) aynı-k sınırlarıdır (TTC'de 256 token'a dolgu her iki tokenizer'da da tam → adım süresi
gövde hesabıyla belirlenir; OffE/TSAT'ta emrecan/mmpnet eğitim süresi oranı ≈0.86–0.89 → mmpnet sınırları emrecan için muhafazakâr).
Aşamalar: 1 = duman (TTC k=2 s0, --max-steps 10 --eval-limit 120 = K4 duman bayrakları) + kontrol satırı (--secim ilk_k + mmpnet gövdesi →
kök baseline baseline_setfit_mmpnet_ttc_k2_s0'ı bit-bit; metrik_ayni_EB) · 2 = ön-uçuş k∈{2,8} × seed 0–1 (4; ızgaranın parçası) ·
3 = kalan 21 (seed-major). Izgara 25 + 2.

TTC baseline SONUÇLARI OKUNMAZ (ön-kayıt: aday dondurulmadan TTC sonucu okunmaz). `ebeveyn` alanı sembolik
(`baseline_setfit_mmpnet_ttc_k<k>_s<seed>` — varyant+seed; run id değil). Ebeveyn-göreli beklenti kuralları (tavan, kontrol satırının
kesin değeri) BURADA YAZILMAZ — `_ebeveyn_goreli_kurallar` alanında nasıl ekleneceği anlatılır.
Süre tahmini: rakip/KURULUM.md ölçümü SetFit mmpnet TTC 4.4 s/adım (k=32, 256 token, donuk gömme + grad ckpt), adım = 2·20·(6k)/16 = 15k,
koşum başına sabit yük ≈35 s (Python + model yükleme + 340 belge değerlendirme); emrecan için oran r=1.0 (muhafazakâr) ve r=0.95 yazdırılır.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = Path(__file__).resolve().parents[1]
SK = WS / "orkestra"  # depo düzeni (README "Dizin haritası")
KLAR = [2, 4, 8, 16, 32]
SEEDLER = [0, 1, 2, 3, 4]
ONUCUS = [(s, k) for s in (0, 1) for k in (2, 8)]
M_MMPNET = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
M_EMRECAN = "emrecan/bert-base-turkish-cased-mean-nli-stsb-tr"
TTC = "ttc3600"
SN_ADIM, SABIT_SN = 4.4, 35.0

ADAYLAR = {
    "H04": {"k4_kuyruk": ["k4-t2-H04"], "k4_onek": "H04_setfit_emrecan_h02sec_", "k4_betik": "varyantlar/H04_emrecan_h02sec/varyant_kos.py",
            "betik": "varyantlar/K5_H04_ttc/varyant_kos.py", "onek": "H04_setfit_emrecan_h02sec_ttc_k{k}",
            "duman": "duman_K5_H04_setfit_emrecan_h02sec_ttc_k2", "kontrol": "kontrol_K5_H04_ilkk_mmpnet_ttc_k2",
            "gomme_bayrak": "secim_gomme_mmpnet", "klasor": "K5_H04_ttc",
            "aciklama": "aday (a) H04: H02 k-means seçimi mmpnet@4328cf26 uzayında (TTC train) + gövde emrecan@7e10e2fb"},
    "H06a": {"k4_kuyruk": ["k4-t3-H06a"], "k4_onek": "H06a_setfit_emrecan_emsec_", "k4_betik": "varyantlar/H06a_emrecan_emsec/varyant_kos.py",
             "betik": "varyantlar/K5_H06a_ttc/varyant_kos.py", "onek": "H06a_setfit_emrecan_emsec_ttc_k{k}",
             "duman": "duman_K5_H06a_setfit_emrecan_emsec_ttc_k2", "kontrol": "kontrol_K5_H06a_ilkk_mmpnet_ttc_k2",
             "gomme_bayrak": "secim_gomme_emrecan", "klasor": "K5_H06a_ttc",
             "aciklama": "aday (b) H06a: k-means seçimi emrecan@7e10e2fb uzayında (TTC train) + gövde emrecan@7e10e2fb"},
}

# TTC val dağılımından türetilmiş şans düzeyleri (kuyruk/k3-baseline-ttc.beklenti.json _aciklama; 6 sınıf, val 340 belge)
RASTGELE, SABIT_MIN = 0.1665, 0.0427
SIGMA = 0.049   # Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std
UST = (0.92, "TTC-3600 tam-veri BERTurk 92.2 F1 (Yıldırım 2024 Tab.5), RF %91.03 acc (Kılınç 2017) → k-shot ≥0.92 sızıntı şüphesi "
             "(literatur-cipa §5; k3-baseline-ttc beklentisiyle aynı)")


def alt_sinir(k, n):
    if k == 2:
        return SABIT_MIN, (f"k=2: en kötü sabit tahmincinin TTC val makro-F1'i {SABIT_MIN} (val dağılımından türetildi; altı = anti-öğrenme/"
                           "etiket kayması). k=2'de (sınıf başına 2 örnek) yanlı bilgisiz sınıflandırıcı tek-biçimli şansın altına meşru "
                           "olarak düşebilir → şans şartı k≥4'te (k3-baseline-ttc beklentisiyle aynı)")
    marj = round(2 * SIGMA / n ** 0.5, 3)
    return round(RASTGELE - marj, 4), (f"k≥4: 6 sınıflı TTC val'de tek-biçimli rastgele tahminin makro-F1'i {RASTGELE} (val dağılımından türetildi) "
                                       f"− seed marjı 2σ/√n = {marj} (σ = {SIGMA} Tunstall ve ark. 2022 arXiv:2209.11055 Tab.2 N=8 ort. std; n={n})")


def k4_satirlari(A):
    """(set, k, seed) → K4 satırı; duman satırı."""
    S, duman = {}, None
    for ad in A["k4_kuyruk"]:
        for l in (WS / "kuyruk" / f"{ad}.jsonl").read_text(encoding="utf-8").splitlines():
            if not l.strip():
                continue
            j = json.loads(l)
            if j["varyant"].startswith("duman_"):
                duman = j
            elif j["varyant"].startswith(A["k4_onek"]):
                kom = j["komut"]
                S[(kom[kom.index("--set") + 1], int(kom[kom.index("--k") + 1]), int(j["seed"]))] = j
    assert len(S) == 50 and duman is not None, (A["k4_kuyruk"], len(S))
    return S, duman


def ttc_zaman_siniri():
    """k3-baseline-ttc.jsonl SetFit satırlarının zaman sınırları ve kuralı (yalnız kuyruk dosyası; koşum sonucu OKUNMAZ)."""
    Z, kural = {}, set()
    for l in (WS / "kuyruk" / "k3-baseline-ttc.jsonl").read_text(encoding="utf-8").splitlines():
        if not l.strip():
            continue
        j = json.loads(l)
        if j["varyant"].startswith("baseline_setfit_mmpnet_ttc_k"):
            k = int(j["varyant"].rsplit("_k", 1)[1])
            Z.setdefault(k, set()).add(float(j["zaman_siniri_dk"]))
            kural.add(j["kural"])
        elif j["varyant"] == "duman_setfit_mmpnet_ttc_k2":
            Z["duman"] = {float(j["zaman_siniri_dk"])}
    assert all(len(v) == 1 for v in Z.values()) and len(kural) == 1, (Z, kural)
    return {k: v.pop() for k, v in Z.items()}, kural.pop()


def turet(A, j, kontrol=False):
    """K4 satırı → K5 komutu: betik yolu + --set ttc3600; kontrol kipinde --secim ilk_k + mmpnet gövdesi."""
    k1 = list(j["komut"])
    assert k1[1] == A["k4_betik"], k1[:3]
    kopru = list(k1[2:])
    i = kopru.index("--set")
    assert kopru[i + 1] in ("offenseval_tr", "tsatweets")
    kopru[i + 1] = TTC
    if kontrol:
        if "--secim" in kopru:
            kopru[kopru.index("--secim") + 1] = "ilk_k"
        else:
            kopru = ["--secim", "ilk_k"] + kopru
        kopru[kopru.index("--model") + 1] = M_MMPNET
    yeni = [k1[0], A["betik"]] + kopru
    # denetim: betik, set (ve kontrolde --secim/--model) dışında K4 satırıyla birebir
    def norm(x):
        x = list(x[2:])
        x[x.index("--set") + 1] = "<SET>"
        if kontrol:
            x = [y for y in x if y not in ("--secim", "kmeans", "ilk_k")]
            x[x.index("--model") + 1] = "<GOVDE>"
        return x
    assert norm(k1) == norm(yeni), (norm(k1), norm(yeni))
    return yeni


def adim(k):
    return 2 * 20 * 6 * k // 16


def tahmin_dk(k, r=1.0):
    return (adim(k) * SN_ADIM * r + SABIT_SN) / 60


def ekle(kok, ad, hip, v, seed, asama, etiket, ebeveyn, zs, kural, komut):
    cmd = [sys.executable, str(SK / "kuyruk.py"), "--kok", str(kok), "ekle", ad, "--varyant", v, "--seed", str(seed),
           "--asama", str(asama), "--etiket", etiket, "--hipotez", hip, "--ebeveyn", ebeveyn,
           "--zaman-siniri-dk", str(zs), "--kural", kural, "--gpu-zorunlu", "--"] + komut
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit(f"ekle başarısız: {r.stdout}\n{r.stderr}")


def ikincil(L):
    return [{"tur": "ikincil_aralik", "metrik": m, "alt": a, "ust": u} for m, a, u in L]


def beklenti(aday, A, plan, zs):
    v = lambda k: A["onek"].format(k=k)  # noqa: E731
    ust, ust_k = UST

    def hucre_kurallari(hucreler):
        L = []
        for k, seeds in sorted(hucreler.items()):
            a_, a_k = alt_sinir(k, 2 if len(seeds) == 2 else 3)
            L.append({"tur": "aralik", "varyant": v(k), "alt": a_, "ust": ust, "kaynak": f"alt: {a_k}; üst: {ust_k}"})
        return L

    mek23 = ikincil([("param_sayisi", 1.10e8, 1.12e8), ("max_len", 256, 256), ("dondur_gomme", 1, 1), ("govde_max_seq_length", 256, 256),
                     ("gpu_tasma", 0, 0), ("egitim_sure_sn", 1, zs[32] * 60), ("kisaltilmis", 0, 0), ("val_macro_f1", 0, 1),
                     ("valfs_macro_f1", 0, 1), ("kshot_gecerli", 1, 1), ("n_train_tutarli", 1, 1), ("secim_sha_ozet_ayni", 1, 1),
                     (A["gomme_bayrak"], 1, 1), ("plasebo_metrik_ayni_EB", 0, 0)])
    mek1 = ikincil([("gpu_tasma", 0, 0), ("max_len", 256, 256), ("dondur_gomme", 1, 1), ("govde_max_seq_length", 256, 256),
                    ("kshot_gecerli", 1, 1), ("n_train_tutarli", 1, 1), ("kshot_ayni_EB", 1, 1), ("metrik_ayni_EB", 1, 1)])
    a2 = {}
    a3 = {}
    for x in plan:
        if x["asama"] == 2:
            a2.setdefault(x["k"], []).append(x["seed"])
        elif x["asama"] == 3:
            a3.setdefault(x["k"], []).append(x["seed"])
    n3 = sum(len(s) for s in a3.values())
    B = {"_aciklama": (
            f"ÖN-KAYIT (K5 TTC val doğrulaması, konu.md ÖN-KAYIT madde 3; {A['aciklama']}). Kuyruk başlatılmadan ÖNCE yazıldı; koşum sonrası "
            "değiştirilmez. Metrik valfs_macro_f1 (TTC'de val_fewshot = val, 340 belge → valfs_* = val_*; madde 3'ün 'TTC val makro-F1'i), "
            "yön max. YALNIZ MUTLAK KURALLAR: sonlu, [0,1] / şans-düzeyi alt sınırı (6 sınıflı TTC val dağılımından; k3-baseline-ttc "
            "beklentisiyle aynı türetme), literatür üst sınırı 0.92, seed/kol farklılığı ve sarmalayıcının mekanik bayrakları. TTC baseline "
            "ölçümü GEREKTİREN ebeveyn-göreli kurallar (yon_vs, tavan, kontrol satırının kesin değeri) bilerek YAZILMADI — ön-kayıt: aday "
            "dondurulmadan TTC sonucu okunmaz (bkz. _ebeveyn_goreli_kurallar). Mekanik bayraklardan metrik_ayni_EB / kshot_ayni_EB (kontrol "
            "satırı) ve plasebo_metrik_ayni_EB (ızgara) sarmalayıcı tarafından KOŞUM ANINDA kök baseline'ın aynı (k, seed) koşumuyla "
            "karşılaştırılarak yazılır; bu dosya hiçbir TTC değeri içermez. TEK kuyruk: aşama 1 ve 2 kapıları kuyruk.py --kademeli tarafından "
            f"otomatik; aşama 3 son aşama → şef elle `beklenti_kontrol.py --kok WS --kuyruk k5-ttc-{aday} --asama 3`. Karar (genelleşti/"
            f"genelleşmedi) beklenti kapısında DEĞİL, `scripts/k5_ttc_karar.py --aday {aday}` ile (25 (k,seed) çifti, madde 3)."),
         "metrik": "valfs_macro_f1", "yon": "max", "asama": {}}
    B["asama"]["1"] = {
        "aciklama": f"DUMAN — TTC k=2 s0 kısaltılmış (--max-steps 10 --eval-limit 120) + kontrol satırı {A['kontrol']} (--secim ilk_k, gövde "
                    "mmpnet, tam protokol → kök baseline baseline_setfit_mmpnet_ttc_k2_s0 bit-bit; sarmalayıcı zincirinin TTC'de ebeveyn yolunu "
                    "bozmadığının kanıtı)",
        "kurallar": [{"tur": "sonlu"}, {"tur": "min_kosum", "n": 2},
                     {"tur": "aralik", "varyant": A["duman"], "alt": 0.0, "ust": 1.0, "kaynak": "metrik tanımı gereği [0,1] (duman, kısaltılmış)"},
                     {"tur": "aralik", "varyant": A["kontrol"], "alt": 0.0, "ust": 1.0,
                      "kaynak": "metrik tanımı gereği [0,1]; bit-bit eşitlik metrik_ayni_EB = 1 bayrağıyla sınanır (kesin değer TTC baseline "
                                "ölçümü gerektirir → yazılmadı)"}] + mek1}
    B["asama"]["2"] = {"aciklama": "ÖN-UÇUŞ — tam protokol, TTC k∈{2, 8} × seed 0–1 (aşama 3 ızgarasının parçası; 4 koşum)",
                       "kurallar": [{"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}] + hucre_kurallari(a2) + mek23}
    B["asama"]["3"] = {"aciklama": f"TAM — kalan {n3} koşum (k∈{{4,16,32}} × 5 seed, k∈{{2,8}} × seed 2–4). Kuyruğun son aşaması → otomatik "
                                   "kapı YOK; şef elle koşar.",
                       "kurallar": [{"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}, {"tur": "min_kosum", "n": n3}]
                       + hucre_kurallari(a3) + mek23}
    B["_ebeveyn_goreli_kurallar"] = (
        "ERTELENDİ. Ne zaman: TTC baseline kuyruğu (k3-baseline-ttc) bitip runs/kuyruklar/k3-baseline-ttc.KUYRUK.done yazıldıktan ve aday "
        "kullanıcı kararıyla dondurulduktan (günlükte tarihli kayıt) SONRA, K5 kuyruğu BAŞLATILMADAN önce. Nasıl: bu dosya yerinde "
        "değiştirilmez; `kuyruk/k5-ttc-<ADAY>.beklenti.json`'un kopyasına `asama.2/3.kurallar` altına eklenir ve `_ek_yazildi` damgası + "
        "eklenen kuralların gerekçesi yazılır (özgün `_yazildi` korunur; özgün dosya `kuyruk/_onceki/` altına arşivlenir). Aday "
        "koşumları aynı kuyrukta baseline'ı içermediğinden beklenti_kontrol'ün 'tavan'/'yon_vs' türleri doğrudan kullanılamaz → K4'teki gibi "
        "baseline_setfit_mmpnet_ttc_k<k> 5-seed hücre ortalaması e_k'dan mutlak sınıra çevrilir: (i) TAVAN: `aralik` varyant=<aday>_ttc_k<k>, "
        "ust = e_k + T (T için ön-kayıtlı TTC değeri YOK; öneri: kartların hücre tavanı ölçeği, H04 0.10 — kullanıcı/şef kararı), "
        "kısmi-seed aşamalarında İHLAL teşhis edilir, karar k5_ttc_karar.py'de; (ii) kontrol satırının kesin değeri: `aralik` "
        "varyant=kontrol_K5_<ADAY>_ilkk_mmpnet_ttc_k2, alt = ust = baseline_setfit_mmpnet_ttc_k2_s0 valfs_macro_f1 (metrik_ayni_EB "
        "bayrağıyla aynı bilgiyi verir; zorunlu değil). Ön-kayıt madde 3'te YÖN KURALI yok → aşama 2'ye yon_vs EKLENMEZ (sonuç ne olursa "
        "olsun 25 koşum tamamlanır ve makaleye girer).")
    B["_secim_dosyalari_sha256"] = {r.get("dosya", f"ttc3600_k{r['k']}_s{r['seed']}.json"): r["sha256"]
                                    for r in json.loads((WS / "varyantlar" / A["klasor"] / "kshot" / "_ozet.json").read_text(encoding="utf-8"))}
    B["_sarmalayici_sha256"] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in sorted((WS / "varyantlar" / A["klasor"]).glob("*.py"))}
    B["_onkayit"] = {"dosya": "konu.md", "sha256": hashlib.sha256((WS / "konu.md").read_bytes()).hexdigest(),
                     "madde": "ÖN-KAYIT — Eleme Protokolü, madde 3"}
    B["_yazildi"] = datetime.now().isoformat(timespec="seconds")
    return B


def main():
    p = argparse.ArgumentParser(allow_abbrev=False)
    p.add_argument("--aday", choices=sorted(ADAYLAR), required=True)
    p.add_argument("--sil", action="store_true", help="henüz başlatılmamış kuyruk dosyasını sıfırdan yaz")
    p.add_argument("--kuru", action="store_true", help="yalnız planı yazdır")
    a = p.parse_args()
    A = ADAYLAR[a.aday]
    AD = f"k5-ttc-{a.aday}"
    if (WS / "runs" / "kuyruklar" / f"{AD}.baslat.json").exists() or (WS / "runs" / "kuyruklar" / f"{AD}.KUYRUK.done").exists():
        raise SystemExit(f"HATA: {AD} başlatılmış; yeniden yazılamaz")
    for kal in (A["onek"].format(k="*"), A["duman"], A["kontrol"]):
        if any((WS / "runs").glob(f"*_{kal}_s*")):
            raise SystemExit(f"HATA: runs/ altında {kal} koşumu var — beklenti 'koşumdan önce' yazılamaz")
    kshot = WS / "varyantlar" / A["klasor"] / "kshot"
    oz = json.loads((kshot / "_ozet.json").read_text(encoding="utf-8"))
    assert len(oz) == 25, f"{kshot}: 25 seçim dosyası beklenir ({len(oz)})"
    for r in oz:
        f = kshot / f"ttc3600_k{r['k']}_s{r['seed']}.json"
        assert hashlib.sha256(f.read_bytes()).hexdigest() == r["sha256"], f"seçim dosyası _ozet ile uyuşmuyor: {f}"

    S, duman = k4_satirlari(A)
    zs, kural = ttc_zaman_siniri()
    for (st, k, s), j in S.items():                                  # K4 satırları set dışında birebir (TTC'ye taşınabilir)
        o = S[("offenseval_tr", k, s)]
        assert turet(A, j) == turet(A, o), f"OffE/TSAT satırları set dışında farklı: {k} {s}"
        assert j["kural"] == kural and j["gpu_zorunlu"] is True, (j["kural"], kural)
    plan = []
    dk = turet(A, duman)
    assert dk[dk.index("--max-len") + 2:dk.index("--seed")] == ["--max-steps", "10", "--eval-limit", "120"], dk
    eb = lambda k, s: f"baseline_setfit_mmpnet_ttc_k{k}_s{s}"  # noqa: E731
    plan.append({"v": A["duman"], "seed": 0, "k": 2, "asama": 1, "zs": zs["duman"], "eb": eb(2, 0), "komut": dk,
                 "etiket": f"K5 TTC duman — {A['aciklama']} — ttc3600 k=2 (kısaltılmış: 10 adım, 120 değerlendirme örneği)",
                 "dk": (10 * SN_ADIM + 50) / 60})
    plan.append({"v": A["kontrol"], "seed": 0, "k": 2, "asama": 1, "zs": zs[2], "eb": eb(2, 0),
                 "komut": turet(A, S[("offenseval_tr", 2, 0)], kontrol=True),
                 "etiket": f"K5 TTC kontrol ({a.aday} sarmalayıcısı, --secim ilk_k + gövde mmpnet) → baseline_setfit_mmpnet_ttc_k2_s0 bit-bit",
                 "dk": tahmin_dk(2)})
    for s, k in ONUCUS:
        plan.append({"v": A["onek"].format(k=k), "seed": s, "k": k, "asama": 2, "zs": zs[k], "eb": eb(k, s),
                     "komut": turet(A, S[("offenseval_tr", k, s)]), "dk": tahmin_dk(k),
                     "etiket": f"K5 TTC val doğrulaması — {A['aciklama']} — ttc3600 k={k} (ön-uçuş, tam protokol)"})
    for s in SEEDLER:
        for k in KLAR:
            if (s, k) in ONUCUS:
                continue
            plan.append({"v": A["onek"].format(k=k), "seed": s, "k": k, "asama": 3, "zs": zs[k], "eb": eb(k, s),
                         "komut": turet(A, S[("offenseval_tr", k, s)]), "dk": tahmin_dk(k),
                         "etiket": f"K5 TTC val doğrulaması — {A['aciklama']} — ttc3600 k={k}"})
    izgara = [x for x in plan if x["asama"] in (2, 3)]
    assert len(izgara) == 25 and len({(x["v"], x["seed"]) for x in izgara}) == 25
    toplam = sum(x["dk"] for x in plan)
    toplam95 = sum(((adim(x["k"]) * SN_ADIM * 0.95 + SABIT_SN) / 60) if x["asama"] in (2, 3) or x["v"] == A["kontrol"] else x["dk"]
                   for x in plan)
    asm = {i: sum(1 for x in plan if x["asama"] == i) for i in (1, 2, 3)}
    print(f"{AD}: {len(plan)} satır (aşama {asm}); tahmini ≈{toplam:.0f} dk ≈{toplam / 60:.2f} sa (r=1.0, muhafazakâr) · "
          f"≈{toplam95:.0f} dk (r=0.95) · zaman sınırları toplamı {sum(x['zs'] for x in plan):.0f} dk")
    if a.kuru:
        for x in plan:
            print(x["asama"], x["v"], x["seed"], x["zs"], "eb", x["eb"], " ".join(x["komut"][1:]))
        return 0
    jq = WS / "kuyruk" / f"{AD}.jsonl"
    if jq.exists():
        if not a.sil:
            raise SystemExit(f"HATA: {jq} var (--sil ile sıfırdan yaz)")
        jq.unlink()
    for x in plan:
        ekle(WS, AD, a.aday, x["v"], x["seed"], x["asama"], x["etiket"], x["eb"], x["zs"], kural, x["komut"])
    B = beklenti(a.aday, A, plan, zs)
    B["_tahmini_dk"] = {"r_1.0": round(toplam, 1), "r_0.95": round(toplam95, 1),
                        "kaynak": f"rakip/KURULUM.md SetFit mmpnet TTC {SN_ADIM} s/adım × adım(15k) × r + {SABIT_SN:.0f} s/koşum"}
    (WS / "kuyruk" / f"{AD}.beklenti.json").write_text(json.dumps(B, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"yazıldı: {jq} ve {AD}.beklenti.json (BAŞLATILMADI)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
