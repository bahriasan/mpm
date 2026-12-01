# Arcadia modeli — Jet uçağı: EH sistemi (OA → SA → LA → PA)

Bu doküman `tools/model_cizim.py Ucak` ile çalışma kitaplarının model sayfalarından üretilir; elle düzenlenmez. Diyagramlar GitHub'da doğrudan görüntülenir (Mermaid).

**Yapı:** ortak model tabandan (`J0_Taban_Jet.xlsx`) bir kez çizilir. MPM alt sistemi: [Model_Ucak_MPM.md](Model_Ucak_MPM.md). Varyantlar (J1, J2, J3, JP1) için yalnız tabana göre değişen model elemanları ayrı dokümanda gösterilir. Arcadia zinciri: OA → SA → LA → PA → (MPM = PC-03) → MPM SA → MPM LA → MPM PA → alt bileşenler.

## 0. Ortak ve varyanta özgü kısımlar

| Model sayfası | J1 | J2 | J3 | JP1 |
|---|---|---|---|---|
| OA_Varliklar | ortak | ortak | ortak | OE-01 |
| OA_Kabiliyetler | ortak | ortak | ortak | ortak |
| OA_Faaliyetler | ortak | ortak | ortak | OA-01 |
| OA_Senaryolar | ortak | ortak | ortak | ortak |
| OA_Modlar | ortak | ortak | ortak | ortak |
| SA_Aktorler | ortak | ortak | ortak | ortak |
| SA_Fonksiyonlar | ortak | ortak | ortak | ortak |
| LA_Fonksiyonlar | LF-05 | LF-05 | LF-02, LF-05 | LF-05, LF-09, LF-10, LF-14 |
| LA_Bilesenler | ortak | ortak | ortak | LC-04, LC-07, LC-08 |
| PA_Bilesenler | PC-05, PC-06 | PC-05, PC-06 | PC-05, PC-06 | 10 eleman |
| PA_Arayuzler | ortak | ortak | PI-25 | 6 eleman |
| MPM_Aktorler | ACT-02, ACT-03, ACT-04 | ACT-02, ACT-03, ACT-04 | ACT-02, ACT-03, ACT-04 | ACT-02, ACT-03, ACT-04, ACT-08 |
| MPM_Fonksiyonlar | ortak | ortak | ortak | ortak |
| MPM_Modlar | ortak | ortak | ortak | ortak |
| MPM_LA_Fonksiyonlar | ortak | ortak | ortak | ortak |
| MPM_LA_Bilesenler | ortak | ortak | ortak | ortak |
| MPM_LA_Arayuzler | MLI-04, MLI-05, MLI-19 | MLI-04, MLI-05, MLI-19 | MLI-04, MLI-05, MLI-19 | MLI-04, MLI-05, MLI-19 |
| MPM_PA_Bilesenler | MPC-02 | MPC-02 | MPC-02 | MPC-02 |
| MPM_PA_Arayuzler | ortak | ortak | ortak | ortak |
| ALT_Bilesenler | SC-ANT-01, SC-ANT-02, SC-ANT-03 | SC-ANT-01, SC-ANT-02, SC-ANT-03 | SC-ANT-01, SC-ANT-02, SC-ANT-03, SC-ANT-04 | SC-ANT-01, SC-ANT-02, SC-ANT-03, SC-ANT-04 |

*'ortak': tabanla aynı. Değerler (güç, ısı, kütle) bu tabloda değil, varyant dosyasında.*

## 1. Operasyonel analiz (OA)

#### 1.1 Operasyonel varlıklar ve kabiliyetler

