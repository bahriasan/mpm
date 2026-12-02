# Tasarımlar

Taban (teorik 9 dBi anten, MALE İHA) ve ondan fark betikleriyle türetilen varyantlar. Hepsi TWT'li MPM.
Platforma göre iki klasör (kullanıcı kararı 2026-11-30):

- `IHA/` — MALE İHA varyantları (taban platformu).
- `Ucak/` — jet uçak varyantları (gövde içi dağıtık; ortam, yatış zarfı ve platform arayüzleri jete göre).

Taban (V0) `IHA/V0_Taban_IHA.xlsx`: MALE İHA, teorik anten, 150 W. Tüm varyantlar bundan türetilir; elle düzenlenen tek tasarım dosyası budur. Karşılaştırma dosyası
`Anten_Trade.xlsx` iki platformu birlikte içerir (Ozet: MALE; Jet sayfası: J0–J3, JP1).

**RCS kabulü ve ERP hedefi (kullanıcı kararı 2026-11-30):** korunan platformun radar kesit alanı MALE İHA için
σ = 1 m², jet uçağı için σ = 2 m² alınmıştır. Değerler notional'dır; gerçek RCS gizli veridir ve bu depoda yoktur.
Gereken ERP örtme oranı sabit tutularak σ ile ölçeklenir: ERP = 28 dBW + 10·log(σ / 1 m²).

| Platform | σ | ERP hedefi (EHS-SA-002) | Kapsama alt sınırı (EHS-SA-031) | Eskort hücresi (EHS-SA-051) | Yükselteç |
|---|---|---|---|---|---|
| MALE İHA | 1 m² | ≥ 28 dBW (58 dBm) | ≥ 23 dBW | ≤ 2 m² (1 + 1) | Tek mini-TWT (120–185 W) |
| Jet uçağı | 2 m² | ≥ 31 dBW (61 dBm) | ≥ 26 dBW | ≤ 4 m² (2 + 2) | Tek konvansiyonel TWT (270–365 W) |

Yalnız tek tüplü seçenekler sunulur; güç birleştirme (çoklu tüp) kapsam dışıdır.

Gerçek antenli varyantlarda anten yönleri 30° / 150° / 210° / 330° (burun ve kuyrukta aralık 60°, yanlarda 120°); taban
K-05'teki ±45° / ±135°'de kalır. Faz dizisi şimdilik kapsam dışı.

## IHA/ — MALE İHA

**Arcadia model diyagramları:** [`IHA/Model_IHA.md`](IHA/Model_IHA.md) (tek doküman: EH sistemi OA → SA → LA → PA
ve MPM alt sistemi: bağlam, SA, durumlar, LA, PA, konfigürasyon ağacı) ve
[`IHA/Model_IHA_Varyantlar.md`](IHA/Model_IHA_Varyantlar.md) (farklar); blok şemaları [`IHA/Blok_Semalari_IHA.md`](IHA/Blok_Semalari_IHA.md) (EH sistemi, MPM, her MPM fiziksel bileşeninin iç blok şeması ve §4 devre seviyesi şemalar; PDF yatay A4); ortak kısımlar V0'dan bir kez, varyantlarda yalnız
V0'a göre farklar. `py tools/model_cizim.py IHA` ile model sayfalarından üretilir.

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

