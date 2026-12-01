# Arcadia modeli — Jet uçağı: EH sistemi ve MPM alt sistemi

Bu doküman `tools/model_cizim.py Ucak` ile çalışma kitaplarının model sayfalarından üretilir; elle düzenlenmez. Diyagramlar GitHub'da doğrudan görüntülenir (Mermaid).

**Yapı:** ortak model tabandan (`J0_Taban_Jet.xlsx`) bir kez çizilir: EH sistemi (§1–4) ve MPM alt sistemi (§5–6). Varyantlar (J1, J2, J3, JP1) için yalnız tabana göre değişen model elemanları ayrı dokümanda gösterilir. Arcadia zinciri: OA → SA → LA → PA → (MPM = PC-03) → MPM SA → MPM LA → MPM PA → alt bileşenler.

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
| ALT_Arayuzler | ortak | ortak | ortak | ortak |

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
| SF-08 | Eş-konumlu alıcılarla uyumlu çalış | İstenmeyen emisyonların sınırlanması; eş-konumlu alıcılar için zaman paylaşımı veya susturma (OC-02) | OA-04 |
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

## 5. MPM alt sistemi

MPM'in yapısı bütün varyantlarda aynıdır; değerler varyant dosyasında. **İzlenebilirlik:** EH sistemi LF (PC-03'e tahsisli LC'ler) → MPM fonksiyonu (MF) → MPM mantıksal fonksiyonu (MLF) → MPM mantıksal bileşeni (MLC) → MPM fiziksel bileşeni (MPC) → alt bileşen (SC).

#### 5.1 MPM bağlam diyagramı (aktörler)

Her aktörün altında EH sistemi PA'sındaki karşılığı yazılıdır; okların yönü MPM_PA_Arayuzler'den gelir.

```mermaid
flowchart LR
  MPM(("<b>MPM</b><br/>PC-03"))
  n_ACT_01["<b>ACT-01</b><br/>EH Teknik Üreteci / Uyarıcı<br/><i>PC-02 Jammer LRU</i>"]
  n_ACT_01 -->|"RF giriş"| MPM
  n_ACT_02["<b>ACT-02</b><br/>TX Anteni + RF hattı<br/><i>PC-04 RF Anahtar → PC-05/06<br/>TX antenleri</i>"]
  MPM -->|"RF çıkış"| n_ACT_02
  n_ACT_03["<b>ACT-03</b><br/>28 VDC Besleme<br/><i>PC-07 PDU kanalı</i>"]
  n_ACT_03 -->|"Besleme"| MPM
  n_ACT_04["<b>ACT-04</b><br/>Soğutma Ortamı<br/><i>PC-08 Montaj / soğutma<br/>arayüzü</i>"]
  MPM -->|"Termal"| n_ACT_04
  n_ACT_05["<b>ACT-05</b><br/>RWR LRU<br/><i>PC-01 RWR LRU</i>"]
  n_ACT_05 <-->|"Kontrol/telemetri"| MPM
  n_ACT_06["<b>ACT-06</b><br/>Platform Ayrık Sinyalleri<br/><i>SAC-02 platform ayrıkları</i>"]
  n_ACT_06 -->|"Emniyet"| MPM
  n_ACT_07["<b>ACT-07</b><br/>Bakım Personeli / Yer Destek<br/>Ekipmanı<br/><i>SAC-07 bakım personeli,<br/>PC-01 bakım portu üzerinden</i>"]
  n_ACT_07 <-->|"Bakım"| MPM
  n_ACT_08["<b>ACT-08</b><br/>Platform Yapısı / Montaj<br/><i>PC-08 Montaj / platform<br/>yapısı</i>"]
  n_ACT_08 <-->|"Mekanik"| MPM
  n_ACT_09["<b>ACT-09</b><br/>Eş-konumlu Alıcılar<br/><i>PC-09, PC-10 ve SAC-06<br/>eş-konumlu alıcılar</i>"]
  MPM -.->|"EM (istenmeyen)"| n_ACT_09
```

#### 5.2 MPM sistem analizi (SA): EH sistemi fonksiyonları → MPM fonksiyonları

```mermaid
flowchart LR
  subgraph sg_lf["EH sistemi mantıksal fonksiyonları (LF)"]
    direction TB
    n_LF_04["<b>LF-04</b><br/>RF gücü yükselt<br/><i>LC-03</i>"]
    n_LF_06["<b>LF-06</b><br/>Emisyonu yetkilendir /<br/>engelle<br/><i>LC-05</i>"]
    n_LF_07["<b>LF-07</b><br/>Modları yönet<br/><i>LC-01</i>"]
    n_LF_09["<b>LF-09</b><br/>Gücü dağıt, koru ve izle<br/><i>LC-07</i>"]
    n_LF_08["<b>LF-08</b><br/>İzle, BIT yap, raporla<br/><i>LC-06</i>"]
    n_LF_10["<b>LF-10</b><br/>Isıyı at<br/><i>LC-08</i>"]
  end
  subgraph sg_mf["MPM fonksiyonları (MPM SA, MF)"]
    direction TB
    n_MF_01["<b>MF-01</b><br/>RF sinyali yükselt (6–18 GHz)"]
    n_MF_02["<b>MF-02</b><br/>RF çıkışını sustur / serbest<br/>bırak"]
    n_MF_03["<b>MF-03</b><br/>Besleme gücünü al ve iç<br/>gerilimleri üret"]
    n_MF_04["<b>MF-04</b><br/>Mod ve sıralamayı yönet"]
    n_MF_05["<b>MF-05</b><br/>Kendini koru: arızayı algıla<br/>ve hızla kes"]
    n_MF_06["<b>MF-06</b><br/>İzle ve BIT yap"]
    n_MF_07["<b>MF-07</b><br/>Raporla"]
    n_MF_08["<b>MF-08</b><br/>Isıyı at"]
    n_MF_09["<b>MF-09</b><br/>Personeli koru"]
    n_MF_10["<b>MF-10</b><br/>Kalibre et ve güç modunu yönet"]
  end
  n_LF_04 --> n_MF_01
  n_LF_06 --> n_MF_02
  n_LF_07 --> n_MF_02
  n_LF_04 --> n_MF_03
  n_LF_09 --> n_MF_03
  n_LF_07 --> n_MF_04
  n_LF_04 --> n_MF_04
  n_LF_04 --> n_MF_05
  n_LF_08 --> n_MF_05
  n_LF_08 --> n_MF_06
  n_LF_08 --> n_MF_07
  n_LF_10 --> n_MF_08
  n_LF_08 --> n_MF_09
  n_LF_04 --> n_MF_10
```