```mermaid
flowchart LR
  subgraph sg_oe["Operasyonel varlıklar"]
    direction TB
    n_OE_01["<b>OE-01</b><br/>Kendi uçağımız (jet)"]
    n_OE_02["<b>OE-02</b><br/>Pilot / görev bilgisayarı<br/>(insansız jette YKİ /<br/>operatör)"]
    n_OE_03["<b>OE-03</b><br/>Tehdit radarları"]
    n_OE_04["<b>OE-04</b><br/>Dost unsurlar / Hava sahası<br/>kontrolü"]
    n_OE_05["<b>OE-05</b><br/>Bakım personeli"]
    n_OE_06["<b>OE-06</b><br/>Elektromanyetik ortam"]
    n_OE_07["<b>OE-07</b><br/>Korunan uçak paketi"]
  end
  subgraph sg_oc["Operasyonel kabiliyetler"]
    direction TB
    n_OC_01["<b>OC-01</b><br/>Radar güdümlü tehdit ortamında<br/>hayatta kalmak"]
    n_OC_02["<b>OC-02</b><br/>Kendi sensörlerini, veri bağını ve<br/>GNSS'i bozmadan karıştırma yapmak"]
    n_OC_03["<b>OC-03</b><br/>Pilot / operatör kontrolünde ve<br/>yetkili emisyon yapmak (EMCON)"]
    n_OC_04["<b>OC-04</b><br/>Görev hazırlığını ve sürekliliğini<br/>sağlamak (BIT, bakım, görev verisi<br/>güncelleme)"]
    n_OC_05["<b>OC-05</b><br/>Eşlik edilen uçak paketini radar<br/>takibinden korumak (eskort)"]
  end
  n_OE_01 --- n_OC_01
  n_OE_03 --- n_OC_01
  n_OE_01 --- n_OC_02
  n_OE_06 --- n_OC_02
  n_OE_01 --- n_OC_03
  n_OE_02 --- n_OC_03
  n_OE_04 --- n_OC_03
  n_OE_02 --- n_OC_04
  n_OE_05 --- n_OC_04
  n_OE_01 --- n_OC_05
  n_OE_03 --- n_OC_05
  n_OE_07 --- n_OC_05
```

#### 1.2 Operasyonel faaliyetler (görev akışı)

```mermaid
flowchart TB
  n_OA_01["<b>OA-01</b><br/>Tehdidi algıla<br/><i>sıra 1 · OC-01</i>"]
  n_OA_02["<b>OA-02</b><br/>Tehdidi tanımla ve<br/>önceliklendir<br/><i>sıra 2 · OC-01</i>"]
  n_OA_03["<b>OA-03</b><br/>Karşı tedbire karar ver<br/><i>sıra 3 · OC-01, OC-03</i>"]
  n_OA_04["<b>OA-04</b><br/>Tehdide yönelik karıştırma<br/>ışıması yap<br/><i>sıra 4 · OC-01, OC-02</i>"]
  n_OA_05["<b>OA-05</b><br/>Karıştırma etkinliğini izle<br/><i>sıra 5 · OC-01</i>"]
  n_OA_06["<b>OA-06</b><br/>Işımayı sonlandır<br/><i>sıra 6 · OC-03</i>"]
  n_OA_07["<b>OA-07</b><br/>Uçuş öncesi kontrol ve bakım<br/>yap<br/><i>sıra 0 · OC-04</i>"]
  n_OA_08["<b>OA-08</b><br/>Korunan platformla aynı<br/>çözünürlük hücresinde konum<br/>tut<br/><i>sıra E1 · OC-05</i>"]
  n_OA_09["<b>OA-09</b><br/>Paketle tehdit ve durum<br/>bilgisi paylaş<br/><i>sıra E2 · OC-05</i>"]
  n_OA_10["<b>OA-10</b><br/>Karıştırma gücünü tekniğe göre<br/>ayarla (adaptif kazanç / sabit<br/>güç / en yüksek güç)<br/><i>sıra 4a · OC-01, OC-05</i>"]
  n_OA_07 --> n_OA_01
  n_OA_01 --> n_OA_02
  n_OA_02 --> n_OA_03
  n_OA_03 --> n_OA_04
  n_OA_04 --> n_OA_10
  n_OA_10 --> n_OA_05
  n_OA_05 --> n_OA_06
  subgraph sg_esk["Eskort rolü"]
    n_OA_08
    n_OA_09
  end
  n_OA_08 --> n_OA_09
  n_OA_09 -.->|"paket bilgisi"| n_OA_03
```

#### 1.3 Operasyonel modlar

```mermaid
stateDiagram-v2
  state "MD-01 Kapalı" as n_MD_01
  state "MD-02 Isınma" as n_MD_02
  state "MD-03 Hazır bekleme (sıcak)" as n_MD_03
  state "MD-04 Işıma" as n_MD_04
  state "MD-05 Bozulmuş" as n_MD_05
  state "MD-06 Bakım / BIT" as n_MD_06
  state "MD-07 Görev rolü: Self-protection / Eskort" as n_MD_07
  state "MD-08 Gözetleme (soğuk bekleme)" as n_MD_08
  [*] --> n_MD_01
  n_MD_01 --> n_MD_02 : Güç verilmesi
  n_MD_02 --> n_MD_08 : Isınma süresi dolar
  n_MD_03 --> n_MD_04 : TX komutu
  n_MD_03 --> n_MD_08 : tehditsiz bölge / komut
  n_MD_04 --> n_MD_03 : Kes/EMCON komutu
  n_MD_04 --> n_MD_05 : arıza
  n_MD_05 --> n_MD_03 : Arıza giderildi
  n_MD_05 --> n_MD_01 : kritik arıza
  n_MD_08 --> n_MD_03 : Görev verisi, pilot / YKİ komutu veya RWR tehdit algılaması
  note right of n_MD_06 : Bakım komutu (yerde)
  note right of n_MD_07 : pilot / YKİ komutu veya görev planı, ≤ 1 s (TBR)
```