**Arcadia model diyagramları:** [`Ucak/Model_Ucak.md`](Ucak/Model_Ucak.md) (EH sistemi ve MPM, J0'dan), [`Ucak/Blok_Semalari_Ucak.md`](Ucak/Blok_Semalari_Ucak.md) (blok şemaları),
[`Ucak/Model_Ucak_Varyantlar.md`](Ucak/Model_Ucak_Varyantlar.md) (J1–J3 farkları) ve
[`Ucak/Model_Ucak_Podlar.md`](Ucak/Model_Ucak_Podlar.md) (JP1 farkları); her birinin PDF'i yanında.

| Dosya | Anten ve polarizasyon | MPM çıkışı | Ek parça |
|---|---|---|---|
| `Ucak/J0_Taban_Jet.xlsx` | Taban anten konfigürasyonu | 285 W | Tek konvansiyonel TWT |
| `Ucak/J1_QuadRidge_EgikTekPort_Jet.xlsx` | V1 anteni (±45° eğik): manevrada polarizasyon sıfıra düşebilir | 320 W | Anten portuna ≈ 227 W > 200 W (K-J1-06) |
| `Ucak/J2_QuadRidge_Dairesel_Hibrit_Jet.xlsx` | V2 anteni (dairesel, yatıştan bağımsız) | 365 W | ≥ 325 W hibrit (özel); porta ≈ 113 W |
| `Ucak/J3_QuadRidge_HV_Anahtar_Jet.xlsx` | V3 anteni (H/V seçilebilir) | 355 W | ≥ 315 W SPDT (**özel**); porta ≈ 224 W > 200 W (K-J3-06) |
| `Ucak/JP1_Pod_QuadRidge_Jet.xlsx` | **Jet pod**: burun ve kuyrukta 1'er AS-48461-07 (J1 anteni, ±45° eğik), SPDT; koni ±9°; RWR ön/arka | 270 W | Pylon 115/200 VAC 3 faz → 28 VDC güç modülü (≈ 4,4 A/faz), ram hava + fan; porta ≈ 225 W (K-JP1-07) |

**Jet (J0–J3), kullanıcı kararı 2026-11-30:** gövde içi dağıtık; anten konfigürasyonu taban / V1 / V2 / V3 ile aynı.
ERP hedefi 31 dBW (σ = 2 m²) → MPM 285–365 W, tek konvansiyonel TWT (≈ 320–410 W doyum, 28 VDC). Ortak farklar
(TBR, K-J-01…04): irtifa 0–50.000 ft, ortam −54…+71 °C, MIL-STD-810H 514.8 Kat. 12 (jet), 513.8 9 g / 13,5 g,
görev ≥ 8 saat, ±60° yatış zarfı; 'MALE'ye özgü' kapsam etiketleri 'Jet'e özgü' oldu. Platform belli değil; elektrik
arayüzü 4. nesil jet uçağı uyumlu (115/200 VAC 3 faz 400 Hz ve 28 VDC; 270 VDC yok).

**Jet pod'u (JP1), kullanıcı kararı 2026-11-30:** jete takılan pod; önde ve arkada 1'er TX anten (J1 anteni), RWR MALE
pod'daki gibi sınırlı (ön/arka ±60° sektör, yön sektör düzeyinde). Pylon beslemesi 115/200 VAC 3 faz. MPM 270 W, pod
≈ 1,4 kW ve ≈ 36,6 kg. Açık kararlar K-JP1-01…08; jet ortamı K-J-01…04.

**Jette açık noktalar (31 dBW ile):** AS-48461-07 portu 200 W CW; tek porttan beslenen J1, J3, JP1'de aşılır (seçenekler:
iki port eş fazlı besleme, üreticiden yüksek güçlü sürüm, ya da ERP ≈ 30,5 dBW). Sistem yayın gücü ≈ 1,4–1,7 kW
(1050 W limiti) ve kütle 30 kg üzeri; jet güç/kütle limitleri platformla yeniden tanımlanmalı (K-Jn-05, K-JP1-08).

**Not — CAES/Frontgrade 127RH1** (7–18 GHz, 5–8 dBi, E 30° / H 60°, WRD650, 15 oz): düşük kazancı tek tüple ulaşılamayan
MPM gücü gerektirdiği için tasarım dışıdır; yalnız `Anten_Trade.xlsx`'te bilgi sütunu.

## Ortak

Her tasarım xlsx'inin yanında `<tasarım>_Gereksinimleri.pdf` (gereksinim dokümanı; ör. `V0_Taban_IHA_Gereksinimleri.pdf`) ve `csv_<kod>/` klasörü bulunur; ikisi de betikle
üretilir. Her varyant dosyasının ilk sayfası (`Varyant`) parametreleri ve tabana göre tüm değişikliklerin günlüğünü içerir.
Arcadia model sayfaları da varyanta göre güncellenir (kullanıcı kararı 2026-11-30): V1–V3 ve J1–J3'te yalnız PA (TX anten
bileşeni, polarizasyon parçası; V3/J3'te RWR-GY polarizasyon seçimi LA'da); pod'da PA (SPDT, pod güç modülü, pod yapısı,
LRM'ler) ve LA tahsisleri; jette OA (platform, pilot/YKİ, senaryolar, OS-11 manevra), PA arayüzleri ve MPM PA
(konvansiyonel TWT). Ayrı model kolu yalnız platform ayrımında (IHA / Ucak).
Varyantlara özgü açık kararlar `Acik_Kararlar` sayfasında `K-V1-xx`, `K-V2-xx`, `K-V3-xx`, `K-P-xx`, `K-J-xx` / `K-Jn-xx` koduyla.
Lineer alanın üst noktası ve sabit güç seviyesi P1dB − 3 dB (kullanıcı kararı 2026-11-30, İşPaketi-2 ile uyumlu).

**Model yapısı (kullanıcı inceleme notları, 2026-12-01):**
- EH sistemi SA katmanı: `SA_Aktorler` (SAC-xx, sistem bağlamı) ve `SA_Fonksiyonlar` (SF-xx, OA faaliyetlerinden); LF'ler
  SF'lere bağlıdır. Fiziksel arayüzler yönlü: `PA_Arayuzler` (PI-xx).
