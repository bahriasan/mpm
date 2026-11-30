# Tasarımlar

Taban (teorik 9 dBi anten, MALE İHA) ve ondan fark betikleriyle türetilen varyantlar. Hepsi TWT'li MPM.
Platforma göre iki klasör (kullanıcı kararı 2026-11-30):

- `IHA/` — MALE İHA varyantları (taban platformu).
- `Ucak/` — jet uçak varyantları (gövde içi dağıtık; ortam, yatış zarfı ve platform arayüzleri jete göre).

Taban (V0) `IHA/V0_Taban_IHA.xlsx`: MALE İHA, teorik anten, 150 W. Tüm varyantlar bundan türetilir; elle düzenlenen tek tasarım dosyası budur. Karşılaştırma dosyası
`Anten_Trade.xlsx` iki platformu birlikte içerir (Ozet: MALE; Jet sayfası: J0–J4, JP1, JP4).

Gerçek antenli varyantlarda anten yönleri 30° / 150° / 210° / 330° (burun ve kuyrukta aralık 60°, yanlarda 120°); taban
K-05'teki ±45° / ±135°'de kalır. Faz dizisi şimdilik kapsam dışı.

## IHA/ — MALE İHA

**Arcadia model diyagramları:** [`IHA/Model_IHA.md`](IHA/Model_IHA.md) (ortak) ve [`IHA/Model_IHA_Varyantlar.md`](IHA/Model_IHA_Varyantlar.md) (farklar) — OA, LA, PA, MPM (LA/PA) ve konfigürasyon
parçaları (alt bileşenler) Mermaid olarak; ortak kısımlar V0'dan bir kez, varyantlarda yalnız V0'a göre farklar
(fark tablosu + fark diyagramları). `py tools/model_cizim.py IHA` ile model sayfalarından üretilir.

| Dosya | Anten ve polarizasyon | MPM çıkışı | Ek parça |
|---|---|---|---|
| `IHA/V0_Taban_IHA.xlsx` | **Taban (V0)**: teorik 9 dBi, 90° × 45°, polarizasyon kaybı yok | 150 W | — |
| `IHA/V1_QuadRidge_EgikTekPort.xlsx` | AS-48461-07 tek port (diğer port 50 Ω yükte), ±45° eğik montaj | 160 W | Yok — hazır parçalar |
| `IHA/V2_QuadRidge_Dairesel_Hibrit.xlsx` | Dairesel: iki port + 90° hibrit | 185 W | ≥ 250 W hibrit, **özel geliştirme** |
| `IHA/V3_QuadRidge_HV_Anahtar.xlsx` | H veya V, tehdide göre SPDT anahtarla seçilir | 120 W | Yüksek güçlü SPDT, **hazır ama sınırda** |
| `IHA/P_Pod_OnArka.xlsx` | **Pod**: burun ve kuyrukta 1'er AS-48461-07 (tek port, ±45° eğik), SPDT; algılama ve karıştırma yalnız ön/arka, RWR ikincil | 135 W | 270 VDC pylon → 28 VDC güç modülü, ram hava + fan, pod yapısı |
| `IHA/Arsiv/2026-11-29_CP_K15_calismasi.xlsx` | Dairesel polarizasyon + K-15 çalışması (taban dışı, referans) | | |