## 2. Sistem analizi (SA) — EH sistemi

#### 2.1 Sistem bağlamı (dış aktörler)

EH sistemi kara kutu olarak; okların yönü PA arayüzlerinden (PA_Arayuzler) gelir. Kesik bağ: dolaylı değişim.

```mermaid
flowchart LR
  EH(("<b>EH sistemi</b>"))
  n_SAC_01["<b>SAC-01</b><br/>Pilot / görev bilgisayarı<br/><i>OE-02</i>"]
  n_SAC_01 <-->|"Veri"| EH
  n_SAC_02["<b>SAC-02</b><br/>Platform<br/><i>OE-01</i>"]
  n_SAC_02 -->|"Ayrık"| EH
  n_SAC_03["<b>SAC-03</b><br/>Platform elektrik sistemi<br/><i>OE-01</i>"]
  n_SAC_03 -->|"Güç"| EH
  n_SAC_04["<b>SAC-04</b><br/>Platform yapısı ve soğutma<br/><i>OE-01</i>"]
  EH -->|"Termal / mekanik"| n_SAC_04
  n_SAC_05["<b>SAC-05</b><br/>Tehdit radarları<br/><i>OE-03</i>"]
  n_SAC_05 <-->|"RF (serbest uzay)"| EH
  n_SAC_06["<b>SAC-06</b><br/>Eş-konumlu alıcılar<br/><i>OE-06</i>"]
  EH -->|"EM"| n_SAC_06
  n_SAC_07["<b>SAC-07</b><br/>Bakım personeli / yer<br/>destek ekipmanı<br/><i>OE-05</i>"]
  n_SAC_07 <-->|"Veri / fiziksel"| EH
  n_SAC_08["<b>SAC-08</b><br/>Korunan uçak paketi<br/><i>OE-07</i>"]
  n_SAC_08 -.-|"Veri (dolaylı)"| EH
  n_SAC_09["<b>SAC-09</b><br/>Dost unsurlar / hava<br/>sahası kontrolü<br/><i>OE-04</i>"]
  n_SAC_09 -.-|"Dolaylı"| EH
```

#### 2.2 OA faaliyetleri → sistem fonksiyonları (SF)