#### 5.3 MPM durumları

```mermaid
stateDiagram-v2
  state "Kapalı" as s_KAPALI
  state "Isınma" as s_ISINMA
  state "Bekleme-1 (Hazır-soğuk)" as s_BEKLEME1
  state "Bekleme-2 (Hazır-sıcak)" as s_BEKLEME2
  state "Yayın (TX)" as s_TX
  state "RF Susturma" as s_SUSTURMA
  state "Bozulmuş Mod" as s_BOZULMU
  state "Bakım / IBIT" as s_BAKIM
  state "EMCON Hard-Inhibit" as s_INHIBIT
  [*] --> s_KAPALI
  s_KAPALI --> s_ISINMA : ≤180 s (TBR) −54 °C dahil
  s_ISINMA --> s_BEKLEME1
  s_BEKLEME1 --> s_BEKLEME2 : ≤2 s (TBR)
  s_BEKLEME2 --> s_TX : ≤5 µs (TBR)
  s_TX --> s_SUSTURMA : ≤200 ns (TBR)
  s_SUSTURMA --> s_TX
  note left of s_BOZULMU : her aktif moddan, Koruma tepkisi ≤10 µs
  s_KAPALI --> s_BAKIM
  note left of s_INHIBIT : her aktif moddan, ≤1 µs (TBR)
```

#### 5.4 MPM mantıksal mimarisi: paralel akışlar, mantıksal bileşenler ve fonksiyonları

Üç paralel akış: 1 RF sinyal yolu, 2 besleme ve yüksek gerilim, 3 kontrol, emniyet, izleme ve termal. Akış içindeki oklar mantıksal sırayı gösterir; akışlar arası bağlar §5.5'te. Her fonksiyonun altında üst MPM fonksiyonu (⟵ MF) yazılıdır.

```mermaid
flowchart LR
  subgraph sg_ak1["Akış 1 — RF sinyal yolu"]
    direction TB
    subgraph n_MLC_01_sg["MLC-01 RF Giriş Katı"]
      direction TB
      n_MLF_01["<b>MLF-01</b><br/>RF girişini uyumla,<br/>seviyesini ayarla ve<br/>sınırla<br/><i>⟵ MF-01</i>"]
      n_MLF_05["<b>MLF-05</b><br/>RF'yi hızla sustur<br/>(blanking)<br/><i>⟵ MF-02 · ayrıca MLC-06</i>"]
      n_MLF_01 ~~~ n_MLF_05
    end
    subgraph n_MLC_02_sg["MLC-02 Sürücü Yükselteç"]
      direction TB
      n_MLF_02["<b>MLF-02</b><br/>RF sinyalini sürücü<br/>seviyesine yükselt<br/><i>⟵ MF-01</i>"]
    end
    subgraph n_MLC_03_sg["MLC-03 TWT Yükselteç"]
      direction TB
      n_MLF_03["<b>MLF-03</b><br/>RF sinyalini yüksek güce<br/>yükselt<br/><i>⟵ MF-01</i>"]
    end
    subgraph n_MLC_04_sg["MLC-04 Çıkış Katı"]
      direction TB
      n_MLF_04["<b>MLF-04</b><br/>Çıkışı süz ve<br/>ileri/yansıyan gücü ölç<br/><i>⟵ MF-01, MF-05</i>"]
    end
    n_MLC_01_sg --> n_MLC_02_sg
    n_MLC_02_sg --> n_MLC_03_sg
    n_MLC_03_sg --> n_MLC_04_sg
  end
  subgraph sg_ak2["Akış 2 — Besleme ve yüksek gerilim"]
    direction TB
    subgraph n_MLC_05_sg["MLC-05 Besleme Giriş Katı"]
      direction TB
      n_MLF_07["<b>MLF-07</b><br/>28 VDC beslemeyi<br/>filtrele, ani akımı<br/>sınırla ve LV<br/>gerilimleri üret<br/><i>⟵ MF-03</i>"]
    end
    subgraph n_MLC_06_sg["MLC-06 HV Üretimi ve Işın Modülasyonu"]
      direction TB
      n_MLF_08["<b>MLF-08</b><br/>Yüksek gerilimleri üret<br/>ve ışını modüle et<br/><i>⟵ MF-03, MF-09</i>"]
    end
    n_MLC_05_sg --> n_MLC_06_sg
  end
  subgraph sg_ak3["Akış 3 — Kontrol, emniyet, izleme ve termal"]
    direction TB
    subgraph n_MLC_07_sg["MLC-07 Kontrol ve Sıralama"]
      direction TB
      n_MLF_09["<b>MLF-09</b><br/>Mod ve sıralamayı yönet<br/><i>⟵ MF-04</i>"]
      n_MLF_12["<b>MLF-12</b><br/>Raporla ve kaydet<br/><i>⟵ MF-07</i>"]
      n_MLF_14["<b>MLF-14</b><br/>Güç modunu ve<br/>kalibrasyonu yönet<br/><i>⟵ MF-10 · ayrıca MLC-01</i>"]
      n_MLF_09 ~~~ n_MLF_12
      n_MLF_12 ~~~ n_MLF_14
    end
    subgraph n_MLC_08_sg["MLC-08 Emisyon Emniyeti (donanım)"]
      direction TB
      n_MLF_06["<b>MLF-06</b><br/>Donanım emisyon inhibiti<br/>uygula<br/><i>⟵ MF-02</i>"]
    end
    subgraph n_MLC_09_sg["MLC-09 Arıza Algılama ve Koruma Kesmesi"]
      direction TB
      n_MLF_10["<b>MLF-10</b><br/>Arızayı algıla, HV'yi ve<br/>RF'yi hızla kes<br/><i>⟵ MF-05</i>"]
    end
    subgraph n_MLC_10_sg["MLC-10 İzleme ve BIT"]
      direction TB
      n_MLF_11["<b>MLF-11</b><br/>İzle ve BIT yap<br/><i>⟵ MF-06</i>"]
    end
    subgraph n_MLC_11_sg["MLC-11 Termal ve Yapısal"]
      direction TB
      n_MLF_13["<b>MLF-13</b><br/>Isıyı at ve personeli<br/>koru<br/><i>⟵ MF-08, MF-09</i>"]
    end
    n_MLC_07_sg --> n_MLC_08_sg
    n_MLC_08_sg --> n_MLC_09_sg
    n_MLC_09_sg --> n_MLC_10_sg
    n_MLC_10_sg --> n_MLC_11_sg
  end
  sg_ak1 ~~~ sg_ak2
  sg_ak2 ~~~ sg_ak3
```

