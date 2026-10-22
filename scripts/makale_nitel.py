#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
makale_nitel.py — (makale için sonradan eklendi, 2026-10-04; deney-gelistirici, makale-uret Faz 1.5 madde M5)

Nitel örnek ADAYLARI (makale nitel tablosu için; son seçim yazarın). CPU; test'e yeni tahmin üretmez — mevcut
preds_test.jsonl (EB = test_baseline_setfit_mmpnet, H04 = test_H04_setfit_emrecan_h02sec) + data/<set>/test.jsonl metni.

SEÇİM ÖLÇÜTÜ (önceden sabit; sonuçlara bakılarak değiştirilmez):
  * hücre: her set için k = 8, seed = 0 (tek, önceden seçilmiş hücre; k=8 OffE/TSAT/TTC'de kazancın başladığı ilk k).
  * grup A "EB yanlış / H04 doğru", grup B "EB doğru / H04 yanlış".
  * sıralama ölçütü: |p_H04(gerçek sınıf) − p_EB(gerçek sınıf)| büyükten küçüğe; eşitlikte id (artan). Her grup ilk 3 → 3+3/set.
  * kategori: TSAT → Z1 (URL / check-in / @USER; yoksa "Z1-dışı") + Z5 ("??" emoji kaybı);
              OffE → Z4 (uzunluk çeyreği Q1–Q4; sınırlar TAM VAL'den, hata_kirilim_kazanan.QCUT) + @USER;
              TTC → sınıf karışması "gerçek→tahmin(yanlış kol)".
  * metin: TTC ≤200 karakter; OffE ≤120 karakter + saldırgan içerik bayrağı; TSAT @kullanıcı→@USER, URL maskeli,
           ≤120 karakter + "lisans belirsiz" notu. Kırpılan metin "…" ile biter. CSV/MD yalnız kırpılmış metni içerir.
Çıktı: sonuclar/makale/nitel_ornekler.csv, sonuclar/makale/nitel_ornekler.md
Kullanım (DY kökü): PYTHONIOENCODING=utf-8 env/.venv/Scripts/python.exe scripts/makale_nitel.py
"""
import csv, re, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hata_kirilim_kazanan as HK  # noqa: E402  (kosumlar, jl, DATA, FEATS, QCUT, SETS; main çağrılmaz)

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WS = HK.WS
OUT = WS / "sonuclar" / "makale"
K_SEC, SEED_SEC, N_GRUP = 8, 0, 3
SINIR = {"offe": 120, "tsat": 120, "ttc": 200}
SET_AD = {"offe": "OffensEval-TR", "tsat": "TSATweets", "ttc": "TTC-3600"}


def maskele(t):
    t = re.sub(r"https?://\S+|www\.\S+", "URL", t)
    t = re.sub(r"@(?!USER\b)\w+", "@USER", t)
    return t


def kirp(t, n):
    t = " ".join(t.split())
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    _, TEST, den = HK.kosumlar()
    assert den["test_val_bitbit_degil"] == 0
    rows = []
    for s in ("offe", "tsat", "ttc"):
        labs = HK.SETS[s][1]
        P = {}
        for kol in ("EB", "H04"):
            d = TEST[(kol, s, K_SEC, SEED_SEC)]
            P[kol] = ({p["id"]: p for p in HK.jl(d / "preds_test.jsonl") if p["bolme"] == "test"}, d.name)
        ids = sorted(P["EB"][0]); assert ids == sorted(P["H04"][0]) and len(ids) == len(HK.DATA[s]["test"])
        for grup, kosul in [("A: EB yanlış / H04 doğru", lambda e, h, y: e != y and h == y),
                            ("B: EB doğru / H04 yanlış", lambda e, h, y: e == y and h != y)]:
            aday = []
            for i in ids:
                pe, ph = P["EB"][0][i], P["H04"][0][i]
                y = pe["y"]; assert y == ph["y"] == HK.DATA[s]["test"][i]["label"]
                if kosul(pe["tahmin"], ph["tahmin"], y):
                    aday.append((-abs(ph["olasilik"][y] - pe["olasilik"][y]), i))
            n_aday = len(aday)
            for _, i in sorted(aday)[:N_GRUP]:
                pe, ph = P["EB"][0][i], P["H04"][0][i]; y = pe["y"]
                f = HK.FEATS[s][i]; ham = HK.DATA[s]["test"][i]["text"]
                if s == "tsat":
                    z1 = [n for n, v in [("URL", f["url"]), ("check-in", f["checkin"]), ("@USER", f["user"])] if v]
                    kat = "Z1:" + ("+".join(z1) if z1 else "Z1-dışı") + ("; Z5:??" if f["emoji_kayip"] else "")
                    bayrak = "lisans belirsiz (TSATweets): yalnız kısa/maskeli alıntı, yeniden dağıtım yok"
                    metin = kirp(maskele(ham), SINIR[s])
                elif s == "offe":
                    q = int(np.searchsorted(HK.QCUT[s], f["len"], side="right")) + 1
                    kat = f"Z4:Q{q} (uzunluk {f['len']} kar.)" + ("; @USER" if f["user"] else "")
                    bayrak = ("SALDIRGAN İÇERİK (gerçek etiket OFF)" if labs[y] == "OFF"
                              else "saldırgan içerik olası — yayımlamadan önce elle gözden geçir")
                    metin = kirp(maskele(ham), SINIR[s])
                else:
                    yanlis = pe["tahmin"] if pe["tahmin"] != y else ph["tahmin"]
                    kat = f"karışma {labs[y]}→{labs[yanlis]}"
                    bayrak = "CC BY 4.0"
                    metin = kirp(ham, SINIR[s])
                rows.append(dict(set=s, k=K_SEC, seed=SEED_SEC, grup=grup, grup_aday_n=n_aday, id=i, gercek=labs[y],
                                 EB_tahmin=labs[pe["tahmin"]], EB_p_gercek=round(pe["olasilik"][y], 4),
                                 H04_tahmin=labs[ph["tahmin"]], H04_p_gercek=round(ph["olasilik"][y], 4),
                                 fark_p_gercek=round(ph["olasilik"][y] - pe["olasilik"][y], 4), kategori=kat, bayrak=bayrak,
                                 metin_kirpik=metin, EB_kosum=P["EB"][1], H04_kosum=P["H04"][1]))
    with open(OUT / "nitel_ornekler.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

    L = ["# Nitel örnek adayları — EB (SetFit-mmpnet) vs H04, test",
         "",
         "## Seçim ölçütü (betikte önceden sabit; `scripts/makale_nitel.py`, makale için sonradan eklendi, 2026-10-04)",
         f"- Hücre: her set için **k = {K_SEC}, seed = {SEED_SEC}** (önceden seçilmiş tek hücre). Mevcut `preds_test.jsonl` okundu, "
         "teste yeni tahmin üretilmedi.",
         "- Grup A: EB yanlış, H04 doğru. Grup B: EB doğru, H04 yanlış.",
         f"- Sıralama: |p_H04(gerçek) − p_EB(gerçek)| büyükten küçüğe; eşitlikte id. Her grup için ilk {N_GRUP} örnek alınır, yani set başına 3+3.",
         "- Kategori: TSAT için Z1 (URL / check-in / @USER) ve Z5 (\"??\"). OffE için Z4 (uzunluk çeyreği; sınırlar tam val'den) ve @USER. "
         "TTC için sınıf karışması.",
         "- Metin: TTC ≤200 karakter. OffE ≤120 karakter ve **saldırgan içerik bayrağı** taşır. TSAT'ta @USER/URL maskelenir, metin ≤120 "
         "karakterdir ve **lisans belirsiz** olduğu için yalnız kısa/maskeli alıntı yapılır.",
         "- Bunlar aday listesidir. Makaleye girecek örnekleri yazar seçer; seçim ölçütü makalede bu haliyle beyan edilir. Tek hücreden "
         "alınan örnekler temsil iddiası taşımaz, yalnız betimleyicidir.",
         ""]
    for s in ("offe", "tsat", "ttc"):
        L += [f"## {SET_AD[s]}", ""]
        if s == "offe":
            L += ["> **Uyarı:** Bu bölüm saldırgan/küfürlü içerik barındırabilir.", ""]
        if s == "tsat":
            L += ["> **Not:** TSATweets lisansı belirtilmemiş. Metinler maskeli ve kısa alıntıdır. Bazı tweet'ler küfür içerebilir; yayımlamadan önce gözden geçirin.", ""]
        L += ["| grup (aday n) | id | gerçek | EB tahmin (p_gerçek) | H04 tahmin (p_gerçek) | kategori | bayrak | metin |",
              "|---|---|---|---|---|---|---|---|"]
        for r in rows:
            if r["set"] == s:
                m = r["metin_kirpik"].replace("|", "\\|")
                L.append(f"| {r['grup']} ({r['grup_aday_n']}) | {r['id']} | {r['gercek']} | {r['EB_tahmin']} ({r['EB_p_gercek']:.3f}) | "
                         f"{r['H04_tahmin']} ({r['H04_p_gercek']:.3f}) | {r['kategori']} | {r['bayrak']} | {m} |")
        L.append("")
    (OUT / "nitel_ornekler.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"yazıldı {len(rows)} satır")
    for r in rows:
        print(r["set"], r["grup"][:1], r["grup_aday_n"], r["id"], r["gercek"], r["EB_tahmin"], r["H04_tahmin"], r["fark_p_gercek"], r["kategori"], "|", r["metin_kirpik"][:60])


if __name__ == "__main__":
    main()