```mermaid
flowchart LR
  subgraph sg_oa["OA faaliyetleri"]
    direction TB
    n_OA_01["<b>OA-01</b><br/>Tehdidi algıla"]
    n_OA_02["<b>OA-02</b><br/>Tehdidi tanımla ve<br/>önceliklendir"]
    n_OA_03["<b>OA-03</b><br/>Karşı tedbire karar ver"]
    n_OA_04["<b>OA-04</b><br/>Tehdide yönelik karıştırma<br/>ışıması yap"]
    n_OA_05["<b>OA-05</b><br/>Karıştırma etkinliğini izle"]
    n_OA_06["<b>OA-06</b><br/>Işımayı sonlandır"]
    n_OA_07["<b>OA-07</b><br/>Uçuş öncesi kontrol ve bakım<br/>yap"]
    n_OA_08["<b>OA-08</b><br/>Korunan platformla aynı<br/>çözünürlük hücresinde konum<br/>tut"]
    n_OA_09["<b>OA-09</b><br/>Paketle tehdit ve durum<br/>bilgisi paylaş"]
    n_OA_10["<b>OA-10</b><br/>Karıştırma gücünü tekniğe göre<br/>ayarla (adaptif kazanç / sabit<br/>güç / en yüksek güç)"]
  end
  subgraph sg_sf["Sistem fonksiyonları (EH sistemi)"]
    direction TB
    n_SF_01["<b>SF-01</b><br/>Tehdit radarlarını algıla ve<br/>tanımla"]
    n_SF_02["<b>SF-02</b><br/>Karşı tedbire karar ver ve<br/>kaynak ata"]
    n_SF_03["<b>SF-03</b><br/>Karıştırma sinyalini üret"]
    n_SF_04["<b>SF-04</b><br/>Karıştırma sinyalini gereken<br/>güce yükselt"]
    n_SF_05["<b>SF-05</b><br/>Karıştırma sinyalini tehdide<br/>yönlendir ve ışı"]
    n_SF_06["<b>SF-06</b><br/>Işımayı yetkilendir, sustur ve<br/>sonlandır"]
    n_SF_07["<b>SF-07</b><br/>Karıştırma etkinliğini ve sistem<br/>durumunu izle"]
    n_SF_08["<b>SF-08</b><br/>Eş-konumlu alıcılarla uyumlu<br/>çalış"]
    n_SF_09["<b>SF-09</b><br/>Eskort rolünü destekle"]
    n_SF_10["<b>SF-10</b><br/>Görev hazırlığını ve bakımı<br/>destekle"]
    n_SF_11["<b>SF-11</b><br/>Platformdan güç al ve ısıyı at"]
  end
  n_OA_01 --> n_SF_01
  n_OA_02 --> n_SF_01
  n_OA_03 --> n_SF_02
  n_OA_04 --> n_SF_03
  n_OA_04 --> n_SF_04
  n_OA_10 --> n_SF_04
  n_OA_04 --> n_SF_05
  n_OA_03 --> n_SF_06
  n_OA_06 --> n_SF_06
  n_OA_05 --> n_SF_07
  n_OA_04 --> n_SF_08
  n_OA_08 --> n_SF_09
  n_OA_09 --> n_SF_09
  n_OA_07 --> n_SF_10
  n_OA_04 --> n_SF_11
```

| Kimlik | Sistem fonksiyonu | Açıklama | OA faaliyeti |
|---|---|---|---|
| SF-01 | Tehdit radarlarını algıla ve tanımla | 6–18 GHz tehdit sinyallerinin algılanması, kimliklendirilmesi ve önceliklendirilmesi | OA-01, OA-02 |
| SF-02 | Karşı tedbire karar ver ve kaynak ata | Teknik seçimi; tehditlere zaman, frekans ve yön kaynağı ataması; sistem modlarının yönetimi | OA-03 |
| SF-03 | Karıştırma sinyalini üret | Seçilen tekniğe göre karıştırma dalga formunun üretimi | OA-04 |
| SF-04 | Karıştırma sinyalini gereken güce yükselt | Gereken ERP için RF güç yükseltme; tekniğe göre lineer / sabit güç / doyum modları | OA-04, OA-10 |
| SF-05 | Karıştırma sinyalini tehdide yönlendir ve ışı | Tehdit yönündeki TX anteninden ışıma | OA-04 |
| SF-06 | Işımayı yetkilendir, sustur ve sonlandır | Master Arm, WoW, EMCON ve operatör yetkisine göre ışıma; look-through susturma; ışımanın sonlandırılması | OA-03, OA-06 |
| SF-07 | Karıştırma etkinliğini ve sistem durumunu izle | Tehdit tepkisinin ve sistem sağlığının (BIT) izlenmesi, operatöre raporlanması | OA-05 |
| SF-08 | Eş-konumlu alıcılarla uyumlu çalış | İstenmeyen emisyonların sınırlanması; kurban alıcılar için zaman paylaşımı veya susturma (OC-02) | OA-04 |
| SF-09 | Eskort rolünü destekle | Korunan pakete göre rol seçimi, göreli konumun izlenmesi ve uyarı | OA-08, OA-09 |
| SF-10 | Görev hazırlığını ve bakımı destekle | Görev verisi ve yazılım yükleme, kayıt, uçuş öncesi BIT, bakım emniyeti | OA-07 |
| SF-11 | Platformdan güç al ve ısıyı at | 28 VDC beslemenin dağıtımı ve korunması; ısının platform soğutmasına aktarımı | OA-04 (destek) |

## 3. Mantıksal mimari (LA) — EH sistemi

#### 3.1 Mantıksal fonksiyonların mantıksal bileşenlere tahsisi

Her mantıksal fonksiyonun altında gerçeklediği sistem fonksiyonu (⟵ SF) yazılıdır.