#### 5.5.1 MPM mantıksal arayüzleri — RF sinyal yolu, besleme ve yüksek gerilim (akış 1 ve 2)

Diğer akışın bileşenleri italik özet kutusunda toplanır; ayrıntısı ilgili diyagramda.

```mermaid
flowchart TB
  subgraph sg_ak1["Akış 1 — RF sinyal yolu"]
    direction TB
    n_MLC_01["<b>MLC-01</b><br/>RF Giriş Katı"]
    n_MLC_02["<b>MLC-02</b><br/>Sürücü Yükselteç"]
    n_MLC_03["<b>MLC-03</b><br/>TWT Yükselteç"]
    n_MLC_04["<b>MLC-04</b><br/>Çıkış Katı"]
  end
  subgraph sg_ak2["Akış 2 — Besleme ve yüksek gerilim"]
    direction TB
    n_MLC_05["<b>MLC-05</b><br/>Besleme Giriş Katı"]
    n_MLC_06["<b>MLC-06</b><br/>HV Üretimi ve Işın<br/>Modülasyonu"]
  end
  ozet_3["<i>Akış 3 bileşenleri</i><br/>MLC-07, MLC-08, MLC-09, MLC-10"]
  n_ACT_01[/"<b>ACT-01</b><br/>EH Teknik Üreteci /<br/>Uyarıcı"/]
  n_ACT_02[/"<b>ACT-02</b><br/>TX Anteni + RF hattı"/]
  n_ACT_03[/"<b>ACT-03</b><br/>28 VDC Besleme"/]
  n_ACT_01 -->|"MLI-01<br/>RF giriş"| n_MLC_01
  n_MLC_01 -->|"MLI-02<br/>Ayarlı RF"| n_MLC_02
  n_MLC_02 -->|"MLI-03<br/>RF sürüş"| n_MLC_03
  n_MLC_03 -->|"MLI-04<br/>Yüksek güç RF"| n_MLC_04
  n_MLC_04 -->|"MLI-05<br/>RF çıkış"| n_ACT_02
  n_ACT_03 -->|"MLI-06<br/>28 VDC"| n_MLC_05
  n_MLC_05 -->|"MLI-07<br/>Ara DC bara"| n_MLC_06
  n_MLC_06 -->|"MLI-08<br/>HV + grid"| n_MLC_03
  n_MLC_05 -->|"MLI-09<br/>LV beslemeler"| n_MLC_01
  n_MLC_05 -->|"MLI-09<br/>LV beslemeler"| n_MLC_02
  n_MLC_05 -->|"MLI-09<br/>LV beslemeler"| ozet_3
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_01,n_ACT_02,n_ACT_03 dis
```

#### 5.5.2 MPM mantıksal arayüzleri — Komut ve emniyet ayrıkları