**Pod (P), kullanıcı kararı 2026-11-29:** aracı seviyesinde tek LRU, içinde LRM'ler (RWR, Jammer, MPM, SPDT, güç modülü,
soğutma). Kapsama ön/arka koni ±9° (6 GHz'te ≈ ±15°) — azimutun ≈ %11–18'i; yan tehditler karıştırılmaz. RF yolu 0,8 dB,
MPM 135 W / DC 560 W, sistem ≈ 870 W ve ≈ 34,9 kg (limit 30 kg, ≈ 4,9 kg aşım → K-P-02). Açık kararlar K-P-01…05.

## Ucak/ — jet

**Arcadia model diyagramları:** [`Ucak/Model_Ucak.md`](Ucak/Model_Ucak.md) (ortak, J0'dan),
[`Ucak/Model_Ucak_Varyantlar.md`](Ucak/Model_Ucak_Varyantlar.md) (J1–J4 farkları) ve
[`Ucak/Model_Ucak_Podlar.md`](Ucak/Model_Ucak_Podlar.md) (JP1, JP4 farkları); her birinin PDF'i yanında.

| Dosya | Anten ve polarizasyon | MPM çıkışı | Ek parça |
|---|---|---|---|
| `Ucak/J0_Taban_Jet.xlsx` | Taban anten konfigürasyonu | 150 W | — |
| `Ucak/J1_QuadRidge_EgikTekPort_Jet.xlsx` | V1 anteni (±45° eğik): manevrada polarizasyon sıfıra düşebilir | 160 W | Yok |
| `Ucak/J2_QuadRidge_Dairesel_Hibrit_Jet.xlsx` | V2 anteni (dairesel, yatıştan bağımsız) | 185 W | ≥ 250 W hibrit (özel) |
| `Ucak/J3_QuadRidge_HV_Anahtar_Jet.xlsx` | V3 anteni (H/V): ±60° yatışta 3 dB → 180 W | 180 W | ≥ 230 W SPDT (**özel**) |
| `Ucak/J4_127RH1_GenisHuzme_Jet.xlsx` | CAES/Frontgrade 127RH1 geniş hüzme (±45° eğik, 4 anten 30/150/210/330°) | 745 W | WRD650 adaptör ≥ 950 W; konvansiyonel TWT; MPM 115/200 VAC 3 faz 400 Hz (4. nesil jet uçağı uyumlu, ≈ 9,2 A/faz) |
| `Ucak/JP1_Pod_QuadRidge_Jet.xlsx` | **Jet pod**: burun ve kuyrukta 1'er AS-48461-07 (J1 anteni, ±45° eğik), SPDT; koni ±9°; RWR ön/arka | 135 W | Pylon 115/200 VAC 3 faz → 28 VDC güç modülü (4. nesil jet uçağı uyumlu, ≈ 2,6 A/faz), ram hava + fan |
| `Ucak/JP4_Pod_127RH1_Jet.xlsx` | **Jet pod**: burun ve kuyrukta 1'er 127RH1 (J4 anteni, ±45° eğik); koni ±24°; RWR ön/arka | 635 W | Konvansiyonel TWT, MPM 115/200 VAC 3 fazdan doğrudan; pod ≈ 2,9 kW (≈ 8,7 A/faz), ≈ 39 kg |

**Jet (J0–J4), kullanıcı kararı 2026-11-30:** gövde içi dağıtık; J0–J3 anten konfigürasyonu taban / V1 / V2 / V3 ile aynı,
J4 jet için saklanan 127RH1. Ortak farklar (TBR, K-J-01…04): irtifa 0–50.000 ft, ortam −54…+71 °C, MIL-STD-810H 514.8
Kat. 12 (jet), 513.8 9 g / 13,5 g, görev ≥ 8 saat, ±60° yatış zarfı; 'MALE'ye özgü' kapsam etiketleri 'Jet'e özgü' oldu.
Platform belli değil; elektrik arayüzü 4. nesil jet uçağı uyumlu (115/200 VAC 3 faz 400 Hz ve 28 VDC; 270 VDC yok).

**Jet pod'ları (JP1, JP4), kullanıcı kararı 2026-11-30:** jete takılan pod; önde ve arkada 1'er TX anten, RWR MALE pod'daki
gibi sınırlı (ön/arka ±60° sektör, yön sektör düzeyinde). JP1 = J1 anteni (AS-48461-07), JP4 = J4 anteni (127RH1). Pylon
beslemesi 4. nesil jet uçağı uyumlu 115/200 VAC 3 faz (MALE pod'daki 270 VDC yerine). Açık kararlar K-JP1-01…06, K-JP4-01…09; jet ortamı K-J-01…04.

**Not — CAES/Frontgrade 127RH1** (7–18 GHz, 5–8 dBi, E 30° / H 60°, WRD650, 15 oz): MALE'de ≈ 745 W MPM gerektirdiği için
tasarım dışı bırakıldı; jette J4 varyantı oldu. Güç taşıma ve frekansa göre kazanç yayımlanmamış.

## Ortak

Her tasarım xlsx'inin yanında aynı adlı PDF (gereksinim dokümanı) ve `csv_<kod>/` klasörü bulunur; ikisi de betikle
üretilir. Her varyant dosyasının ilk sayfası (`Varyant`) parametreleri ve tabana göre tüm değişikliklerin günlüğünü içerir.
Arcadia model sayfaları da varyanta göre güncellenir (kullanıcı kararı 2026-11-30): V1–V3 ve J1–J4'te yalnız PA (TX anten
bileşeni, polarizasyon parçası; V3/J3'te RWR-GY polarizasyon seçimi LA'da); pod'da PA (SPDT, pod güç modülü, pod yapısı,
LRM'ler) ve LA tahsisleri; jette OA (platform, pilot/YKİ, senaryolar, OS-11 manevra), PA arayüzleri ve J4'te MPM PA
(konvansiyonel TWT, 3 faz PFC'li EPC girişi, SC-LV-07). Ayrı model kolu yalnız platform ayrımında (IHA / Ucak).
Varyantlara özgü açık kararlar `Acik_Kararlar` sayfasında `K-V1-xx`, `K-V2-xx`, `K-V3-xx`, `K-P-xx`, `K-J-xx` / `K-Jn-xx` koduyla.
Lineer alanın üst noktası ve sabit güç seviyesi P1dB − 3 dB (kullanıcı kararı 2026-11-30, İşPaketi-2 ile uyumlu).

### Üretim

```
py tools/varyantlar.py            # V1, V2, V3, P (IHA/) ve J0–J4, JP1, JP4 (Ucak/); seçmek için: py tools/varyantlar.py V2 JP4
py tools/anten_trade.py           # Anten_Trade.xlsx
py tools/model_cizim.py           # IHA/Model_IHA*.md ve Ucak/Model_Ucak*.md (Arcadia diyagramları)
py tools/pdf_uret.py              # tüm PDF'ler: model dokümanları + her tasarımın gereksinim dokümanı
py tools/export_csv.py Tasarimlar/IHA/V1_QuadRidge_EgikTekPort.xlsx Tasarimlar/IHA/csv_V1   # diff için CSV
```

- `tools/anten_model.py`: ortak sayısal model (anten verisi, ERP, kapsama, MPM DC); karşılaştırma ve varyantlar aynı modeli kullanır.
- `tools/model_cizim.py`: Arcadia model diyagramları (Mermaid) — platform başına ortak + varyant dokümanı.
- `tools/pdf_uret.py`: PDF'ler (yerel Edge + yerel Mermaid; içerik dışarı gönderilmez).
- `tools/varyant_ortak.py`: tabanı yükleyip fark uygulayan kitaplık (zincir kontrolü kaydetmeden önce yapılır).
- `tools/varyantlar.py`: varyant farkları (`gercek_anten`, `twt_olcekle`, pod için `pod_donusumu`, jet için `jet_donusumu`,
  `uret_j0`, `j4_ek`).

### Çalışma kuralı

1. Varyant dosyaları elle düzenlenmez; ortak değişiklik yalnız tabanda yapılır.
2. Ardından `py tools/varyantlar.py` ve `py tools/anten_trade.py` yeniden çalıştırılır.
3. Varyanta özgü bir karar alınırsa `tools/varyantlar.py` içindeki ilgili bölüm güncellenir.