```mermaid
flowchart TB
  n_LC_01["<b>LC-01</b> Görev Yönetimi<br/>· LF-01 Tehdit ipucunu ve görev verisini<br/>al ⟵ SF-01, SF-02<br/>· LF-02 Karşı tedbire karar ver ve kaynak<br/>ata ⟵ SF-02<br/>· LF-07 Modları yönet ⟵ SF-02, SF-06<br/>· LF-12 Eskort rolünü yönet ⟵ SF-09"]
  n_LC_02["<b>LC-02</b> Teknik Üretimi<br/>· LF-03 Karıştırma sinyali üret ⟵ SF-03"]
  n_LC_03["<b>LC-03</b> RF Güç Yükseltme<br/>· LF-04 RF gücü yükselt ⟵ SF-04"]
  n_LC_04["<b>LC-04</b> RF Dağıtım ve Işıma<br/>· LF-05 Yönlendir ve ışı ⟵ SF-05"]
  n_LC_05["<b>LC-05</b> Emisyon Emniyeti<br/>· LF-06 Emisyonu yetkilendir / engelle ⟵<br/>SF-06, SF-08"]
  n_LC_06["<b>LC-06</b> Sağlık İzleme<br/>· LF-08 İzle, BIT yap, raporla ⟵ SF-07,<br/>SF-10"]
  n_LC_07["<b>LC-07</b> Güç Yönetimi<br/>· LF-09 Gücü dağıt, koru ve izle ⟵ SF-11"]
  n_LC_08["<b>LC-08</b> Termal Yönetim<br/>· LF-10 Isıyı at ⟵ SF-11"]
  n_LC_09["<b>LC-09</b> Veri Yönetimi<br/>· LF-11 Görev verisini yükle ve kaydet ⟵<br/>SF-10"]
  n_LC_10["<b>LC-10</b> Jammer RF Alma<br/>· LF-13 Radar sinyalini jammer için al ⟵<br/>SF-01, SF-03"]
  n_LC_11["<b>LC-11</b> Tehdit Algılama (RWR/ESM)<br/>· LF-14 Tehditleri algıla ve kimliklendir<br/>⟵ SF-01"]
  n_LC_01 ~~~ n_LC_03
  n_LC_03 ~~~ n_LC_05
  n_LC_05 ~~~ n_LC_07
  n_LC_07 ~~~ n_LC_09
  n_LC_09 ~~~ n_LC_11
  n_LC_02 ~~~ n_LC_04
  n_LC_04 ~~~ n_LC_06
  n_LC_06 ~~~ n_LC_08
  n_LC_08 ~~~ n_LC_10
```

#### 3.2 Mantıksal bileşenlerin fiziksel bileşenlere tahsisi (LA → PA)

Her fiziksel bileşenin içinde ona tahsis edilen mantıksal bileşenler listelenir (ok yok).

```mermaid
flowchart TB
  n_PC_01["<b>PC-01</b> RWR LRU<br/>· LC-01 Görev Yönetimi<br/>· LC-05 Emisyon Emniyeti<br/>· LC-06 Sağlık İzleme<br/>· LC-09 Veri Yönetimi<br/>· LC-11 Tehdit Algılama"]
  n_PC_02["<b>PC-02</b> Jammer LRU<br/>· LC-02 Teknik Üretimi<br/>· LC-10 Jammer RF Alma"]
  n_PC_03["<b>PC-03</b> MPM<br/>· LC-03 RF Güç Yükseltme<br/>· LC-05 Emisyon Emniyeti"]
  n_PC_04["<b>PC-04</b> RF Anahtar ve Kablolama<br/>· LC-04 RF Dağıtım ve Işıma"]
  n_PC_05["<b>PC-05</b> TX Anten — Ön, 2 adet: FR, FL<br/>· LC-04 RF Dağıtım ve Işıma"]
  n_PC_06["<b>PC-06</b> TX Anten — Arka, 2 adet: AR, AL<br/>· LC-04 RF Dağıtım ve Işıma"]
  n_PC_07["<b>PC-07</b> Güç Dağıtım Birimi<br/>· LC-07 Güç Yönetimi"]
  n_PC_08["<b>PC-08</b> Montaj / Soğutma Arayüzü<br/>· LC-08 Termal Yönetim"]
  n_PC_09["<b>PC-09</b> Jammer RX antenleri<br/>· LC-10 Jammer RF Alma"]
  n_PC_10["<b>PC-10</b> RWR antenleri<br/>· LC-11 Tehdit Algılama"]
  n_PC_01 ~~~ n_PC_03
  n_PC_03 ~~~ n_PC_05
  n_PC_05 ~~~ n_PC_07
  n_PC_07 ~~~ n_PC_09
  n_PC_02 ~~~ n_PC_04
  n_PC_04 ~~~ n_PC_06
  n_PC_06 ~~~ n_PC_08
  n_PC_08 ~~~ n_PC_10
```

