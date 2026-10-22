# K5 çıkış seçimi — KULLANICI KARARI
*Kayıt: şef, 2026-10-03 23:35. Taslak `sonuclar/karar.md` (sha 935bcd4c22522947881aa5aff25bf01773cd3c816df7b8f74596c180ae04d081) DEĞİŞTİRİLMEDİ.*

- **Seçilen çıkış: A — GEÇTİ** (iyileştirme makalesi), kullanıcı kararı 2026-10-03 (günlükte kayıtlı).
- Tez cümlesi (karar.md önerisi, aynen): "SetFit'in çok dilli gövdesini Türkçe NLI-STS BERTurk gövdesiyle değiştirmek ve k-shot örneklerini k-means ile seçmek, üç Türkçe görevde k=2–32 aralığında çok dilli SetFit'i test makro-F1'de ortalama 4,3 puan (GA 2,5–6,0), BERTurk ince ayarını 9,5 puan geçer; kazanç seçime katılmayan üçüncü sette korunur, ancak dengesiz saldırgan-dil görevinde k≤4'te kaybolur."
- **Kullanıcının makalede açıkça istediği konular (bağlayıcı):** k=4'teki küçük kazanç; H06a'nın İNCELE durumu; yakın kopya analizi (oranlar + duyarlılık i/ii); tüm protokol ekleri.
- Sınırlılıklar: OffE k≤4 kazanç yok (k=2 −5.5, çöküş); TSAT seçim iyimserliği; TTC yakın kopya duyarlılığı (+2.14 → +1.63); TSAT ECE bedeli; H06a İNCELE; ablasyon yalnız val; durma eşiği < MDE; bütçe ≈0.9 sa aşımı.