```mermaid
flowchart LR
  subgraph sg_ak1["Akış 1 — RF sinyal yolu"]
    direction TB
    n_MLC_01["<b>MLC-01</b><br/>RF Giriş Katı"]
    n_MLC_02["<b>MLC-02</b><br/>Sürücü Yükselteç"]
  end
  subgraph sg_ak2["Akış 2 — Besleme ve yüksek gerilim"]
    direction TB
    n_MLC_06["<b>MLC-06</b><br/>HV Üretimi ve Işın<br/>Modülasyonu"]
  end
  subgraph sg_ak3["Akış 3 — Kontrol, emniyet, izleme ve termal"]
    direction TB
    n_MLC_07["<b>MLC-07</b><br/>Kontrol ve Sıralama"]
    n_MLC_08["<b>MLC-08</b><br/>Emisyon Emniyeti<br/>(donanım)"]
  end
  n_ACT_05[/"<b>ACT-05</b><br/>RWR LRU"/]
  n_ACT_01[/"<b>ACT-01</b><br/>EH Teknik Üreteci /<br/>Uyarıcı"/]
  n_ACT_06[/"<b>ACT-06</b><br/>Platform Ayrık<br/>Sinyalleri"/]
  n_ACT_05 <-->|"MLI-10<br/>Komut ↔ telemetri"| n_MLC_07
  n_ACT_01 -->|"MLI-11<br/>Blanking"| n_MLC_07
  n_ACT_01 -->|"MLI-11<br/>Blanking"| n_MLC_01
  n_ACT_01 -->|"MLI-11<br/>Blanking"| n_MLC_06
  n_ACT_06 -->|"MLI-12<br/>Emniyet ayrıkları"| n_MLC_08
  n_MLC_08 -->|"MLI-13<br/>Donanım inhibiti"| n_MLC_02
  n_MLC_08 -->|"MLI-13<br/>Donanım inhibiti"| n_MLC_06
  n_MLC_07 -->|"MLI-16<br/>Mod / sıralama<br/>komutları"| n_MLC_01
  n_MLC_07 -->|"MLI-16<br/>Mod / sıralama<br/>komutları"| n_MLC_02
  n_MLC_07 -->|"MLI-16<br/>Mod / sıralama<br/>komutları"| n_MLC_06
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_05,n_ACT_01,n_ACT_06 dis
```

#### 5.5.3 MPM mantıksal arayüzleri — Koruma ve izleme

```mermaid
flowchart LR
  subgraph sg_ak1["Akış 1 — RF sinyal yolu"]
    direction TB
    n_MLC_01["<b>MLC-01</b><br/>RF Giriş Katı"]
    n_MLC_04["<b>MLC-04</b><br/>Çıkış Katı"]
  end
  subgraph sg_ak2["Akış 2 — Besleme ve yüksek gerilim"]
    direction TB
    n_MLC_06["<b>MLC-06</b><br/>HV Üretimi ve Işın<br/>Modülasyonu"]
  end
  subgraph sg_ak3["Akış 3 — Kontrol, emniyet, izleme ve termal"]
    direction TB
    n_MLC_07["<b>MLC-07</b><br/>Kontrol ve Sıralama"]
    n_MLC_09["<b>MLC-09</b><br/>Arıza Algılama ve<br/>Koruma Kesmesi"]
    n_MLC_10["<b>MLC-10</b><br/>İzleme ve BIT"]
  end
  n_MLC_04 -->|"MLI-14<br/>Dedektörler"| n_MLC_09
  n_MLC_04 -->|"MLI-14<br/>Dedektörler"| n_MLC_10
  n_MLC_09 -->|"MLI-15<br/>Koruma kesmesi"| n_MLC_06
  n_MLC_09 -->|"MLI-15<br/>Koruma kesmesi"| n_MLC_01
  n_MLC_09 -->|"MLI-15<br/>Koruma kesmesi"| n_MLC_07
  n_MLC_10 -->|"MLI-17<br/>BIT sonuçları"| n_MLC_07
```

#### 5.5.4 MPM mantıksal arayüzleri — Termal

```mermaid
flowchart LR
  subgraph sg_ak1["Akış 1 — RF sinyal yolu"]
    direction TB
    n_MLC_03["<b>MLC-03</b><br/>TWT Yükselteç"]
    n_MLC_04["<b>MLC-04</b><br/>Çıkış Katı"]
  end
  subgraph sg_ak2["Akış 2 — Besleme ve yüksek gerilim"]
    direction TB
    n_MLC_05["<b>MLC-05</b><br/>Besleme Giriş Katı"]
    n_MLC_06["<b>MLC-06</b><br/>HV Üretimi ve Işın<br/>Modülasyonu"]
  end
  subgraph sg_ak3["Akış 3 — Kontrol, emniyet, izleme ve termal"]
    direction TB
    n_MLC_11["<b>MLC-11</b><br/>Termal ve Yapısal"]
  end
  n_ACT_04[/"<b>ACT-04</b><br/>Soğutma Ortamı"/]
  n_MLC_03 -->|"MLI-18<br/>Isı akışı"| n_MLC_11
  n_MLC_06 -->|"MLI-18<br/>Isı akışı"| n_MLC_11
  n_MLC_05 -->|"MLI-18<br/>Isı akışı"| n_MLC_11
  n_MLC_04 -->|"MLI-18<br/>Isı akışı"| n_MLC_11
  n_MLC_11 -->|"MLI-19<br/>Isı atımı"| n_ACT_04
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_04 dis
```

#### 5.5.5 MPM mantıksal arayüz tablosu (MPM_LA_Arayuzler)