| Mantıksal bileşen | Fiziksel bileşen(ler) |
|---|---|
| LC-01 Görev Yönetimi | PC-01 RWR LRU (görev yöneticisi) |
| LC-02 Teknik Üretimi | PC-02 Jammer LRU |
| LC-03 RF Güç Yükseltme | PC-03 MPM |
| LC-04 RF Dağıtım ve Işıma | PC-04 RF Anahtar (SP4T)/Kablolama; PC-05 Ön Antenler (FR, FL); PC-06 Arka Antenler (AR, AL) |
| LC-05 Emisyon Emniyeti | PC-01 RWR LRU (yazılım + ayrık hat); PC-03 MPM (donanım inhibit) |
| LC-06 Sağlık İzleme | PC-01 RWR LRU (toplayıcı); her LRU'nun kendi BIT'i |
| LC-07 Güç Yönetimi | PC-07 Güç Dağıtım Birimi |
| LC-08 Termal Yönetim | PC-08 Montaj/Soğutma Arayüzü; her PC'nin ısı yolu |
| LC-09 Veri Yönetimi | PC-01 RWR LRU |
| LC-10 Jammer RF Alma | PC-02 Jammer LRU (ön kat) + PC-09 Jammer RX antenleri |
| LC-11 Tehdit Algılama (RWR/ESM) | PC-01 RWR LRU + PC-10 RWR antenleri |

## 4. Fiziksel mimari (PA) — EH sistemi, taban

Fiziksel arayüzler türlerine göre ayrı diyagramlarda; tam liste bölüm sonundaki tabloda.

#### 4.1 RF sinyal yolu

Kesik çerçeveler sistem dışı aktörlerdir (SA_Aktorler); yuvarlak kutular anten. Oklar akış yönünü, çift yönlü oklar karşılıklı değişimi gösterir.

```mermaid
flowchart TB
  n_SAC_05[/"<b>SAC-05</b><br/>Tehdit radarları"/]
  n_PC_10(["<b>PC-10</b><br/>RWR antenleri"])
  n_PC_01["<b>PC-01</b><br/>RWR LRU"]
  n_PC_09(["<b>PC-09</b><br/>Jammer RX antenleri"])
  n_PC_02["<b>PC-02</b><br/>Jammer LRU"]
  n_PC_03["<b>PC-03</b><br/>MPM"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar ve Kablolama"]
  n_PC_05(["<b>PC-05</b><br/>TX Anten — Ön, 2 adet:<br/>FR, FL"])
  n_PC_06(["<b>PC-06</b><br/>TX Anten — Arka, 2 adet:<br/>AR, AL"])
  n_SAC_05 -->|"PI-01<br/>Tehdit radar sinyali"| n_PC_10
  n_PC_10 -->|"PI-02<br/>RWR anten çıkışları"| n_PC_01
  n_SAC_05 -->|"PI-03<br/>Radar sinyali (jammer<br/>alma)"| n_PC_09
  n_PC_09 -->|"PI-04<br/>Jammer RX RF"| n_PC_02
  n_PC_02 -->|"PI-05<br/>Karıştırma sinyali (MPM RF<br/>girişi)"| n_PC_03
  n_PC_03 -->|"PI-06<br/>Yüksek güç RF"| n_PC_04
  n_PC_04 -->|"PI-07<br/>Ön antenler (FR/FL)"| n_PC_05
  n_PC_04 -->|"PI-08<br/>Arka antenler (AR/AL)"| n_PC_06
  n_PC_05 -->|"PI-09<br/>Karıştırma ışıması"| n_SAC_05
  n_PC_06 -->|"PI-09<br/>Karıştırma ışıması"| n_SAC_05
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_SAC_05 dis
```

#### 4.2 Besleme

