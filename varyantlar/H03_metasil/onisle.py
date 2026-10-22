# -*- coding: utf-8 -*-
"""
H03 — platform meta-belirteci silme (kart: hipotezler/H03.md "Değişen tek şey"). Saf, deterministik, etiketsiz.

Kurallar (kart sırası; uygulama sırası check-in → URL → @USER, çünkü check-in parantezi @USER içerebilir:
"(@ <konum> w/ @USER)"):
  (iii-a) Foursquare/Swarm parantezli konum eki  : regex  \(@ [^)]*\)          (TSAT train'de 464 satır)
  (iii-b) "I'm at" / "I’m at" öneki              : regex  ^\s*I['’]m at\b    (metnin başında; veride 0 örnek)
  (i)     URL yer tutucusu                       : regex  \bURL\b
  (ii)    @USER yer tutucusu                     : regex  @USER\b
Silme olduysa boşluklar sadeleştirilir (\s+ → " ", baş/son kırpılır); hiç belirteç yoksa metin bit-bit aynı kalır
(yorum: kartın "silinir, boşluklar sadeleştirilir"i silme artığının temizliği olarak okundu). Silme sonrası metin boş kalırsa ÖZGÜN metin
kullanılır (sayılır). Başka hiçbir şey (diğer @mention'lar, noktalama, emoji yer tutucusu "??") değişmez.
"""
import re

RE_CHECKIN = re.compile(r"\(@ [^)]*\)")
RE_IMAT = re.compile(r"^\s*I['’]m at\b")
RE_URL = re.compile(r"\bURL\b")
RE_USER = re.compile(r"@USER\b")
RE_BOSLUK = re.compile(r"\s+")
TURLER = ("checkin", "imat", "url", "user")


def metasil(metin: str):
    """→ (yeni_metin, sayac{checkin,imat,url,user}, bos_kaldi: bool)"""
    s = {}
    t, s["checkin"] = RE_CHECKIN.subn(" ", metin)
    t, s["imat"] = RE_IMAT.subn(" ", t)
    t, s["url"] = RE_URL.subn(" ", t)
    t, s["user"] = RE_USER.subn(" ", t)
    if not any(s.values()):   # meta-belirteç yok → metin HİÇ değişmez (boşluk sadeleştirme yalnız silme artığı içindir)
        return metin, s, False
    t = RE_BOSLUK.sub(" ", t).strip()
    if not t:   # boş kaldı → özgün metin; hiçbir belirteç fiilen silinmedi
        return metin, {kk: 0 for kk in TURLER}, True
    return t, s, False
