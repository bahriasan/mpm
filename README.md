# MPM gereksinim ağacı

6–18 GHz Microwave Power Module (SSPA + mini-TWT + EPC) için Arcadia yöntemiyle hazırlanan gereksinim ağacı.
Bağlam: öz-koruma EH sistemi (self-protection ve eskort rolleri), yalnız TX yönü; MALE İHA ve jet platformları.

## İçerik

- `Tasarimlar/` — bütün tasarımlar platforma göre iki klasörde; ayrıntı `Tasarimlar/README.md`.
  - `IHA/` — MALE İHA: **V0 taban** (`V0_Taban_IHA.xlsx`, ana çalışma kitabı: OA → EHS-SA/LA/PA → MPM-SA/LA/PA → ALT,
    bütçeler, trade ve açık kararlar), V1–V3 anten varyantları, pod (P); Arcadia diyagramları `Model_IHA.md` (ortak) ve `Model_IHA_Varyantlar.md` (farklar).
  - `Ucak/` — jet: J0 (tabanın jet uyarlaması), J1–J4 (gövde içi) ve JP1/JP4 (jete takılan pod).
  - `Anten_Trade.xlsx` — iki platformun karşılaştırması.
  - Her tasarımın yanında `csv_<kod>/` klasörü: metin tabanlı sayfaların CSV kopyası; GitHub'da okumak ve `git diff`
    ile hangi gereksinimin değiştiğini görmek için. Elle düzenlenmez, betikle üretilir.
- `tools/` — varyant üretimi (`varyantlar.py`, `varyant_ortak.py`, `anten_model.py`), karşılaştırma (`anten_trade.py`), model
  diyagramları (`model_cizim.py`) ve
  CSV dışa aktarımı (`export_csv.py`).

## Çalışma düzeni

1. Ortak değişiklikleri yalnız taban `Tasarimlar/IHA/V0_Taban_IHA.xlsx` üzerinde yap.
2. `py tools/export_csv.py` (taban CSV'si), `py tools/varyantlar.py` (V1–V3, P, J0–J4, JP1, JP4) ve `py tools/anten_trade.py` çalıştır.
3. Varyant CSV'leri: `py tools/export_csv.py <xlsx> <klasör>` (ör. `Tasarimlar/IHA/V1_QuadRidge_EgikTekPort.xlsx Tasarimlar/IHA/csv_V1`).
4. Çalışma kitaplarını ve CSV klasörlerini birlikte commit'le.

Değerlerin çoğu TBR durumundadır; tehdit verisi bu depoda tutulmaz.