| Kimlik | Kaynak | Yön | Hedef | Akış | İlgili gereksinim |
|---|---|---|---|---|---|
| MLI-01 | ACT-01 Exciter | → | MLC-01 | RF giriş 6–18 GHz; doyum 0 ±3 dBm, lineer −60…−10 dBm | MPM-SA-004, -013 |
| MLI-02 | MLC-01 | → | MLC-02 | Seviyesi ayarlı, susturulabilir RF | MPM_LA_Butceler §1 |
| MLI-03 | MLC-02 | → | MLC-03 | RF sürüş ≈ +12 dBm | MPM_LA_Butceler §1 |
| MLI-04 | MLC-03 | → | MLC-04 | RF ≥ 320 W | MPM_LA_Butceler §1 |
| MLI-05 | MLC-04 | → | ACT-02 RF Anahtar/Anten | RF ≥ 285 W (flanş); yansıyan güç geri döner | MPM-SA-002, -011, -012 |
| MLI-06 | ACT-03 28 VDC | → | MLC-05 | 28 VDC besleme (MIL-STD-704F) | MPM-SA-027, -029 |
| MLI-07 | MLC-05 | → | MLC-06 | Filtrelenmiş ara DC bara | MPM_LA_Butceler §3 |
| MLI-08 | MLC-06 | → | MLC-03 | Isıtıcı, katot, helis, kolektör yüksek gerilimleri; grid (ışın modülasyonu) | MPM-SA-014, -015 |
| MLI-09 | MLC-05 | → | MLC-01, MLC-02, MLC-07, MLC-08, MLC-09, MLC-10 | Düzenlenmiş LV beslemeler | MPM_LA_Butceler §3 |
| MLI-10 | ACT-05 RWR-GY | ↔ | MLC-07 | RS-422 mod komutları / telemetri ≥ 10 Hz | MPM-SA-025, -031 |
| MLI-11 | ACT-01 Exciter | → | MLC-07, MLC-01, MLC-06 | Blanking TTL (zaman kritik tetik) | MPM-SA-015, -016 |
| MLI-12 | ACT-06 Platform ayrıkları | → | MLC-08 | EMCON hard-inhibit, WoW, Master Arm | MPM-SA-017, -018 |
| MLI-13 | MLC-08 | → | MLC-02, MLC-06 | Donanım inhibiti (sürücü bias kapama + ışın kapama) | MPM-SA-017 |
| MLI-14 | MLC-04 | → | MLC-09, MLC-10 | İleri/yansıyan güç dedektör çıkışları | MPM-SA-012, -025 |
| MLI-15 | MLC-09 | → | MLC-06, MLC-01, MLC-07 | Hızlı kesme komutu; olay bildirimi | MPM-SA-021, -022 |
| MLI-16 | MLC-07 | → | MLC-01, MLC-02, MLC-06 | Mod, kalibrasyon ve sıralama komutları (VGA, bias, HV açma) | MPM-SA-070 |
| MLI-17 | MLC-10 | → | MLC-07 | İzleme ve BIT sonuçları | MPM-SA-025 |
| MLI-18 | MLC-03, MLC-06, MLC-05, MLC-04 | → | MLC-11 | Bileşen ısı akışları | MPM-SA-042 |
| MLI-19 | MLC-11 | → | ACT-04 Soğutma | Isı atımı ≈ 852 W (yayın) | MPM-SA-042 |

#### 5.6 MPM mantıksal → fiziksel bileşenler (MLC → MPC)

| Fiziksel bileşen | Ad | Tip | Gerçeklediği mantıksal bileşenler |
|---|---|---|---|
| MPC-01 | SSPA Sürücü Modülü (giriş katı + sürücü) | Elektronik kart + RF modül | MLC-01, MLC-02 |
| MPC-02 | Konvansiyonel TWT (≈ 320 W, tek tüp, TBR) | RF yükselteç tüpü (6–18 GHz helis TWT, konvansiyonel) | MLC-03 |
| MPC-03 | Çıkış Katı | RF montaj grubu (LPF + kuplör + dedektörler + çıkış konnektörü) | MLC-04 |
| MPC-04 | EPC (elektronik güç kaynağı) | Güç kaynağı: giriş/LV bölümü (elektronik kart) + HV bölümü (kapsüllü) | MLC-05, MLC-06, MLC-09 (HV kesme) |
| MPC-05 | Kontrol Kartı | Elektronik kart | MLC-07, MLC-08 (ayrı donanım lojiği), MLC-09, MLC-10 |
| MPC-06 | MPM Yazılımı | Yazılım konfigürasyon kalemi (YKK; İng. CSCI) — MPC-05 Kontrol Kartı'nda çalışır | MLC-07, MLC-10 (yazılım kısmı) |
| MPC-07 | Şasi ve Termal Yapı | Yapısal | MLC-11 |

#### 5.7.1 MPM fiziksel arayüzleri — RF sinyal yolu ve besleme

```mermaid
flowchart TB
  n_ACT_01[/"<b>ACT-01</b><br/>EH Teknik Üreteci /<br/>Uyarıcı"/]
  n_MPC_01["<b>MPC-01</b><br/>SSPA Sürücü Modülü"]
  n_MPC_02["<b>MPC-02</b><br/>Konvansiyonel TWT"]
  n_MPC_03["<b>MPC-03</b><br/>Çıkış Katı"]
  n_ACT_02[/"<b>ACT-02</b><br/>TX Anteni + RF hattı"/]
  n_ACT_01 -->|"MPI-01<br/>RF giriş"| n_MPC_01
  n_MPC_01 -->|"MPI-02<br/>RF sürüş"| n_MPC_02
  n_MPC_02 -->|"MPI-03<br/>Yüksek güç RF"| n_MPC_03
  n_MPC_03 -->|"MPI-04<br/>RF çıkış (flanş)"| n_ACT_02
  n_ACT_03[/"<b>ACT-03</b><br/>28 VDC Besleme"/]
  n_MPC_04["<b>MPC-04</b><br/>EPC"]
  n_MPC_05["<b>MPC-05</b><br/>Kontrol Kartı"]
  n_ACT_03 -->|"MPI-05<br/>28 VDC besleme"| n_MPC_04
  n_MPC_04 -->|"MPI-06<br/>HV: ısıtıcı, katot, helis,<br/>kolektör, grid"| n_MPC_02
  n_MPC_04 -->|"MPI-07<br/>LV beslemeler"| n_MPC_01
  n_MPC_04 -->|"MPI-07<br/>LV beslemeler"| n_MPC_05
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_01,n_ACT_02,n_ACT_03 dis
```

#### 5.7.2 MPM fiziksel arayüzleri — Kontrol ve veri