```mermaid
flowchart LR
  n_SAC_03[/"<b>SAC-03</b><br/>Platform elektrik<br/>sistemi"/]
  n_PC_07["<b>PC-07</b><br/>Güç Dağıtım Birimi"]
  n_PC_01["<b>PC-01</b><br/>RWR LRU"]
  n_PC_02["<b>PC-02</b><br/>Jammer LRU"]
  n_PC_03["<b>PC-03</b><br/>MPM"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar ve Kablolama"]
  n_SAC_03 -->|"PI-10<br/>28 VDC platform beslemesi"| n_PC_07
  n_SAC_03 -->|"PI-11<br/>'EH güç kes' ayrığı"| n_PC_07
  n_PC_07 -->|"PI-12<br/>28 VDC (SSPC kanalları)"| n_PC_01
  n_PC_07 -->|"PI-12<br/>28 VDC (SSPC kanalları)"| n_PC_02
  n_PC_07 -->|"PI-12<br/>28 VDC (SSPC kanalları)"| n_PC_03
  n_PC_07 -->|"PI-12<br/>28 VDC (SSPC kanalları)"| n_PC_04
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_SAC_03 dis
```

#### 4.3 Kontrol, veri ve ayrık sinyaller

```mermaid
flowchart TB
  n_SAC_01[/"<b>SAC-01</b><br/>Pilot / görev<br/>bilgisayarı"/]
  n_PC_01["<b>PC-01</b><br/>RWR LRU"]
  n_SAC_02[/"<b>SAC-02</b><br/>Platform"/]
  n_PC_03["<b>PC-03</b><br/>MPM"]
  n_PC_02["<b>PC-02</b><br/>Jammer LRU"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar ve Kablolama"]
  n_PC_07["<b>PC-07</b><br/>Güç Dağıtım Birimi"]
  n_SAC_07[/"<b>SAC-07</b><br/>Bakım personeli / yer<br/>destek ekipmanı"/]
  n_SAC_01 <-->|"PI-13<br/>Görev verisi, yetki, EMCON<br/>↔ durum ve rapor"| n_PC_01
  n_SAC_02 -->|"PI-14<br/>Master Arm, WoW, EMCON<br/>hard-inhibit"| n_PC_01
  n_SAC_02 -->|"PI-14<br/>Master Arm, WoW, EMCON<br/>hard-inhibit"| n_PC_03
  n_PC_01 <-->|"PI-15<br/>Teknik ve kaynak ataması ↔<br/>durum"| n_PC_02
  n_PC_01 <-->|"PI-16<br/>Mod komutları ↔ telemetri<br/>(RS-422), look-through<br/>susturma"| n_PC_03
  n_PC_02 -->|"PI-17<br/>Teknik blanking (TTL)"| n_PC_03
  n_PC_01 -->|"PI-18<br/>Anten seçimi"| n_PC_04
  n_PC_01 <-->|"PI-19<br/>Kanal kontrolü ↔<br/>akım/gerilim durumu"| n_PC_07
  n_SAC_07 <-->|"PI-20<br/>Bakım portu: IBIT, kayıt,<br/>yükleme"| n_PC_01
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_SAC_01,n_SAC_02,n_SAC_07 dis
```

#### 4.4 Termal, mekanik ve elektromanyetik (eş-konum)

```mermaid
flowchart LR
  n_PC_01["<b>PC-01</b><br/>RWR LRU"]
  n_PC_08["<b>PC-08</b><br/>Montaj / Soğutma Arayüzü"]
  n_PC_02["<b>PC-02</b><br/>Jammer LRU"]
  n_PC_03["<b>PC-03</b><br/>MPM"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar ve Kablolama"]
  n_PC_07["<b>PC-07</b><br/>Güç Dağıtım Birimi"]
  n_SAC_04[/"<b>SAC-04</b><br/>Platform yapısı ve<br/>soğutma"/]
  n_PC_05(["<b>PC-05</b><br/>TX Anten — Ön, 2 adet:<br/>FR, FL"])
  n_PC_09(["<b>PC-09</b><br/>Jammer RX antenleri"])
  n_PC_10(["<b>PC-10</b><br/>RWR antenleri"])
  n_PC_06(["<b>PC-06</b><br/>TX Anten — Arka, 2 adet:<br/>AR, AL"])
  n_SAC_06[/"<b>SAC-06</b><br/>Eş-konumlu alıcılar"/]
  n_PC_01 -->|"PI-21<br/>Isı ve montaj yükleri"| n_PC_08
  n_PC_02 -->|"PI-21<br/>Isı ve montaj yükleri"| n_PC_08
  n_PC_03 -->|"PI-21<br/>Isı ve montaj yükleri"| n_PC_08
  n_PC_04 -->|"PI-21<br/>Isı ve montaj yükleri"| n_PC_08
  n_PC_07 -->|"PI-21<br/>Isı ve montaj yükleri"| n_PC_08
  n_PC_08 -->|"PI-22<br/>Isı (ECS havası), montaj"| n_SAC_04
  n_PC_05 -->|"PI-23<br/>Antenler arası kuplaj<br/>(EsKonum_Butcesi §2)"| n_PC_09
  n_PC_05 -->|"PI-23<br/>Antenler arası kuplaj<br/>(EsKonum_Butcesi §2)"| n_PC_10
  n_PC_06 -->|"PI-23<br/>Antenler arası kuplaj<br/>(EsKonum_Butcesi §2)"| n_PC_09
  n_PC_06 -->|"PI-23<br/>Antenler arası kuplaj<br/>(EsKonum_Butcesi §2)"| n_PC_10
  n_PC_03 -->|"PI-24<br/>İstenmeyen emisyon<br/>(eş-konum girişimi)"| n_SAC_06
  n_PC_05 -->|"PI-24<br/>İstenmeyen emisyon<br/>(eş-konum girişimi)"| n_SAC_06
  n_PC_06 -->|"PI-24<br/>İstenmeyen emisyon<br/>(eş-konum girişimi)"| n_SAC_06
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_SAC_04,n_SAC_06 dis
```

