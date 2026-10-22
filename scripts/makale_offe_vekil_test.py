#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
makale_offe_vekil_test.py — (makale için sonradan eklendi, 2026-10-04; deney-gelistirici, makale-uret Faz 1.5 madde M3)

*** AÇIKLAYICI — post-hoc, ÖN-KAYITSIZ analiz. Test'e yeni tahmin üretmez; mevcut preds_test.jsonl okunur. ***

Soru: tahlil-tur2.md §4c'deki eğitim-öncesi geometri vekili (k-shot sınıf merkezleri ön-eğitimli uzayda; train havuzundaki
tahmin-OFF oranı; YALNIZ train metninden, koşumdan bağımsız) test bölmesinde gözlenen tahmin-OFF oranı / OFF-çöküşüyle de
ilişkili mi? Yalnız iki kol (EB = baseline_setfit_mmpnet: rastgele k-shot + mmpnet uzayı; H04: k-means k-shot + emrecan uzayı);
H01/H02'nin test tahmini YOK (test-bir-kez ön-kaydı) → val'deki dört-kollu ρ=0.82 testte yeniden üretilemez.

Girdiler (salt okunur):
  * vekil: sonuclar/tur2_offe_kucukk.csv  (EB: geo_rastgele_mmpnet_havuz_tahmin_1, H04: geo_kmeans_emrecan_havuz_tahmin_1)
  * vekil BAĞIMSIZ yeniden hesap (assert, ≤1e-5): test koşumlarının kshot_ids.json + varyantlar/H02_kmeans/cache (mmpnet),
    varyantlar/H06a_emrecan_emsec/cache (emrecan) npz; tanım analiz_tur2.geometri ile aynı (sınıf merkezi → L2 normalize →
    önbellekteki tüm train metinleri en yakın merkeze; havuz_tahmin_1 = OFF'a atanan pay). Ayrıca test kshot = val kshot (assert).
  * gözlenen: hata_kirilim_kazanan.kosumlar / bolme_oku / olc (test: preds_test.jsonl; val tam + val_fewshot: preds_val.jsonl)
  * val dört-kollu referans ρ: sonuclar/tur2_ozet.json geometri.vekil_offe_k2_4kol / vekil_offe_k<=4_4kol

HÜKÜM ÖLÇÜTÜ (sonuç görülmeden, bu betik yazılırken sabitlendi):
  "DESTEK"      : ρ_test(k≤4, n=20) ≥ 0.5 VE p < 0.05 VE testteki her OFF-çöküşünde vekil > 0.68 (val'deki post-hoc eşik)
  "ZAYIF"       : 0 < ρ_test < 0.5  YA DA  p ≥ 0.05  YA DA  bir test çöküşünde vekil ≤ 0.68
  "DESTEK YOK"  : ρ_test ≤ 0
  (k=2, n=10 satırı aynı eşiklerle ayrıca etiketlenir; ana hüküm k≤4.)
Çıktı: sonuclar/makale/offe_kucukk_test_vekil.csv, sonuclar/makale/offe_kucukk_test_vekil.md
Kullanım (DY kökü): PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 env/.venv/Scripts/python.exe scripts/makale_offe_vekil_test.py
"""
import csv, json, sys
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hata_kirilim_kazanan as HK  # noqa: E402  (kosumlar, bolme_oku, olc, jl; main çağrılmaz)

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = HK.WS
OUT = WS / "sonuclar" / "makale"
KS_ = [2, 4]
SEEDS = HK.SEEDS
VEKIL_SUTUN = {"EB": "geo_rastgele_mmpnet_havuz_tahmin_1", "H04": "geo_kmeans_emrecan_havuz_tahmin_1"}
UZAY = {"EB": ("mmpnet", WS / "varyantlar/H02_kmeans/cache/offenseval_tr_mmpnet4328cf26_L256.npz"),
        "H04": ("emrecan", WS / "varyantlar/H06a_emrecan_emsec/cache/offenseval_tr_emrecan7e10e2fb_L256.npz")}
ESIK_RHO, ESIK_P, ESIK_VEKIL = 0.5, 0.05, 0.68


def hukum(rho, p, cokme_vekilleri):
    if rho <= 0:
        return "DESTEK YOK"
    if rho >= ESIK_RHO and p < ESIK_P and all(v > ESIK_VEKIL for v in cokme_vekilleri):
        return "DESTEK"
    return "ZAYIF"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    VAL, TEST, den = HK.kosumlar()
    assert den["test_val_bitbit_degil"] == 0
    tk = {(r["k"], r["seed"]): r for r in csv.DictReader(open(WS / "sonuclar" / "tur2_offe_kucukk.csv", encoding="utf-8"))
          if r["set"] == "offe"}
    train = {r["id"]: r["label"] for r in HK.jl(WS / "data" / "offenseval_tr" / "train.jsonl")}
    emb = {}
    for kol, (_, p) in UZAY.items():
        z = np.load(p, allow_pickle=False)
        ids = [str(i) for i in z["ids"]]
        emb[kol] = (dict(zip(ids, range(len(ids)))), z["emb"].astype(np.float64), np.array([train[i] for i in ids]))

    def vekil_yeniden(kol, ks_ids):
        idx, E, Y = emb[kol]
        X = E[[idx[i] for i in ks_ids]]; y = np.array([train[i] for i in ks_ids])
        C = np.stack([X[y == c].mean(0) for c in range(2)]); C /= np.linalg.norm(C, axis=1, keepdims=True)
        return float(np.mean((E @ C.T).argmax(1) == 1))

    rows, maxfark = [], 0.0
    for k in KS_:
        for sd in SEEDS:
            for kol in ("EB", "H04"):
                dt, dv = TEST[(kol, "offe", k, sd)], VAL[(kol, "offe", k, sd)]
                ks_t = json.loads((dt / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
                ks_v = json.loads((dv / "kshot_ids.json").read_text(encoding="utf-8"))["ids"]
                assert ks_t == ks_v, f"test k-shot ≠ val k-shot {kol} k{k} s{sd}"
                v_csv = float(tk[(str(k), str(sd))][VEKIL_SUTUN[kol]])
                v_yeni = vekil_yeniden(kol, ks_t)
                maxfark = max(maxfark, abs(v_csv - v_yeni))
                assert abs(v_csv - v_yeni) <= 1e-5, (kol, k, sd, v_csv, v_yeni)
                ot = HK.olc("offe", HK.bolme_oku(dt, "test"))
                ov = HK.olc("offe", HK.bolme_oku(dv, "val"))
                of = HK.olc("offe", HK.bolme_oku(dv, "val_fewshot"))
                rows.append(dict(etiket="AÇIKLAYICI post-hoc ön-kayıtsız", k=k, seed=sd, kol=kol, vekil_uzay=UZAY[kol][0],
                                 vekil_havuz_tahminOFF=v_yeni,
                                 test_tahminOFF=ot["tahmin_OFF"], test_cokme=ot["cokme"], test_mf1=ot["mf1"], test_f1_NOT=ot["f1_NOT"],
                                 val_tahminOFF=ov["tahmin_OFF"], val_cokme=ov["cokme"], val_mf1=ov["mf1"],
                                 valfs_tahminOFF=of["tahmin_OFF"], valfs_cokme=of["cokme"], valfs_mf1=of["mf1"],
                                 test_kosum=dt.name, val_kosum=dv.name))
    with open(OUT / "offe_kucukk_test_vekil.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader()
        for r in rows:
            w.writerow({a: (round(b, 5) if isinstance(b, float) else b) for a, b in r.items()})

    # ---- korelasyonlar ----
    def sp(sub, x, y):
        r = stats.spearmanr([t[x] for t in sub], [t[y] for t in sub]); return float(r.statistic), float(r.pvalue)
    K = []
    for band, kk, kollar in [("k=2, EB+H04", (2,), ("EB", "H04")), ("k≤4, EB+H04", (2, 4), ("EB", "H04")),
                             ("k≤4, yalnız H04", (2, 4), ("H04",)), ("k≤4, yalnız EB", (2, 4), ("EB",))]:
        sub = [t for t in rows if t["k"] in kk and t["kol"] in kollar]
        r = dict(kapsam=band, n=len(sub))
        for b in ("test", "val", "valfs"):
            r[f"rho_{b}"], r[f"p_{b}"] = sp(sub, "vekil_havuz_tahminOFF", f"{b}_tahminOFF")
        r["rho_test_mf1"], r["p_test_mf1"] = sp(sub, "vekil_havuz_tahminOFF", "test_mf1")
        # aynı modellerin val ↔ test davranış benzerliği (test ρ'sunun bağımsız kanıt olmadığını ölçmek için)
        r["rho_valtam_vs_test_tahminOFF"], r["p_valtam_vs_test_tahminOFF"] = sp(sub, "val_tahminOFF", "test_tahminOFF")
        cok = [t["vekil_havuz_tahminOFF"] for t in sub if t["test_cokme"]]
        r["test_cokme_n"] = len(cok); r["test_cokme_vekil"] = [round(v, 3) for v in cok]
        r["vekil>0.68_n"] = sum(t["vekil_havuz_tahminOFF"] > ESIK_VEKIL for t in sub)
        r["vekil>0.68_test_cokme"] = sum(t["test_cokme"] for t in sub if t["vekil_havuz_tahminOFF"] > ESIK_VEKIL)
        r["hukum_test"] = hukum(r["rho_test"], r["p_test"], cok) if "EB+H04" in band else "(bilgi)"
        K.append(r)
    g = json.loads((WS / "sonuclar" / "tur2_ozet.json").read_text(encoding="utf-8"))["geometri"]
    ref = {b: g[f"vekil_offe_{b}_4kol"] for b in ("k2", "k<=4")}
    ana = K[1]
    (OUT / "offe_kucukk_test_vekil_ozet.json").write_text(json.dumps(dict(korelasyon=K, val_4kol_referans=ref,
                                                                         vekil_yeniden_hesap_max_fark=maxfark), ensure_ascii=False, indent=1),
                                                         encoding="utf-8")

    # ---- md ----
    L = ["# OffE k≤4 mekanizması — geometri vekili TEST üzerinde",
         "",
         "**ETİKET: AÇIKLAYICI — post-hoc, ÖN-KAYITSIZ.** Bu analiz test kilidi açıldıktan sonra (2026-10-04) tasarlandı. Test'e yeni tahmin "
         "üretilmedi, yalnız mevcut `preds_test.jsonl` okundu. Sonuç bir hipotez testi değildir; yalnız val'de bulunan mekanizmanın testte "
         "de görünüp görünmediğini betimler.",
         "",
         "*Betik: `scripts/makale_offe_vekil_test.py` (makale için sonradan eklendi, 2026-10-04). Veri: `offe_kucukk_test_vekil.csv`.*",
         "",
         "## Yöntem",
         "- **Vekil:** tahlil-tur2 §4c ile aynı tanımı kullanır. Her koşumun k-shot örneklerinden kolun kendi ön-eğitimli uzayında sınıf merkezleri "
         "alınır (EB: rastgele k-shot + mmpnet; H04: k-means k-shot + emrecan). Önbellekteki 2981 OffE train metni en yakın merkeze atanır ve "
         "OFF'a atanan pay hesaplanır. Vekil yalnız train metninden gelir; koşumdan, val'den ve testten bağımsızdır.",
         f"- **Denetimler:** Vekil `tur2_offe_kucukk.csv` değerleriyle bağımsız olarak yeniden hesaplandı (en büyük fark {maxfark:.1e}). "
         "Test koşumlarının k-shot'u val koşumlarınınkiyle 20/20 aynı.",
         "- **Gözlenen:** Test tahmin-OFF oranı ve çöküş (>%90 tek sınıf), `hata_kirilim_kazanan.olc` tanımıyla hesaplandı. Test ve tam val "
         "doğal önsellidir (test %20,3 OFF); val_fewshot dengelidir. Spearman sıra tabanlı olduğu için düzey farkından etkilenmez.",
         "- **Sınır:** Testte yalnız iki kol var (EB, H04). Val'deki ρ=0,82 dört kolla hesaplanmıştı (EB, H01, H02, H04). H01 ve H02'nin test "
         "tahmini yok ve test-bir-kez ön-kaydı gereği üretilmedi. Bu yüzden iki kollu test ρ'su val'deki dört kollu ρ ile doğrudan "
         "karşılaştırılamaz. Karşılaştırma için aynı iki kolun val ρ'su yan yana verilir.",
         "",
         "## Hüküm ölçütü (betikte sonuç görülmeden sabitlendi)",
         f"- **DESTEK:** ρ_test(k≤4, n=20) ≥ {ESIK_RHO}, p < {ESIK_P} ve testteki her OFF-çöküşünde vekil > {ESIK_VEKIL}",
         "- **ZAYIF:** 0 < ρ < 0,5, ya da p ≥ 0,05, ya da vekili ≤ 0,68 olan bir çöküş var",
         "- **DESTEK YOK:** ρ ≤ 0",
         "",
         "## Sonuç: Spearman ρ (vekil ↔ gözlenen tahmin-OFF)",
         "",
         "| kapsam | n | ρ test (p) | ρ val tam (p) | ρ val_fewshot (p) | ρ vekil↔test makro-F1 (p) | test çöküşü: n, vekilleri | vekil>0,68: n / test çöküşü | hüküm (test) |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in K:
        L.append(f"| {r['kapsam']} | {r['n']} | {r['rho_test']:.3f} ({r['p_test']:.2g}) | {r['rho_val']:.3f} ({r['p_val']:.2g}) | "
                 f"{r['rho_valfs']:.3f} ({r['p_valfs']:.2g}) | {r['rho_test_mf1']:.3f} ({r['p_test_mf1']:.2g}) | {r['test_cokme_n']}, "
                 f"{r['test_cokme_vekil']} | {r['vekil>0.68_n']} / {r['vekil>0.68_test_cokme']} | {r['hukum_test']} |")
    L += ["",
          f"Val referansı (dört kol, valfs tahmin-OFF; `tur2_ozet.json`): k=2 ρ = {ref['k2']['rho_havuzOFF_vs_valfsOFF']:.3f} "
          f"(n={ref['k2']['n']}, p={ref['k2']['p']:.1e}); k≤4 ρ = {ref['k<=4']['rho_havuzOFF_vs_valfsOFF']:.3f} (n={ref['k<=4']['n']}, "
          f"p={ref['k<=4']['p']:.1e}).",
          "",
          "## Seed düzeyi (k≤4)",
          "",
          "| k | seed | kol | vekil | test tahmin-OFF | test çöküş | test makro-F1 | val tahmin-OFF | valfs tahmin-OFF |",
          "|---|---|---|---|---|---|---|---|---|"]
    for t in rows:
        L.append(f"| {t['k']} | {t['seed']} | {t['kol']} | {t['vekil_havuz_tahminOFF']:.3f} | {t['test_tahminOFF']:.3f} | {t['test_cokme']} | "
                 f"{t['test_mf1']:.3f} | {t['val_tahminOFF']:.3f} | {t['valfs_tahminOFF']:.3f} |")
    h = ana["hukum_test"]
    L += ["",
          "## Okuma (sayılardan, ölçüte göre)",
          f"- **Ana hüküm (k≤4, EB+H04, n=20): {h}.** ρ_test = {ana['rho_test']:.3f} (p = {ana['p_test']:.2g}). Aynı iki kolun val ρ'su: "
          f"tam val {ana['rho_val']:.3f}, val_fewshot {ana['rho_valfs']:.3f}.",
          f"- Test çöküşleri (k≤4): {ana['test_cokme_n']}; vekilleri {ana['test_cokme_vekil']}; vekili > 0,68 olan {ana['vekil>0.68_n']} "
          f"koşumun {ana['vekil>0.68_test_cokme']}'ü testte çöktü (eşik gerekli görünüyor, yeterli değil).",
          f"- k=2 (n=10): ρ_test = {K[0]['rho_test']:.3f} (p = {K[0]['p_test']:.2g}); etiket {K[0]['hukum_test']}. Test çöküşleri: "
          f"{K[0]['test_cokme_n']}; vekilleri {K[0]['test_cokme_vekil']}.",
          "- Makaleye dil önerisi: " + (
              "\"Yalnız train metninden hesaplanan eğitim öncesi geometri vekili, aynı modellerin test bölmesindeki tahmin-OFF oranını da "
              "sıralıyor (açıklayıcı, post-hoc; test modelleri val modelleriyle aynı olduğundan bağımsız doğrulama değildir).\""
              if h == "DESTEK" else
              "\"Val'de bulunan geometri vekili ilişkisi testte yalnız zayıf biçimde görülüyor (açıklayıcı, post-hoc). Mekanizma testte "
              "doğrulanmış sayılmaz.\"" if h == "ZAYIF" else
              "\"Val'de bulunan geometri vekili ilişkisi testte görülmüyor. Mekanizma testte desteklenmiyor; OffE k≤4 bulgusu kısmen "
              "açıklanamayan bulgu olarak yazılır.\""),
          f"- **Önemli sınır (yorumu şişirmemek için):** Test koşumları val koşumlarıyla aynı seed'le yeniden eğitilmiş ve val'i bit-bit "
          f"üretmiş modellerdir; yani test ve val aynı modelin iki değerlendirme kümesidir. Aynı 20 koşumda tam val tahmin-OFF ile test "
          f"tahmin-OFF arasındaki ρ = {ana['rho_valtam_vs_test_tahminOFF']:.3f}. Bu nedenle testteki yüksek ρ, mekanizmanın **bağımsız bir "
          "doğrulaması değildir**. Gösterdiği şey şudur: vekilin işaret ettiği OFF-yatkınlığı val'e özgü bir örnekleme artefaktı değildir, "
          "aynı modeller ikinci bir tutulmuş kümede de aynı davranışı gösterir. Ayrıca 0,68 eşiği val çöküşlerine bakılarak post-hoc seçilmişti. "
          "Nedensellik (gövde × örnek eşleşmesi → OFF-çöküşü) ancak müdahaleli bir deneyle sınanabilir; bu deneyde yapılmadı.",
          "- Bu analiz dört kollu val ρ'sunun yerine geçmez. Kol içi satırlar (n=10) yalnız bilgi amaçlıdır."]
    (OUT / "offe_kucukk_test_vekil.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps(K, ensure_ascii=False, indent=1))
    print("vekil yeniden hesap max fark", maxfark)


if __name__ == "__main__":
    main()