```mermaid
flowchart LR
  n_ACT_05[/"<b>ACT-05</b><br/>RWR LRU"/]
  n_MPC_05["<b>MPC-05</b><br/>Kontrol Kartı"]
  n_ACT_01[/"<b>ACT-01</b><br/>EH Teknik Üreteci /<br/>Uyarıcı"/]
  n_ACT_06[/"<b>ACT-06</b><br/>Platform Ayrık<br/>Sinyalleri"/]
  n_MPC_01["<b>MPC-01</b><br/>SSPA Sürücü Modülü"]
  n_MPC_04["<b>MPC-04</b><br/>EPC"]
  n_MPC_03["<b>MPC-03</b><br/>Çıkış Katı"]
  n_MPC_06["<b>MPC-06</b><br/>MPM Yazılımı"]
  n_ACT_07[/"<b>ACT-07</b><br/>Bakım Personeli / Yer<br/>Destek Ekipmanı"/]
  n_ACT_05 <-->|"MPI-08<br/>Mod komutları ↔ telemetri<br/>(RS-422)"| n_MPC_05
  n_ACT_01 -->|"MPI-09<br/>Blanking (TTL)"| n_MPC_05
  n_ACT_06 -->|"MPI-10<br/>EMCON, WoW, Master Arm<br/>ayrıkları"| n_MPC_05
  n_MPC_05 -->|"MPI-11<br/>Bias, VGA, RF anahtarı,<br/>inhibit"| n_MPC_01
  n_MPC_05 <-->|"MPI-12<br/>HV açma/kesme, grid ↔<br/>gerilim/akım ölçümleri"| n_MPC_04
  n_MPC_03 -->|"MPI-13<br/>İleri/yansıyan güç<br/>dedektörleri"| n_MPC_05
  n_MPC_06 <-->|"MPI-14<br/>Yazılım Kontrol Kartı<br/>işlemcisinde çalışır"| n_MPC_05
  n_ACT_07 <-->|"MPI-15<br/>Bakım (RWR-GY üzerinden<br/>veya doğrudan)"| n_MPC_05
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_01,n_ACT_05,n_ACT_06,n_ACT_07 dis
```

#### 5.7.3 MPM fiziksel arayüzleri — Termal ve mekanik

```mermaid
flowchart LR
  n_MPC_01["<b>MPC-01</b><br/>SSPA Sürücü Modülü"]
  n_MPC_07["<b>MPC-07</b><br/>Şasi ve Termal Yapı"]
  n_MPC_02["<b>MPC-02</b><br/>Konvansiyonel TWT"]
  n_MPC_03["<b>MPC-03</b><br/>Çıkış Katı"]
  n_MPC_04["<b>MPC-04</b><br/>EPC"]
  n_MPC_05["<b>MPC-05</b><br/>Kontrol Kartı"]
  n_ACT_04[/"<b>ACT-04</b><br/>Soğutma Ortamı"/]
  n_ACT_08[/"<b>ACT-08</b><br/>Platform Yapısı / Montaj"/]
  n_MPC_01 -->|"MPI-16<br/>Isı yolu (taban plakası)"| n_MPC_07
  n_MPC_02 -->|"MPI-16<br/>Isı yolu (taban plakası)"| n_MPC_07
  n_MPC_03 -->|"MPI-16<br/>Isı yolu (taban plakası)"| n_MPC_07
  n_MPC_04 -->|"MPI-16<br/>Isı yolu (taban plakası)"| n_MPC_07
  n_MPC_05 -->|"MPI-16<br/>Isı yolu (taban plakası)"| n_MPC_07
  n_MPC_07 -->|"MPI-17<br/>Isı atımı (MPM_PA_Butceler<br/>§5)"| n_ACT_04
  n_MPC_07 <-->|"MPI-18<br/>Montaj, topraklama"| n_ACT_08
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_04,n_ACT_08 dis
```

#### 5.7.4 MPM fiziksel arayüz tablosu (MPM_PA_Arayuzler)

| Kimlik | Kaynak | Yön | Hedef | Tür | Akış |
|---|---|---|---|---|---|
| MPI-01 | ACT-01 | → | MPC-01 | RF | RF giriş |
| MPI-02 | MPC-01 | → | MPC-02 | RF | RF sürüş |
| MPI-03 | MPC-02 | → | MPC-03 | RF | Yüksek güç RF |
| MPI-04 | MPC-03 | → | ACT-02 | RF | RF çıkış (flanş) |
| MPI-05 | ACT-03 | → | MPC-04 | Güç | 28 VDC besleme |
| MPI-06 | MPC-04 | → | MPC-02 | Güç | HV: ısıtıcı, katot, helis, kolektör; grid |
| MPI-07 | MPC-04 | → | MPC-01, MPC-05 | Güç | LV beslemeler |
| MPI-08 | ACT-05 | ↔ | MPC-05 | Kontrol / veri | Mod komutları ↔ telemetri (RS-422) |
| MPI-09 | ACT-01 | → | MPC-05 | Kontrol / veri | Blanking (TTL) |
| MPI-10 | ACT-06 | → | MPC-05 | Kontrol / veri | EMCON, WoW, Master Arm ayrıkları |
| MPI-11 | MPC-05 | → | MPC-01 | Kontrol / veri | Bias, VGA, RF anahtarı, inhibit |
| MPI-12 | MPC-05 | ↔ | MPC-04 | Kontrol / veri | HV açma/kesme, grid ↔ gerilim/akım ölçümleri |
| MPI-13 | MPC-03 | → | MPC-05 | Kontrol / veri | İleri/yansıyan güç dedektörleri |
| MPI-14 | MPC-06 | ↔ | MPC-05 | Kontrol / veri | Yazılım Kontrol Kartı işlemcisinde çalışır |
| MPI-15 | ACT-07 | ↔ | MPC-05 | Kontrol / veri | Bakım (RWR-GY üzerinden veya doğrudan) |
| MPI-16 | MPC-01, MPC-02, MPC-03, MPC-04, MPC-05 | → | MPC-07 | Termal / mekanik | Isı yolu (taban plakası) |
| MPI-17 | MPC-07 | → | ACT-04 | Termal / mekanik | Isı atımı (MPM_PA_Butceler §5) |
| MPI-18 | MPC-07 | ↔ | ACT-08 | Termal / mekanik | Montaj, topraklama |