#### 4.5 Arayüz tablosu (PA_Arayuzler)

| Kimlik | Kaynak | Yön | Hedef | Tür | Akış |
|---|---|---|---|---|---|
| PI-01 | SAC-05 | → | PC-10 | RF | Tehdit radar sinyali |
| PI-02 | PC-10 | → | PC-01 | RF | RWR anten çıkışları |
| PI-03 | SAC-05 | → | PC-09 | RF | Radar sinyali (jammer alma) |
| PI-04 | PC-09 | → | PC-02 | RF | Jammer RX RF |
| PI-05 | PC-02 | → | PC-03 | RF | Karıştırma sinyali (MPM RF girişi) |
| PI-06 | PC-03 | → | PC-04 | RF | Yüksek güç RF |
| PI-07 | PC-04 | → | PC-05 | RF | Ön antenler (FR/FL) |
| PI-08 | PC-04 | → | PC-06 | RF | Arka antenler (AR/AL) |
| PI-09 | PC-05, PC-06 | → | SAC-05 | RF | Karıştırma ışıması |
| PI-10 | SAC-03 | → | PC-07 | Güç | 28 VDC platform beslemesi |
| PI-11 | SAC-03 | → | PC-07 | Güç | 'EH güç kes' ayrığı |
| PI-12 | PC-07 | → | PC-01, PC-02, PC-03, PC-04 | Güç | 28 VDC (SSPC kanalları) |
| PI-13 | SAC-01 | ↔ | PC-01 | Veri / ayrık | Görev verisi, yetki, EMCON ↔ durum ve rapor |
| PI-14 | SAC-02 | → | PC-01, PC-03 | Veri / ayrık | Master Arm, WoW, EMCON hard-inhibit |
| PI-15 | PC-01 | ↔ | PC-02 | Veri / ayrık | Teknik ve kaynak ataması ↔ durum |
| PI-16 | PC-01 | ↔ | PC-03 | Veri / ayrık | Mod komutları ↔ telemetri (RS-422); look-through susturma |
| PI-17 | PC-02 | → | PC-03 | Veri / ayrık | Teknik blanking (TTL) |
| PI-18 | PC-01 | → | PC-04 | Veri / ayrık | Anten seçimi |
| PI-19 | PC-01 | ↔ | PC-07 | Veri / ayrık | Kanal kontrolü ↔ akım/gerilim durumu |
| PI-20 | SAC-07 | ↔ | PC-01 | Veri / ayrık | Bakım portu: IBIT, kayıt, yükleme |
| PI-21 | PC-01, PC-02, PC-03, PC-04, PC-07 | → | PC-08 | Termal / mekanik / EM | Isı ve montaj yükleri |
| PI-22 | PC-08 | → | SAC-04 | Termal / mekanik / EM | Isı (ECS havası), montaj |
| PI-23 | PC-05, PC-06 | → | PC-09, PC-10 | Termal / mekanik / EM | Antenler arası kuplaj (EsKonum_Butcesi §2) |
| PI-24 | PC-03, PC-05, PC-06 | → | SAC-06 | Termal / mekanik / EM | İstenmeyen emisyon (eş-konum girişimi) |

---

Varyant farkları: [Model_Ucak_Varyantlar.md](Model_Ucak_Varyantlar.md), [Model_Ucak_Podlar.md](Model_Ucak_Podlar.md)