- MPM izlenebilirliği: EHS LF → MPM fonksiyonu (MF, `MPM_Fonksiyonlar` E/F sütunları) → MLF → MLC → MPC → alt bileşen.
- MPM mantıksal bileşenleri üç paralel akışta: 1 RF sinyal yolu (MLC-01 RF Giriş Katı → MLC-02 Sürücü Yükselteç → MLC-03
  TWT Yükselteç → MLC-04 Çıkış Katı), 2 besleme ve yüksek gerilim (MLC-05 Besleme Giriş Katı → MLC-06 HV Üretimi ve Işın
  Modülasyonu), 3 kontrol, emniyet, izleme ve termal (MLC-07…11). Mantıksal arayüzler `MPM_LA_Arayuzler` (MLI-xx), yönlü.
- MPM fiziksel bileşenleri: MPC-01 SSPA Sürücü Modülü (giriş katı + sürücü), MPC-02 TWT, MPC-03 Çıkış Katı, MPC-04 EPC (tek
  bileşen; giriş/LV ve HV bölümleri ALT seviyesinde), MPC-05 Kontrol Kartı, MPC-06 MPM Yazılımı (YKK), MPC-07 Şasi ve Termal
  Yapı. Fiziksel arayüzler `MPM_PA_Arayuzler` (MPI-xx), yönlü. Eski → yeni numaralar `Rehber` sayfasında.
- Blok şemaları (2026-12-01): `ALT_Arayuzler` (SCI-xx) alt bileşenler arası yönlü bağlantılar; `Blok_Semalari_*.md` EH sistemi (LRU), MPM (bileşen) ve MPC iç blok şemalarını renkli bağlantı türleriyle çizer.
- Devre seviyesi şemalar (2026-12-02, tasarım ve tedarik aşaması): `Blok_Semalari_IHA.md` §4 — TWT, EPC, SSPA, çıkış katı,
  kontrol kartı devre şemaları, yazılım mimarisi ve şasi/termal kesit, açıklamalarıyla. Kaynaklar `tools/devre/` (SVG +
  `aciklama.md`), `py tools/devre_semalari.py` ile `IHA/Devre/*.svg` üretilir (model_cizim.py da çağırır). Değerler V0'dan
  elle aktarılmıştır (TBR); jet varyantlarında TWT tipi ve güçler farklı olduğu için yalnız İHA dokümanında.
- Terimler (`Rehber`): besleme (eski "primer güç"), elektronik kart (CCA), yazılım konfigürasyon kalemi (YKK, CSCI),
  eş-konum (co-site) bütçesi (`EsKonum_Butcesi`, eski `Kosit_Butcesi`), eş-konumlu alıcı (eski "kurban alıcı").

### Üretim

```
py tools/varyantlar.py            # V1, V2, V3, P (IHA/) ve J0–J3, JP1 (Ucak/); seçmek için: py tools/varyantlar.py V2 JP1
py tools/anten_trade.py           # Anten_Trade.xlsx
py tools/model_cizim.py           # IHA/Model_IHA*.md ve Ucak/Model_Ucak*.md (EH sistemi + MPM tek doküman, farklar)
py tools/pdf_uret.py              # tüm PDF'ler: model dokümanları + her tasarımın gereksinim dokümanı
py tools/export_csv.py Tasarimlar/IHA/V1_QuadRidge_EgikTekPort.xlsx Tasarimlar/IHA/csv_V1   # diff için CSV
```

- `tools/anten_model.py`: ortak sayısal model (anten verisi, ERP, kapsama, MPM DC); karşılaştırma ve varyantlar aynı modeli kullanır.
- `tools/model_cizim.py`: Arcadia model diyagramları (Mermaid) — platform başına ortak + varyant dokümanı.
- `tools/pdf_uret.py`: PDF'ler (yerel Edge + yerel Mermaid; içerik dışarı gönderilmez).
- `tools/varyant_ortak.py`: tabanı yükleyip fark uygulayan kitaplık (zincir kontrolü kaydetmeden önce yapılır).
- `tools/varyantlar.py`: varyant farkları (`gercek_anten`, `twt_olcekle`, pod için `pod_donusumu`, jet için `jet_donusumu`,
  `uret_j0`, `jet_mpm`, `jet_erp`).

### Çalışma kuralı

1. Varyant dosyaları elle düzenlenmez; ortak değişiklik yalnız tabanda yapılır.
2. Ardından `py tools/varyantlar.py` ve `py tools/anten_trade.py` yeniden çalıştırılır.
3. Varyanta özgü bir karar alınırsa `tools/varyantlar.py` içindeki ilgili bölüm güncellenir.