## 6. Konfigürasyon ağacı — MPM

#### 6.1 MPM fiziksel bileşenleri → alt bileşenler (konfigürasyon parçaları)

| Fiziksel bileşen | Alt bileşen | Ad | İşlev | Kritik parametre |
|---|---|---|---|---|
| MPC-01 SSPA Sürücü Modülü | SC-SSPA-01 | Giriş eşleme ve sınırlayıcı (limiter) | Giriş uyumu, aşırı giriş koruması | VSWR, hasar seviyesi |
| MPC-01 SSPA Sürücü Modülü | SC-SSPA-02 | PIN RF anahtarı | Blanking (sürücü tarafı) | İzolasyon, anahtarlama süresi |
| MPC-01 SSPA Sürücü Modülü | SC-SSPA-03 | Sabit eğimli eşitleyici | TWT sürüş eğiminin telafisi | Eğim, artık dalgalanma |
| MPC-01 SSPA Sürücü Modülü | SC-SSPA-04 | Kalibre VGA (değişken zayıflatıcı + dedektör) | Giriş seviyesi ve kazanç dağılımı telafisi | Aralık, oturma süresi |
| MPC-01 SSPA Sürücü Modülü | SC-SSPA-05 | Kazanç katları (GaAs/GaN MMIC) | Ön yükseltme | Kazanç, Psat, doğrusallık |
| MPC-01 SSPA Sürücü Modülü | SC-SSPA-06 | Bias ve sıralama devresi | Gate-önce-drain sıralaması, inhibit ile bias kesme | Kesme süresi, bastırma |
| MPC-01 SSPA Sürücü Modülü | SC-SSPA-07 | Bant kenarı filtreleri | Bant dışı kazanç düşüşü | Bastırma |
| MPC-01 SSPA Sürücü Modülü | SC-SSPA-08 | RF muhafaza | Ekranlama, ısıl bağ | Kavite rezonansı |
| MPC-02 Konvansiyonel TWT | SC-TWT-01 | Elektron tabancası (katot, ısıtıcı, shadow grid, anot) | Işın üretimi ve modülasyonu | Katot akım yoğunluğu, grid kesim gerilimi, Cgk |
| MPC-02 Konvansiyonel TWT | SC-TWT-02 | Yavaş dalga yapısı (helix, destek çubukları, sever/zayıflatıcı) | Kazanç, bant, harmonik bastırma, kararlılık | Kazanç, 2. harmonik, faz itmesi, AM/PM |
| MPC-02 Konvansiyonel TWT | SC-TWT-03 | PPM odaklama yığını | Işın odaklama | Helix intercept akımı, titreşim duyarlılığı |
| MPC-02 Konvansiyonel TWT | SC-TWT-04 | RF giriş/çıkış geçişleri ve vakum pencereleri | Eşleme, güç taşıma | VSWR, güç kapasitesi |
| MPC-02 Konvansiyonel TWT | SC-TWT-05 | 4 kademeli çökertilmiş kolektör (MDC) | Verim (enerji geri kazanımı), ısı atımı | Toplam verim, kolektör ısısı |
| MPC-02 Konvansiyonel TWT | SC-TWT-06 | Vakum zarfı, getter / iyon pompası | Vakum ömrü | Raf ve çalışma ömrü |
| MPC-02 Konvansiyonel TWT | SC-TWT-07 | HV uçları ve kapsülleme | Yüksek irtifada yalıtım | Kısmi deşarj |
| MPC-02 Konvansiyonel TWT | SC-TWT-08 | Isıl/mekanik taban (kolektör ısıl arayüzü, montaj) | Isı yolu, mekanik dayanım | Isıl direnç, rezonans |
| MPC-03 Çıkış Katı | SC-OUT-01 | Çift yönlü kuplör | İleri/yansıyan güç örnekleme | Yönlülük, kayıp |
| MPC-03 Çıkış Katı | SC-OUT-02 | İleri/yansıyan güç dedektörleri | Koruma ve telemetri | Dinamik aralık, sıcaklık kararlılığı |
| MPC-03 Çıkış Katı | SC-OUT-03 | Sabit 18,5 GHz yüksek güç LPF | Bant dışı harmonik bastırma | Bastırma, kayıp, güç |
| MPC-03 Çıkış Katı | SC-OUT-04 | Yüksek güç çıkış konnektörü / geçiş | Dış RF arayüzü | Güç kapasitesi, irtifada RF delinmesi |
| MPC-03 Çıkış Katı | SC-OUT-05 | Isıl bağ elemanları | Kayıp ısısının tabana iletimi | Isıl direnç |
| MPC-04 EPC | SC-EPC-01 | HV inverter (sabit frekans, senkron) | DC baradan HV üretimi | Verim, anahtarlama frekansı |
| MPC-04 EPC | SC-EPC-02 | HV trafo ve doğrultucu/çarpıcı yığınları (katot + 4 kolektör) | Gerilim kademeleri | Yalıtım, kayıp |
| MPC-04 EPC | SC-EPC-03 | Katot regülatörü ve çıkış filtresi | Regülasyon, dalgalanma, droop, ark enerjisi sınırı | Dalgalanma, çıkış kapasitesi |
| MPC-04 EPC | SC-EPC-04 | Isıtıcı beslemesi (katot potansiyelinde yüzen) | Katot ısıtma | Regülasyon, ani akım, izolasyon |
| MPC-04 EPC | SC-EPC-05 | Grid modülatörü (yüzen deck, izole tetik) | Işın açma/kesme | Yükselme/düşme süresi, fail-safe kesim |
| MPC-04 EPC | SC-EPC-06 | Koruma ve algılama (helix akım sensörü, ark algılama, HV kesme) | Hızlı koruma | Algılama süresi, doğruluk |
| MPC-04 EPC | SC-EPC-07 | Bleeder ağları (2 bağımsız yol) | HV deşarjı | Deşarj süresi |
| MPC-04 EPC | SC-EPC-08 | HV kapsülleme ve yalıtım | Yüksek irtifada yalıtım | Kısmi deşarj, creepage |
| MPC-04 EPC | SC-EPC-09 | Telemetri bölücüleri (Vk, kolektör akımları) | İzleme | Doğruluk |
| MPC-04 EPC | SC-LV-01 | EMI filtresi (diferansiyel + ortak mod) | İletim EMC'si | Bastırma, seri kayıp |
| MPC-04 EPC | SC-LV-02 | İnrush sınırlayıcı ve giriş korumaları | Ani akım, ters polarite, aşırı gerilim | Akım sınırı, seri direnç |
| MPC-04 EPC | SC-LV-03 | Hold-up kondansatör bankı | Kesintide kontrol beslemesi | Kullanılabilir enerji |
| MPC-04 EPC | SC-LV-04 | DC bara (MPC-04 besleme yolu) | EPC HV'ye güç aktarımı | Kayıp |
| MPC-04 EPC | SC-LV-05 | LV DC/DC dönüştürücüler | SSPA drain/gate, kontrol beslemeleri | Verim, dalgalanma |
| MPC-04 EPC | SC-LV-06 | Senkronizasyon saati | Tüm dönüştürücülerin ortak frekansı | Frekans, faz |
| MPC-05 Kontrol Kartı | SC-CTL-01 | MCU/FPGA | Mod kontrolü, zaman kritik tetik yolu | Gecikme |
| MPC-05 Kontrol Kartı | SC-CTL-02 | RS-422 alıcı-verici | RWR-GY haberleşmesi | Hız, yalıtım |
| MPC-05 Kontrol Kartı | SC-CTL-03 | Ayrık giriş arabirimleri | TX, blanking, EMCON, WoW, sahte yük | Gecikme, gürültü bağışıklığı |
| MPC-05 Kontrol Kartı | SC-CTL-04 | Programlanamaz inhibit lojiği | Emisyon emniyeti (yazılımdan bağımsız) | Gecikme, fail-safe |
| MPC-05 Kontrol Kartı | SC-CTL-05 | Donanım koruma karşılaştırıcıları | Helix akımı, yansıyan güç, aşırı sıcaklık | Algılama süresi |
| MPC-05 Kontrol Kartı | SC-CTL-06 | ADC ve ölçüm ön katı | Telemetri ölçümü | Örnekleme hızı, çözünürlük |
| MPC-05 Kontrol Kartı | SC-CTL-07 | Kalıcı bellek ve zaman sayacı | Arıza kaydı, çalışma saati | Kapasite, saklama süresi |
| MPC-05 Kontrol Kartı | SC-CTL-08 | Bağımsız watchdog | Yazılım askıda kalma tespiti | Zaman aşımı |
| MPC-06 MPM Yazılımı | SC-SW-01 | Mod/sıralama yöneticisi | Durum makinesi, ısınma ve HV sıralaması | Geçiş süreleri |
| MPC-06 MPM Yazılımı | SC-SW-02 | BIT yöneticisi | PBIT/CBIT/IBIT | Süre, kapsama |
| MPC-06 MPM Yazılımı | SC-SW-03 | Koruma yöneticisi | Yeniden deneme, foldback, kilitleme | Eşikler |
| MPC-06 MPM Yazılımı | SC-SW-04 | Telemetri ve haberleşme | RWR-GY protokolü | Gecikme, hız |
| MPC-06 MPM Yazılımı | SC-SW-05 | Arıza kaydı | Olay günlüğü | Güç kaybına dayanıklı yazma |
| MPC-07 Şasi ve Termal Yapı | SC-CHS-01 | Taban / soğuk plaka | Isı yolu, ana yapı | Isıl direnç, doğal frekans |
| MPC-07 Şasi ve Termal Yapı | SC-CHS-02 | Kapak ve EMI contası | Ekranlama | Ekranlama etkinliği |
| MPC-07 Şasi ve Termal Yapı | SC-CHS-03 | X-ışını zırhı | Personel emniyeti | Doz |
| MPC-07 Şasi ve Termal Yapı | SC-CHS-04 | Konnektör paneli (filtreli) | Dış arayüzler | Filtreleme, kör geçme |
| MPC-07 Şasi ve Termal Yapı | SC-CHS-05 | İç kablaj (RF, HV, tetik) | Bileşenler arası bağlantı | Gecikme eşleme, creepage |
| MPC-07 Şasi ve Termal Yapı | SC-CHS-06 | Montaj elemanları | LRU sök-tak, titreşim/şok dayanımı | Sök-tak süresi |
| MPC-07 Şasi ve Termal Yapı | SC-CHS-07 | Sıcaklık sensörleri (2 adet) | Taban sıcaklığı | Doğruluk |

---

Varyant farkları: [Model_Ucak_Varyantlar.md](Model_Ucak_Varyantlar.md), [Model_Ucak_Podlar.md](Model_Ucak_Podlar.md)
