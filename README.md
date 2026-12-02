# MPM gereksinim ağacı

6–18 GHz Microwave Power Module (SSPA + TWT + EPC) için Arcadia yöntemiyle hazırlanan gereksinim ağacı.
Bağlam: öz-koruma EH sistemi (self-protection ve eskort rolleri), yalnız TX yönü; MALE İHA ve jet platformları.

**Analiz varsayımı — RCS kabulü (kullanıcı kararı 2026-11-30):** MALE İHA σ = 1 m² → ERP ≥ 28 dBW (58 dBm);
jet uçağı σ = 2 m² → ERP ≥ 31 dBW (61 dBm). Notional değerler; gerçek RCS gizli veridir ve depoda yoktur. Her tasarımda
tek TWT (İHA mini-TWT, jet konvansiyonel TWT); ayrıntı `Tasarimlar/README.md`.

## İçerik

- `Tasarimlar/` — bütün tasarımlar platforma göre iki klasörde; ayrıntı `Tasarimlar/README.md`.
  - `IHA/` — MALE İHA: **V0 taban** (`V0_Taban_IHA.xlsx`, ana çalışma kitabı: OA → EHS-SA/LA/PA → MPM-SA/LA/PA → ALT,
    bütçeler, trade ve açık kararlar), V1–V3 anten varyantları, pod (P); Arcadia diyagramları `Model_IHA.md` (EH sistemi ve MPM) ve `Model_IHA_Varyantlar.md` (farklar); blok şemaları ve devre seviyesi şemalar `Blok_Semalari_IHA.md`.
  - `Ucak/` — jet: J0 (tabanın jet uyarlaması), J1–J3 (gövde içi) ve JP1 (jete takılan pod); Arcadia diyagramları
    `Model_Ucak.md` (EH sistemi ve MPM), `Model_Ucak_Varyantlar.md`, `Model_Ucak_Podlar.md`.
  - `Anten_Trade.xlsx` — iki platformun karşılaştırması.
  - Her tasarım xlsx'inin yanında **`<tasarım>_Gereksinimleri.pdf`**: indirildiğinde okunabilen gereksinim dokümanı (tasarım
    parametreleri, seviye seviye gereksinimler, açık kararlar). Model dokümanlarının da PDF'i var (`Model_IHA*.pdf`,
    `Model_Ucak*.pdf`; diyagramlar çizilmiş).
  - Her tasarımın yanında `csv_<kod>/` klasörü: metin tabanlı sayfaların CSV kopyası; GitHub'da okumak ve `git diff`
    ile hangi gereksinimin değiştiğini görmek için. Elle düzenlenmez, betikle üretilir.
- `Sonuc/` — özet sunumu `MPM_Ozet_Sunumu.pptx` ve PDF'i: bütün tasarımların genel tablosu (platform → kurulum →
  anten alt modu) ve her MPM için bir sayfalık datasheet (MPM seviyesi). `py tools/sunum_uret.py` ile üretilir.
- `tools/` — varyant üretimi (`varyantlar.py`, `varyant_ortak.py`, `anten_model.py`), karşılaştırma (`anten_trade.py`), model
  diyagramları (`model_cizim.py`) ve
  CSV dışa aktarımı (`export_csv.py`), PDF üretimi (`pdf_uret.py`), özet sunumu (`sunum_veri.py`, `sunum_uret.py`).

## Çalışma düzeni

1. Ortak değişiklikleri yalnız taban `Tasarimlar/IHA/V0_Taban_IHA.xlsx` üzerinde yap.
2. `py tools/export_csv.py` (taban CSV'si), `py tools/varyantlar.py` (V1–V3, P, J0–J3, JP1) ve `py tools/anten_trade.py` çalıştır.
3. Varyant CSV'leri: `py tools/export_csv.py <xlsx> <klasör>` (ör. `Tasarimlar/IHA/V1_QuadRidge_EgikTekPort.xlsx Tasarimlar/IHA/csv_V1`).
4. Diyagramlar ve PDF'ler: `py tools/model_cizim.py`, ardından `py tools/pdf_uret.py` (yerel Microsoft Edge ile;
   diyagramlar için bir kez Mermaid kütüphanesi indirilir, repoya konmaz:
   `curl -L -o tools/vendor/mermaid.min.js https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js`).
5. Özet sunumu: `py tools/sunum_uret.py` (python-pptx; PDF için Microsoft PowerPoint).
6. Çalışma kitaplarını, CSV klasörlerini, PDF'leri ve sunumu birlikte commit'le.

Değerlerin çoğu TBR durumundadır; tehdit verisi bu depoda tutulmaz.
