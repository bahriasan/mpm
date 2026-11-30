# MPM gereksinim ağacı

6–18 GHz Microwave Power Module (SSPA + mini-TWT + EPC) için Arcadia yöntemiyle hazırlanan gereksinim ağacı.
Bağlam: MALE İHA öz-koruma EH sistemi (self-protection ve eskort rolleri), yalnız TX yönü.

## İçerik

- `MPM_Gereksinim_Agaci.xlsx` — ana çalışma kitabı (OA → EHS-SA/LA/PA → MPM-SA/LA/PA → ALT, bütçeler, trade ve açık kararlar).
- `csv/` — metin tabanlı sayfaların CSV kopyası; `git diff` ile hangi gereksinimin değiştiği görülür.
- `tools/export_csv.py` — CSV'leri çalışma kitabından yeniden üretir.
- `Tasarimlar/` — varyantlar platforma göre iki klasörde: `IHA/` (MALE İHA: V1–V3, pod P) ve `Ucak/` (jet: J0–J4); karşılaştırma `Anten_Trade.xlsx`; ayrıntı `Tasarimlar/README.md`.
  Varyantlar tabandan `py tools/varyantlar.py` ile üretilir, karşılaştırma `py tools/anten_trade.py` ile.

## Çalışma düzeni

1. `MPM_Gereksinim_Agaci.xlsx` dosyasını güncelle.
2. `python tools/export_csv.py` çalıştır.
3. Çalışma kitabını ve `csv/` klasörünü birlikte commit'le.

Değerlerin çoğu TBR durumundadır; tehdit verisi bu depoda tutulmaz.
