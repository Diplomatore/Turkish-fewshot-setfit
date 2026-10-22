#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
H06b — k-means temsilci kuralı: küme merkezine en yakın → küme içinden tekdüze rastgele (kart: hipotezler/H06b.md). CPU; GPU'ya DOKUNMAZ.

Tanım (karttan birebir):
  kümeler AYNI: havuz create_samples(df_train, 10·k, seed) (H02 sec.havuzlar), aynı mmpnet@4328cf26 ön-eğitimli gömme önbelleği
  (varyantlar/H02_kmeans/cache/, SALT-OKUNUR; H02 sec.cache_oku), aynı KMeans(n_clusters=k, n_init=10, random_state=seed),
  sınıf başına. Değişen yalnız temsilci kuralı:
    --kural merkez            : küme merkezine en yakın gerçek üye (H02'nin kuralı; H02 sec.kmeans_sec ile aynı hesap) → kontrol
    --kural kume_ici_rastgele : RNG numpy.random.default_rng([seed, k, sinif_indeksi]); kümeler küme indeksi sırasıyla (0..k−1);
                                her kümede üyeler id'ye göre sıralanır ve rng.choice ile bir üye seçilir (tek üyeli küme → o üye).
  Seçim yalnız train metni + sınıf etiketiyle; val/test okunmaz. H02 dosyaları DEĞİŞTİRİLMEZ (`sec` yalnız içe aktarılır).
Uygulama yorumları (kartın açık bırakdığı noktalar; README'de de yazılı):
  - sinif_indeksi = sınıfın ETİKET değeri int(c) (OffE 0/1, TSAT 0/1/2), df.label.unique() sırasındaki konumu DEĞİL.
  - "id'ye göre sıralama" = id dizgesinin sözlük sırası (Python sorted).
  - Tek üyeli kümede rng.choice çağrılmaz (doğrudan o üye). numpy'de 1 elemanlı choice RNG durumunu ilerletmez (denetlendi: dogrula).
  - Boş küme (beklenen 0): H02 kuralıyla aynı — havuz sırasıyla seçilmemiş ilk örnekle doldurulur, `bos_kume_doldurma`'ya yazılır.
  - Seçilen id'lerin sınıf içi sırası havuz sırası (H02 ile aynı).
  - KMeans her (set,k,seed,sınıf) için TEK kez fit edilir; iki kural aynı `km` nesnesinden okunur → küme atamaları özdeş.

Alt komutlar (WS kökü, deney venv'i):
  python varyantlar/H06b_kmeans_kumerast/sec_kumerast.py sec --kural kume_ici_rastgele          # kshot/ + kshot/_ozet.json
  python varyantlar/H06b_kmeans_kumerast/sec_kumerast.py sec --kural merkez --cikti <geçici_dizin>  # H02 yeniden üretimi (dosya)
  python varyantlar/H06b_kmeans_kumerast/sec_kumerast.py dogrula                                 # mekanik ön-koşul 1–3 (dosya yazmaz)
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
sys.path.insert(0, str(WS / "varyantlar" / "H02_kmeans"))
import sec as h02sec  # noqa: E402  (HF ortamı + havuzlar + cache_oku + kmeans_sec — H02'nin birebir kodu; salt-okunur)

KSHOT = HERE / "kshot"
KURALLAR = ("merkez", "kume_ici_rastgele")


def kume_sec(X, k, seed, kural, ids, sinif):
    """X: (n,d) L2-normalize (havuz sırası), ids: aynı sıradaki id'ler.
    → (seçilen satır indeksleri [havuz sırasıyla], boş küme doldurma, inertia, kümeler [küme j → üye indeksleri])."""
    import numpy as np
    from sklearn.cluster import KMeans
    km = KMeans(n_clusters=k, n_init=10, random_state=seed).fit(X)          # H02 sec.kmeans_sec ile aynı çağrı
    rng = np.random.default_rng([seed, k, int(sinif)]) if kural == "kume_ici_rastgele" else None
    sec, doldur, kumeler = [], 0, []
    for j in range(k):
        uye = np.where(km.labels_ == j)[0]
        kumeler.append([int(i) for i in uye])
        if len(uye) == 0:
            doldur += 1
            continue
        if kural == "merkez":
            d = ((X[uye] - km.cluster_centers_[j]) ** 2).sum(1)
            sec.append(int(uye[np.argmin(d)]))                                # H02: eşitlikte ilk (havuz sırası)
        else:
            sirali = sorted((int(i) for i in uye), key=lambda i: ids[i])       # üyeler id'ye göre
            sec.append(sirali[0] if len(sirali) == 1 else int(rng.choice(sirali)))
    if doldur:
        for i in range(len(X)):
            if len(sec) == k:
                break
            if i not in sec:
                sec.append(i)
    return sorted(sec), doldur, float(km.inertia_), kumeler


def secimler(kural, set_adi):
    """(k, seed) → kayıt sözlüğü (dosya içeriği). Dosya yazmaz."""
    import numpy as np
    df, H = h02sec.havuzlar(set_adi)
    E = h02sec.cache_oku(set_adi)
    etiket = dict(zip(df["id"], df["label"]))
    siniflar = list(df["label"].unique())
    out = {}
    for seed in h02sec.SEEDLER:
        for k in h02sec.KLAR:
            hv = H[(k, seed)]
            ids_sinif, kume_uyeleri, inert, dold, uye_ok = {}, {}, {}, 0, True
            for c in siniflar:
                pid = list(hv[hv.label == c]["id"])
                eksik = [i for i in pid if i not in E]
                if eksik:
                    raise SystemExit(f"HATA: {set_adi} {len(eksik)} havuz id'sinin H02 gömmesi yok")
                X = np.stack([E[i] for i in pid]).astype(np.float64)
                secr, d_, inr, kum = kume_sec(X, k, seed, kural, pid, int(c))
                ids_sinif[str(int(c))] = [pid[i] for i in secr]
                kume_uyeleri[str(int(c))] = [[pid[i] for i in uy] for uy in kum]
                # her seçilen id kendi kümesinin üyesi; kümeler sınıfın havuzunu ayrık biçimde örter; küme başına tam bir seçim
                atama = {pid[i]: j for j, uy in enumerate(kum) for i in uy}
                uye_ok &= (sorted(atama) == sorted(pid) and sum(len(u) for u in kum) == len(pid)
                           and (d_ > 0 or sorted(atama[i] for i in ids_sinif[str(int(c))]) == list(range(k))))
                inert[str(int(c))] = round(inr, 8)
                dold += d_
            ids = [i for c in siniflar for i in ids_sinif[str(int(c))]]
            eb = [i for c in siniflar for i in list(hv[hv.label == c]["id"])[:k]]
            h02 = json.loads((h02sec.KSHOT / f"{set_adi}_k{k}_s{seed}.json").read_text(encoding="utf-8"))
            assert len(ids) == len(set(ids)) == k * len(siniflar)
            assert all(etiket[i] == int(c) for c in siniflar for i in ids_sinif[str(int(c))])
            assert set(ids) <= set(hv["id"]) and set(ids) <= set(df["id"])
            out[(k, seed)] = {
                "set": set_adi, "k": k, "seed": seed,
                "yontem": "kmeans_merkez_en_yakin_uye" if kural == "merkez" else "kmeans_kume_ici_rastgele_uye",
                "secim_kural": kural,
                "rng": None if kural == "merkez" else "numpy.random.default_rng([seed, k, int(sinif_etiketi)]); küme 0..k-1; üyeler id sırasıyla; rng.choice",
                "havuz": f"create_samples(df_train, {h02sec.HAVUZ_CARPAN}*k, seed)", "havuz_boyutu_sinif": h02sec.HAVUZ_CARPAN * k,
                "gomme": {"govde": h02sec.GOVDE, "sha": h02sec.GOVDE_SHA, "max_seq_length": h02sec.MAX_LEN, "pooling": "mean",
                          "l2_normalize": True, "cihaz": "cpu", "onbellek": "varyantlar/H02_kmeans/cache (salt-okunur)"},
                "kmeans": {"n_clusters": k, "n_init": 10, "random_state": seed},
                "sinif_sirasi": [int(c) for c in siniflar], "ids_sinif": ids_sinif, "ids": ids,
                "kume_uyeleri": kume_uyeleri, "kume_uyesi": int(uye_ok),
                "ebeveyn_ids": eb, "ayni_ebeveyn": ids == eb, "ebeveynden_farkli_id": len(set(ids) - set(eb)),
                "h02_ids": h02["ids"], "ayni_H02": ids == h02["ids"], "ortak_H02": len(set(ids) & set(h02["ids"])),
                "bos_kume_doldurma": dold, "inertia_sinif": inert}
    return out, df


def cmd_sec(a):
    import numpy as np
    hedef = Path(a.cikti) if a.cikti else KSHOT
    if a.kural == "merkez" and hedef.resolve() == KSHOT.resolve():
        raise SystemExit("HATA: merkez kuralı (H02 yeniden üretimi) varyantın kshot/ dizinine yazılmaz; --cikti <geçici_dizin>")
    hedef.mkdir(parents=True, exist_ok=True)
    ozet = []
    for set_adi, kisa in h02sec.SETLER.items():
        S, df = secimler(a.kural, set_adi)
        metin = dict(zip(df["id"], df["text"]))
        etiket = dict(zip(df["id"], df["label"]))
        for (k, seed), kayit in S.items():
            p = hedef / f"{set_adi}_k{k}_s{seed}.json"
            p.write_text(json.dumps(kayit, ensure_ascii=False, indent=1), encoding="utf-8")
            ids = kayit["ids"]
            pos = [i for i in ids if etiket[i] == 2] if kisa == "tsat" else []
            url = lambda L: round(sum(bool(re.search(r"\bURL\b", metin[i])) for i in L) / len(L), 3) if L else None  # noqa: E731
            cin = lambda L: round(sum(bool(re.search(r"\(@ |I['’]m at", metin[i])) for i in L) / len(L), 3) if L else None  # noqa: E731
            off = [len(metin[i]) for i in ids if etiket[i] == 1] if kisa == "offe" else []
            ozet.append({"set": kisa, "k": k, "seed": seed, "n": len(ids), "kural": a.kural, "kume_uyesi": kayit["kume_uyesi"],
                         "ayni_H02": kayit["ayni_H02"], "ortak_H02": kayit["ortak_H02"], "bos_kume": kayit["bos_kume_doldurma"],
                         "ort_uzunluk_sec": round(float(np.mean([len(metin[i]) for i in ids])), 2),
                         "ort_uzunluk_OFF": round(float(np.mean(off)), 2) if off else None,
                         "pos_url_sec": url(pos), "pos_checkin_sec": cin(pos),
                         "dosya": p.name, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()})
    (hedef / "_ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[sec] kural={a.kural}: {len(ozet)} dosya → {hedef}; H02 ile birebir aynı {sum(r['ayni_H02'] for r in ozet)}; "
          f"kume_uyesi=1 {sum(r['kume_uyesi'] for r in ozet)}/{len(ozet)}; boş küme {sum(r['bos_kume'] for r in ozet)}")
    return 0


def cmd_dogrula(a):
    """Mekanik ön-koşul (kart): (1) merkez = H02'nin 50 dosyası (ids_sinif + ids, 50/50) ve H02 sec.kmeans_sec ile aynı;
    (2) rastgele: kume_uyesi=1, havuzda/train'de, sınıf başına tam k, yinelenen yok (secimler içinde assert);
    (3) en az bir k≥4 hücresinde rastgele seçim H02'den farklı. Ek: diskteki kshot/ dosyaları yeniden hesapla birebir."""
    import numpy as np
    R = {"merkez_H02_birebir": 0, "merkez_kmeans_sec_birebir": 0, "rastgele_kume_uyesi": 0, "rastgele_farkli_k_ge4": 0,
         "disk_kshot_birebir": 0, "n": 0, "uyusmayan": []}
    # numpy: 1 elemanlı choice RNG durumunu ilerletiyor mu (yorum notu için)
    g1, g2 = np.random.default_rng([0, 2, 1]), np.random.default_rng([0, 2, 1])
    g1.choice([7])
    R["np_tek_eleman_choice_durum_ilerletmez"] = bool(g1.integers(0, 10**9) == g2.integers(0, 10**9))
    for set_adi in h02sec.SETLER:
        M, df = secimler("merkez", set_adi)
        Q, _ = secimler("kume_ici_rastgele", set_adi)
        _, H = h02sec.havuzlar(set_adi)
        E = h02sec.cache_oku(set_adi)
        for (k, seed), m in M.items():
            R["n"] += 1
            h02 = json.loads((h02sec.KSHOT / f"{set_adi}_k{k}_s{seed}.json").read_text(encoding="utf-8"))
            ok1 = m["ids_sinif"] == h02["ids_sinif"] and m["ids"] == h02["ids"]
            hv = H[(k, seed)]
            ks = []
            for c in m["sinif_sirasi"]:
                pid = list(hv[hv.label == c]["id"])
                s_, _, _ = h02sec.kmeans_sec(np.stack([E[i] for i in pid]).astype(np.float64), k, seed)
                ks += [pid[i] for i in s_]
            ok2 = ks == m["ids"]
            q = Q[(k, seed)]
            # küme atamaları özdeş: iki kuralın küme üyelikleri aynı
            ok_kume = q["kume_uyeleri"] == m["kume_uyeleri"]
            R["merkez_H02_birebir"] += int(ok1)
            R["merkez_kmeans_sec_birebir"] += int(ok2 and ok_kume)
            R["rastgele_kume_uyesi"] += int(q["kume_uyesi"] == 1)
            R["rastgele_farkli_k_ge4"] += int(k >= 4 and not q["ayni_H02"])
            p = KSHOT / f"{set_adi}_k{k}_s{seed}.json"
            if p.exists():
                R["disk_kshot_birebir"] += int(json.loads(p.read_text(encoding="utf-8")) == q)
            if not (ok1 and ok2 and ok_kume and q["kume_uyesi"] == 1):
                R["uyusmayan"].append(f"{set_adi}_k{k}_s{seed}")
    ok = (R["merkez_H02_birebir"] == R["merkez_kmeans_sec_birebir"] == R["rastgele_kume_uyesi"] == R["n"] == 50
          and R["rastgele_farkli_k_ge4"] >= 1)
    print(json.dumps(R, ensure_ascii=False, indent=1))
    print("DOGRULA:", "GEÇTİ" if ok else "BAŞARISIZ")
    return 0 if ok else 1


def main():
    import torch
    torch.cuda.is_available = lambda: False      # GPU KORUMASI (model yüklenmez; yine de sürücüye gidilmesin)
    torch.cuda.device_count = lambda: 0
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("sec")
    s.add_argument("--kural", choices=KURALLAR, required=True)
    s.add_argument("--cikti", default=None)
    sp.add_parser("dogrula")
    a = p.parse_args()
    return cmd_sec(a) if a.cmd == "sec" else cmd_dogrula(a)


if __name__ == "__main__":
    sys.exit(main())
