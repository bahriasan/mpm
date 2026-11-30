# Arcadia modeli — MALE İHA

Bu doküman `tools/model_cizim.py IHA` ile çalışma kitaplarının model sayfalarından üretilir; elle düzenlenmez. Diyagramlar GitHub'da doğrudan görüntülenir (Mermaid).

**Yapı:** ortak model tabandan (`V0_Taban_IHA.xlsx`) bir kez çizilir. Varyantlar (V1, V2, V3, P) için yalnız tabana göre değişen model elemanları gösterilir. MPM'in yapısı bütün varyantlarda aynıdır; yalnız değerleri değişir (bkz. §6.1).

## 0. Ortak ve varyanta özgü kısımlar

| Model sayfası | V1 | V2 | V3 | P |
|---|---|---|---|---|
| OA_Varliklar | ortak | ortak | ortak | OE-01 |
| OA_Kabiliyetler | ortak | ortak | ortak | ortak |
| OA_Faaliyetler | ortak | ortak | ortak | OA-01 |
| OA_Senaryolar | ortak | ortak | ortak | ortak |
| OA_Modlar | ortak | ortak | ortak | ortak |
| LA_Fonksiyonlar | LF-05 | LF-05 | LF-02, LF-05 | LF-05, LF-09, LF-10, LF-14 |
| LA_Bilesenler | ortak | ortak | ortak | LC-04, LC-07, LC-08 |
| PA_Bilesenler | PC-05, PC-06 | PC-05, PC-06 | PC-05, PC-06 | 10 eleman |
| MPM_Aktorler | ACT-02, ACT-03, ACT-04 | ACT-02, ACT-03, ACT-04 | ACT-02, ACT-03, ACT-04 | ACT-02, ACT-03, ACT-04, ACT-08 |
| MPM_Fonksiyonlar | ortak | ortak | ortak | ortak |
| MPM_Modlar | ortak | ortak | ortak | ortak |
| MPM_LA_Fonksiyonlar | ortak | ortak | ortak | ortak |
| MPM_LA_Bilesenler | ortak | ortak | ortak | ortak |
| MPM_LA_Arayuzler | MLI-04, MLI-05, MLI-14 | MLI-04, MLI-05, MLI-14 | MLI-04, MLI-05, MLI-14 | MLI-04, MLI-05, MLI-14 |
| MPM_PA_Bilesenler | ortak | ortak | ortak | ortak |
| ALT_Bilesenler | SC-ANT-01, SC-ANT-02, SC-ANT-03 | SC-ANT-01, SC-ANT-02, SC-ANT-03 | SC-ANT-01, SC-ANT-02, SC-ANT-03, SC-ANT-04 | SC-ANT-01, SC-ANT-02, SC-ANT-03, SC-ANT-04 |

*'ortak': tabanla aynı. Değerler (güç, ısı, kütle) bu tabloda değil, §6.1'de.*

## 1. Operasyonel analiz (OA) — ortak

#### 1.1 Operasyonel varlıklar ve kabiliyetler

```mermaid
flowchart LR
  subgraph sg_oe["Operasyonel varlıklar"]
    direction TB
    n_OE_01["<b>OE-01</b><br/>Kendi İHA'mız"]
    n_OE_02["<b>OE-02</b><br/>YKİ / Operatör"]
    n_OE_03["<b>OE-03</b><br/>Tehdit radarları"]
    n_OE_04["<b>OE-04</b><br/>Dost unsurlar / Hava sahası<br/>kontrolü"]
    n_OE_05["<b>OE-05</b><br/>Bakım personeli"]
    n_OE_06["<b>OE-06</b><br/>Elektromanyetik ortam"]
    n_OE_07["<b>OE-07</b><br/>Korunan İHA paketi"]
  end
  subgraph sg_oc["Operasyonel kabiliyetler"]
    direction TB
    n_OC_01["<b>OC-01</b><br/>Radar güdümlü tehdit ortamında<br/>hayatta kalmak"]
    n_OC_02["<b>OC-02</b><br/>Kendi sensörlerini, veri bağını ve<br/>GNSS'i bozmadan karıştırma yapmak"]
    n_OC_03["<b>OC-03</b><br/>Operatör kontrolünde ve yetkili<br/>emisyon yapmak (EMCON)"]
    n_OC_04["<b>OC-04</b><br/>Görev hazırlığını ve sürekliliğini<br/>sağlamak (BIT, bakım, görev verisi<br/>güncelleme)"]
    n_OC_05["<b>OC-05</b><br/>Eşlik edilen İHA paketini radar<br/>takibinden korumak (eskort)"]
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
  direction LR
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
  n_MD_08 --> n_MD_03 : Görev verisi, YKİ komutu veya RWR tehdi…
  note right of n_MD_06 : Bakım komutu (yerde)
  note right of n_MD_07 : YKİ komutu veya görev planı, ≤ 1 s (TBR)
```

## 2. Mantıksal mimari (LA) — EH sistemi

#### 2.1 Mantıksal fonksiyonların mantıksal bileşenlere tahsisi

Varyantlarda fonksiyon tanımları (polarizasyon, pod) değişir; tahsis yapısı aynıdır (bkz. §6).

```mermaid
flowchart LR
  subgraph n_LC_01_sg["LC-01 Görev Yönetimi"]
    direction TB
    n_LF_01["<b>LF-01</b><br/>Tehdit ipucunu ve görev<br/>verisini al"]
    n_LF_02["<b>LF-02</b><br/>Karşı tedbire karar ver ve<br/>kaynak ata"]
    n_LF_07["<b>LF-07</b><br/>Modları yönet"]
    n_LF_12["<b>LF-12</b><br/>Eskort rolünü yönet"]
  end
  subgraph n_LC_02_sg["LC-02 Teknik Üretimi"]
    direction TB
    n_LF_03["<b>LF-03</b><br/>Karıştırma sinyali üret"]
  end
  subgraph n_LC_03_sg["LC-03 RF Güç Yükseltme"]
    direction TB
    n_LF_04["<b>LF-04</b><br/>RF gücü yükselt"]
  end
  subgraph n_LC_04_sg["LC-04 RF Dağıtım ve Işıma"]
    direction TB
    n_LF_05["<b>LF-05</b><br/>Yönlendir ve ışı"]
  end
  subgraph n_LC_05_sg["LC-05 Emisyon Emniyeti"]
    direction TB
    n_LF_06["<b>LF-06</b><br/>Emisyonu yetkilendir / engelle"]
  end
  subgraph n_LC_06_sg["LC-06 Sağlık İzleme"]
    direction TB
    n_LF_08["<b>LF-08</b><br/>İzle, BIT yap, raporla"]
  end
  subgraph n_LC_07_sg["LC-07 Güç Yönetimi"]
    direction TB
    n_LF_09["<b>LF-09</b><br/>Gücü şartlandır, dağıt ve izle"]
  end
  subgraph n_LC_08_sg["LC-08 Termal Yönetim"]
    direction TB
    n_LF_10["<b>LF-10</b><br/>Isıyı at"]
  end
  subgraph n_LC_09_sg["LC-09 Veri Yönetimi"]
    direction TB
    n_LF_11["<b>LF-11</b><br/>Görev verisini yükle ve kaydet"]
  end
  subgraph n_LC_10_sg["LC-10 Jammer RF Alma"]
    direction TB
    n_LF_13["<b>LF-13</b><br/>Radar sinyalini jammer için al"]
  end
  subgraph n_LC_11_sg["LC-11 Tehdit Algılama (RWR/ESM)"]
    direction TB
    n_LF_14["<b>LF-14</b><br/>Tehditleri algıla ve<br/>kimliklendir"]
  end
```

#### 2.2 Mantıksal bileşenlerin fiziksel bileşenlere tahsisi (LA → PA)

```mermaid
flowchart LR
  subgraph sg_lc["Mantıksal bileşenler (LA)"]
    direction TB
    n_LC_01["<b>LC-01</b><br/>Görev Yönetimi"]
    n_LC_02["<b>LC-02</b><br/>Teknik Üretimi"]
    n_LC_03["<b>LC-03</b><br/>RF Güç Yükseltme"]
    n_LC_04["<b>LC-04</b><br/>RF Dağıtım ve Işıma"]
    n_LC_05["<b>LC-05</b><br/>Emisyon Emniyeti"]
    n_LC_06["<b>LC-06</b><br/>Sağlık İzleme"]
    n_LC_07["<b>LC-07</b><br/>Güç Yönetimi"]
    n_LC_08["<b>LC-08</b><br/>Termal Yönetim"]
    n_LC_09["<b>LC-09</b><br/>Veri Yönetimi"]
    n_LC_10["<b>LC-10</b><br/>Jammer RF Alma"]
    n_LC_11["<b>LC-11</b><br/>Tehdit Algılama (RWR/ESM)"]
  end
  subgraph sg_pc["Fiziksel bileşenler (PA)"]
    direction TB
    n_PC_01["<b>PC-01</b><br/>RWR LRU (RWR/ESM + sistem görev<br/>yöneticisi)<br/><i>LRU</i>"]
    n_PC_02["<b>PC-02</b><br/>Jammer LRU (Teknik Üreteci/DRFM +<br/>alıcı ön katı)<br/><i>LRU</i>"]
    n_PC_03["<b>PC-03</b><br/>MPM (SSPA + TWT + EPC)<br/><i>LRU — Model 2'de CI</i>"]
    n_PC_04["<b>PC-04</b><br/>RF Anahtar (SP4T) ve Kablolama<br/><i>LRU + kablo</i>"]
    n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 2 adet: FR (+45°),<br/>FL (−45°)<br/><i>LRU</i>"]
    n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 2 adet: AR<br/>(+135°), AL (−135°)<br/><i>LRU</i>"]
    n_PC_07["<b>PC-07</b><br/>Güç Dağıtım Birimi (PDU, SSPC<br/>kanallı, izlemeli)<br/><i>LRU</i>"]
    n_PC_08["<b>PC-08</b><br/>Montaj / Soğutma Arayüzü<br/><i>Yapısal</i>"]
    n_PC_09["<b>PC-09</b><br/>Jammer RX antenleri (2 adet<br/>ön/arka, TBR)<br/><i>Gövde antenleri</i>"]
    n_PC_10["<b>PC-10</b><br/>RWR antenleri (4 adet, 360°, TBR)<br/><i>Gövde antenleri</i>"]
  end
  n_LC_01 --> n_PC_01
  n_LC_02 --> n_PC_02
  n_LC_03 --> n_PC_03
  n_LC_04 --> n_PC_04
  n_LC_04 --> n_PC_05
  n_LC_04 --> n_PC_06
  n_LC_05 --> n_PC_01
  n_LC_05 --> n_PC_03
  n_LC_06 --> n_PC_01
  n_LC_06 -.->|"tüm bileşenler"| sg_pc
  n_LC_07 --> n_PC_07
  n_LC_08 --> n_PC_08
  n_LC_08 -.->|"tüm bileşenler"| sg_pc
  n_LC_09 --> n_PC_01
  n_LC_10 --> n_PC_02
  n_LC_10 --> n_PC_09
  n_LC_11 --> n_PC_01
  n_LC_11 --> n_PC_10
```

## 3. Fiziksel mimari (PA) — EH sistemi, taban

#### 3.1 Fiziksel bileşenler ve arayüzleri

Yuvarlak kutular anten, kesik çerçeveler platform tarafı (dış) arayüzlerdir.

```mermaid
flowchart LR
  n_PC_01["<b>PC-01</b><br/>RWR LRU (RWR/ESM + sistem<br/>görev yöneticisi)<br/><i>LRU</i>"]
  n_PC_02["<b>PC-02</b><br/>Jammer LRU (Teknik<br/>Üreteci/DRFM + alıcı ön katı)<br/><i>LRU</i>"]
  n_PC_03["<b>PC-03</b><br/>MPM (SSPA + TWT + EPC)<br/><i>LRU — Model 2'de CI</i>"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SP4T) ve Kablolama<br/><i>LRU + kablo</i>"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 2 adet: FR<br/>(+45°), FL (−45°)<br/><i>LRU</i>"]
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 2 adet: AR<br/>(+135°), AL (−135°)<br/><i>LRU</i>"]
  n_PC_07["<b>PC-07</b><br/>Güç Dağıtım Birimi (PDU, SSPC<br/>kanallı, izlemeli)<br/><i>LRU</i>"]
  n_PC_08["<b>PC-08</b><br/>Montaj / Soğutma Arayüzü<br/><i>Yapısal</i>"]
  n_PC_09(["<b>PC-09</b><br/>Jammer RX antenleri (2 adet<br/>ön/arka, TBR)<br/><i>Gövde antenleri</i>"])
  n_PC_10(["<b>PC-10</b><br/>RWR antenleri (4 adet, 360°,<br/>TBR)<br/><i>Gövde antenleri</i>"])
  x__HA_g_rev_bilgisayar____YK_[/"İHA görev bilgisayarı /<br/>YKİ"/]
  x_platform_ayr_klar_[/"platform ayrıkları"/]
  x_so_utma[/"soğutma"/]
  x_Platform_28_VDC_baras_[/"Platform 28 VDC barası"/]
  x_platform__EH_g___kes__ayr___[/"platform 'EH güç kes'<br/>ayrığı"/]
  x_Platform_ECS_hava_kanal_[/"Platform ECS hava kanalı"/]
  n_PC_01 --- n_PC_10
  n_PC_01 --- x__HA_g_rev_bilgisayar____YK_
  n_PC_01 ---|"darbe işareti"| n_PC_03
  n_PC_01 ---|"veri"| n_PC_07
  n_PC_02 ---|"RX RF"| n_PC_09
  n_PC_01 ---|"komut"| n_PC_02
  n_PC_02 ---|"RF çıkış"| n_PC_03
  n_PC_02 --- n_PC_07
  n_PC_03 ---|"RF çıkış"| n_PC_04
  n_PC_03 --- n_PC_07
  n_PC_03 --- x_platform_ayr_klar_
  n_PC_03 --- x_so_utma
  n_PC_04 ---|"FR/FL/AR/AL"| n_PC_05
  n_PC_04 ---|"FR/FL/AR/AL"| n_PC_06
  n_PC_01 ---|"anahtar komutu"| n_PC_04
  n_PC_07 --- x_Platform_28_VDC_baras_
  n_PC_07 --- x_platform__EH_g___kes__ayr___
  n_PC_08 --- x_Platform_ECS_hava_kanal_
  n_PC_05 ---|"Kosit_Butcesi §2"| n_PC_09
  n_PC_06 ---|"Kosit_Butcesi §2"| n_PC_09
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class x__HA_g_rev_bilgisayar____YK_,x_platform_ayr_klar_,x_so_utma,x_Platform_28_VDC_baras_,x_platform__EH_g___kes__ayr___,x_Platform_ECS_hava_kanal_ dis
```

## 4. MPM alt sistemi — ortak (bütün varyantlarda aynı yapı)

#### 4.1 MPM bağlam diyagramı (aktörler)

```mermaid
flowchart LR
  MPM(("<b>MPM</b><br/>PC-03"))
  n_ACT_01["<b>ACT-01</b><br/>EH Teknik Üreteci / Uyarıcı<br/>(Exciter)<br/><i>SMA/TNC koaksiyel, 50 Ω</i>"]
  n_ACT_01 ---|"RF giriş"| MPM
  n_ACT_02["<b>ACT-02</b><br/>TX Anten(ler)i + RF hattı<br/><i>Dalga kılavuzu veya yüksek güç<br/>koaksiyel (TBD tip)</i>"]
  n_ACT_02 ---|"RF çıkış"| MPM
  n_ACT_03["<b>ACT-03</b><br/>Platform DC Güç Barası<br/><i>MIL-STD-704F 28 VDC (TBR, 270<br/>VDC alternatif)</i>"]
  n_ACT_03 ---|"Primer güç"| MPM
  n_ACT_04["<b>ACT-04</b><br/>Soğutma Ortamı (platform soğuk<br/>plaka veya pod hava akışı)<br/><i>İletimle soğutma tabanı</i>"]
  n_ACT_04 ---|"Termal"| MPM
  n_ACT_05["<b>ACT-05</b><br/>RWR LRU (RWR + görev<br/>yöneticisi)<br/><i>RS-422 (TBR) + ayrık hatlar</i>"]
  n_ACT_05 ---|"Kontrol/telemetri"| MPM
  n_ACT_06["<b>ACT-06</b><br/>Platform Ayrık Sinyalleri<br/><i>Ayrık (open/ground)</i>"]
  MPM ---|"Emniyet"| n_ACT_06
  n_ACT_07["<b>ACT-07</b><br/>Bakım Personeli / Yer Destek<br/>Ekipmanı<br/><i>Bakım portu (RWR-GY üzerinden<br/>veya doğrudan)</i>"]
  MPM ---|"Bakım"| n_ACT_07
  n_ACT_08["<b>ACT-08</b><br/>Platform Yapısı / Montaj<br/><i>Montaj ayakları, topraklama</i>"]
  MPM ---|"Mekanik"| n_ACT_08
  n_ACT_09["<b>ACT-09</b><br/>Eş-konumlu Alıcılar (RWR/ESM,<br/>haberleşme, GNSS)<br/><i>Işınım / iletim yoluyla</i>"]
  MPM ---|"EM (istenmeyen)"| n_ACT_09
```

#### 4.2 MPM durumları

```mermaid
stateDiagram-v2
  direction LR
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

#### 4.3 MPM mantıksal fonksiyonları → mantıksal bileşenler

```mermaid
flowchart LR
  subgraph n_MLC_01_sg["MLC-01 RF Giriş ve Sürücü Zinciri"]
    direction TB
    n_MLF_01["<b>MLF-01</b><br/>RF girişini koşullandır"]
    n_MLF_02["<b>MLF-02</b><br/>RF sinyalini ön yükselt"]
    n_MLF_05["<b>MLF-05</b><br/>RF'yi hızlı sustur"]
    n_MLF_14["<b>MLF-14</b><br/>Güç modunu ve kalibrasyonu<br/>yönet"]
  end
  subgraph n_MLC_02_sg["MLC-02 Yüksek Güç Yükseltici"]
    direction TB
    n_MLF_03["<b>MLF-03</b><br/>RF sinyalini yüksek güce<br/>yükselt"]
  end
  subgraph n_MLC_03_sg["MLC-03 Çıkış Koşullandırma"]
    direction TB
    n_MLF_04["<b>MLF-04</b><br/>Çıkışı koşullandır ve örnekle"]
  end
  subgraph n_MLC_04_sg["MLC-04 Primer Güç Koşullandırma"]
    direction TB
    n_MLF_07["<b>MLF-07</b><br/>Primer gücü koşullandır"]
  end
  subgraph n_MLC_05_sg["MLC-05 Yüksek Gerilim Üretimi ve Işın Modülasyonu"]
    direction TB
    n_MLF_08["<b>MLF-08</b><br/>Yüksek gerilim üret ve ışını<br/>modüle et"]
  end
  subgraph n_MLC_06_sg["MLC-06 Kontrol ve Sıralama"]
    direction TB
    n_MLF_09["<b>MLF-09</b><br/>Mod ve sıralamayı yönet"]
    n_MLF_12["<b>MLF-12</b><br/>Raporla ve kaydet"]
  end
  subgraph n_MLC_07_sg["MLC-07 Koruma"]
    direction TB
    n_MLF_10["<b>MLF-10</b><br/>Koru"]
  end
  subgraph n_MLC_08_sg["MLC-08 Emisyon Emniyeti (donanım)"]
    direction TB
    n_MLF_06["<b>MLF-06</b><br/>Donanım emisyon inhibiti<br/>uygula"]
  end
  subgraph n_MLC_09_sg["MLC-09 İzleme ve BIT"]
    direction TB
    n_MLF_11["<b>MLF-11</b><br/>İzle ve BIT yap"]
  end
  subgraph n_MLC_10_sg["MLC-10 Termal ve Yapısal"]
    direction TB
    n_MLF_13["<b>MLF-13</b><br/>Isıyı at ve personeli koru"]
  end
  n_MLF_05 -.-> n_MLC_05_sg
  n_MLF_14 -.-> n_MLC_06_sg
  n_MLF_14 -.-> n_MLC_09_sg
```

#### 4.4 MPM mantıksal arayüzleri

```mermaid
flowchart LR
  n_MLC_01["<b>MLC-01</b><br/>RF Giriş ve Sürücü Zinciri"]
  n_MLC_02["<b>MLC-02</b><br/>Yüksek Güç Yükseltici"]
  n_MLC_03["<b>MLC-03</b><br/>Çıkış Koşullandırma"]
  n_MLC_04["<b>MLC-04</b><br/>Primer Güç Koşullandırma"]
  n_MLC_05["<b>MLC-05</b><br/>Yüksek Gerilim Üretimi ve<br/>Işın Modülasyonu"]
  n_MLC_06["<b>MLC-06</b><br/>Kontrol ve Sıralama"]
  n_MLC_07["<b>MLC-07</b><br/>Koruma"]
  n_MLC_08["<b>MLC-08</b><br/>Emisyon Emniyeti (donanım)"]
  n_MLC_09["<b>MLC-09</b><br/>İzleme ve BIT"]
  n_MLC_10["<b>MLC-10</b><br/>Termal ve Yapısal"]
  n_ACT_01[/"<b>ACT-01</b><br/>EH Teknik Üreteci / Uyarıcı<br/>(Exciter)"/]
  n_ACT_02[/"<b>ACT-02</b><br/>TX Anten(ler)i + RF hattı"/]
  n_ACT_03[/"<b>ACT-03</b><br/>Platform DC Güç Barası"/]
  n_ACT_04[/"<b>ACT-04</b><br/>Soğutma Ortamı (platform<br/>soğuk plaka veya pod hava<br/>akışı)"/]
  n_ACT_05[/"<b>ACT-05</b><br/>RWR LRU (RWR + görev<br/>yöneticisi)"/]
  n_ACT_06[/"<b>ACT-06</b><br/>Platform Ayrık Sinyalleri"/]
  n_ACT_01 -->|"MLI-01: RF giriş 6–18 GHz, doyum 0 ±3 dBm, li…"| n_MLC_01
  n_ACT_01 -->|"MLI-02: Blanking TTL (zaman kritik tetik)"| n_MLC_06
  n_ACT_01 -->|"MLI-02: Blanking TTL (zaman kritik tetik)"| n_MLC_01
  n_ACT_01 -->|"MLI-02: Blanking TTL (zaman kritik tetik)"| n_MLC_05
  n_MLC_01 -->|"MLI-03: RF sürüş ≈ +12 dBm"| n_MLC_02
  n_MLC_02 -->|"MLI-04: RF ≥ 160 W"| n_MLC_03
  n_MLC_03 -->|"MLI-05: RF ≥ 150 W (flanş), yansıyan güç geri…"| n_ACT_02
  n_MLC_03 -->|"MLI-06: İleri/yansıyan güç dedektör çıkışları"| n_MLC_07
  n_MLC_03 -->|"MLI-06: İleri/yansıyan güç dedektör çıkışları"| n_MLC_09
  n_ACT_03 -->|"MLI-07: Primer güç"| n_MLC_04
  n_MLC_04 -->|"MLI-08: Düzenlenmiş DC bara / LV beslemeler"| n_MLC_05
  n_MLC_04 -->|"MLI-08: Düzenlenmiş DC bara / LV beslemeler"| n_MLC_01
  n_MLC_04 -->|"MLI-08: Düzenlenmiş DC bara / LV beslemeler"| n_MLC_06
  n_MLC_04 -->|"MLI-08: Düzenlenmiş DC bara / LV beslemeler"| n_MLC_09
  n_MLC_05 -->|"MLI-09: Isıtıcı, katot, helix, kolektör HV, g…"| n_MLC_02
  n_ACT_05 -->|"MLI-10: RS-422 mod komutları / telemetri ≥ 10…"| n_MLC_06
  n_ACT_06 -->|"MLI-11: EMCON hard-inhibit, WoW, Master Arm"| n_MLC_08
  n_MLC_08 -->|"MLI-12: Donanım inhibit (sürücü bias kapama +…"| n_MLC_01
  n_MLC_08 -->|"MLI-12: Donanım inhibit (sürücü bias kapama +…"| n_MLC_05
  n_MLC_07 -->|"MLI-13: Hızlı kesme komutu, olay bildirimi"| n_MLC_05
  n_MLC_07 -->|"MLI-13: Hızlı kesme komutu, olay bildirimi"| n_MLC_01
  n_MLC_07 -->|"MLI-13: Hızlı kesme komutu, olay bildirimi"| n_MLC_06
  n_MLC_02 -->|"MLI-14: Isı akışı ≈ 466 W (yayın)"| n_MLC_10
  n_MLC_02 -->|"MLI-14: Isı akışı ≈ 466 W (yayın)"| n_ACT_04
  n_MLC_05 -->|"MLI-14: Isı akışı ≈ 466 W (yayın)"| n_MLC_10
  n_MLC_05 -->|"MLI-14: Isı akışı ≈ 466 W (yayın)"| n_ACT_04
  n_MLC_04 -->|"MLI-14: Isı akışı ≈ 466 W (yayın)"| n_MLC_10
  n_MLC_04 -->|"MLI-14: Isı akışı ≈ 466 W (yayın)"| n_ACT_04
```

#### 4.5 MPM mantıksal → fiziksel bileşenler (MLC → MPC)

```mermaid
flowchart LR
  subgraph sg_mlc["MPM mantıksal bileşenleri"]
    direction TB
    n_MLC_01["<b>MLC-01</b><br/>RF Giriş ve Sürücü Zinciri"]
    n_MLC_02["<b>MLC-02</b><br/>Yüksek Güç Yükseltici"]
    n_MLC_03["<b>MLC-03</b><br/>Çıkış Koşullandırma"]
    n_MLC_04["<b>MLC-04</b><br/>Primer Güç Koşullandırma"]
    n_MLC_05["<b>MLC-05</b><br/>Yüksek Gerilim Üretimi ve<br/>Işın Modülasyonu"]
    n_MLC_06["<b>MLC-06</b><br/>Kontrol ve Sıralama"]
    n_MLC_07["<b>MLC-07</b><br/>Koruma"]
    n_MLC_08["<b>MLC-08</b><br/>Emisyon Emniyeti (donanım)"]
    n_MLC_09["<b>MLC-09</b><br/>İzleme ve BIT"]
    n_MLC_10["<b>MLC-10</b><br/>Termal ve Yapısal"]
  end
  subgraph sg_mpc["MPM fiziksel bileşenleri"]
    direction TB
    n_MPC_01["<b>MPC-01</b><br/>SSPA Sürücü Modülü<br/><i>Alt montaj (CCA + RF modül)</i>"]
    n_MPC_02["<b>MPC-02</b><br/>Mini-TWT<br/><i>Satın alınan bileşen (kritik)</i>"]
    n_MPC_03["<b>MPC-03</b><br/>Çıkış Montajı<br/><i>Alt montaj (RF)</i>"]
    n_MPC_04["<b>MPC-04</b><br/>EPC — Giriş/LV Bölümü<br/><i>Alt montaj (CCA)</i>"]
    n_MPC_05["<b>MPC-05</b><br/>EPC — HV Bölümü<br/><i>Alt montaj (kapsüllü HV)</i>"]
    n_MPC_06["<b>MPC-06</b><br/>Kontrol Kartı<br/><i>Alt montaj (CCA)</i>"]
    n_MPC_07["<b>MPC-07</b><br/>Şasi ve Termal Yapı<br/><i>Yapısal</i>"]
    n_MPC_08["<b>MPC-08</b><br/>MPM Yazılımı (CSCI)<br/><i>Yazılım konfigürasyon kalemi</i>"]
  end
  n_MLC_01 --> n_MPC_01
  n_MLC_02 --> n_MPC_02
  n_MLC_03 --> n_MPC_03
  n_MLC_04 --> n_MPC_04
  n_MLC_05 --> n_MPC_05
  n_MLC_06 --> n_MPC_06
  n_MLC_06 --> n_MPC_08
  n_MLC_07 --> n_MPC_06
  n_MLC_07 --> n_MPC_05
  n_MLC_07 --> n_MPC_08
  n_MLC_08 --> n_MPC_06
  n_MLC_09 --> n_MPC_06
  n_MLC_09 --> n_MPC_08
  n_MLC_09 --> n_MPC_03
  n_MLC_10 --> n_MPC_07
```

#### 4.6 MPM fiziksel bileşen arayüzleri

```mermaid
flowchart LR
  n_MPC_01["<b>MPC-01</b><br/>SSPA Sürücü Modülü"]
  n_MPC_02["<b>MPC-02</b><br/>Mini-TWT"]
  n_MPC_03["<b>MPC-03</b><br/>Çıkış Montajı"]
  n_MPC_04["<b>MPC-04</b><br/>EPC — Giriş/LV Bölümü"]
  n_MPC_05["<b>MPC-05</b><br/>EPC — HV Bölümü"]
  n_MPC_06["<b>MPC-06</b><br/>Kontrol Kartı"]
  n_MPC_07["<b>MPC-07</b><br/>Şasi ve Termal Yapı"]
  n_MPC_08["<b>MPC-08</b><br/>MPM Yazılımı (CSCI)"]
  x_Exciter[/"Exciter"/]
  x_RF_Anahtar[/"RF Anahtar"/]
  x_28_VDC[/"28 VDC"/]
  x_RWR_GY[/"RWR-GY"/]
  x_platform_ayr_klar_[/"platform ayrıkları"/]
  x_Platform_montaj__ve_so_utma[/"Platform montajı ve<br/>soğutma"/]
  n_MPC_01 ---|"RF giriş"| x_Exciter
  n_MPC_01 ---|"RF"| n_MPC_02
  n_MPC_01 ---|"LV"| n_MPC_04
  n_MPC_01 ---|"bias/kontrol, inhibit"| n_MPC_06
  n_MPC_02 ---|"RF çıkış"| n_MPC_03
  n_MPC_02 ---|"HV, grid"| n_MPC_05
  n_MPC_02 ---|"ısı yolu"| n_MPC_07
  n_MPC_03 ---|"dış"| x_RF_Anahtar
  n_MPC_03 ---|"dedektörler"| n_MPC_06
  n_MPC_04 ---|"dış"| x_28_VDC
  n_MPC_04 --- n_MPC_05
  n_MPC_04 --- n_MPC_06
  n_MPC_05 ---|"kontrol/telemetri"| n_MPC_06
  n_MPC_06 ---|"dış"| x_RWR_GY
  n_MPC_06 ---|"dış"| x_platform_ayr_klar_
  n_MPC_07 ---|"dış"| x_Platform_montaj__ve_so_utma
  n_MPC_06 --- n_MPC_08
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class x_Exciter,x_RF_Anahtar,x_28_VDC,x_RWR_GY,x_platform_ayr_klar_,x_Platform_montaj__ve_so_utma dis
```

## 5. Konfigürasyon ağacı — MPM (ortak)

#### 5.1 MPM fiziksel bileşenleri → alt bileşenler (konfigürasyon parçaları)

```mermaid
flowchart LR
  kok(["<b>MPM (PC-03)</b>"])
  subgraph n_MPC_02_sg["MPC-02 Mini-TWT"]
    direction TB
    n_SC_TWT_01["<b>SC-TWT-01</b><br/>Elektron tabancası (katot,<br/>ısıtıcı, shadow grid, anot)<br/><i>Katot akım yoğunluğu, grid<br/>kesim gerilimi, Cgk</i>"]
    n_SC_TWT_02["<b>SC-TWT-02</b><br/>Yavaş dalga yapısı (helix,<br/>destek çubukları,<br/>sever/zayıflatıcı)<br/><i>Kazanç, 2. harmonik, faz<br/>itmesi, AM/PM</i>"]
    n_SC_TWT_03["<b>SC-TWT-03</b><br/>PPM odaklama yığını<br/><i>Helix intercept akımı,<br/>titreşim duyarlılığı</i>"]
    n_SC_TWT_04["<b>SC-TWT-04</b><br/>RF giriş/çıkış geçişleri ve<br/>vakum pencereleri<br/><i>VSWR, güç kapasitesi</i>"]
    n_SC_TWT_05["<b>SC-TWT-05</b><br/>4 kademeli çökertilmiş<br/>kolektör (MDC)<br/><i>Toplam verim, kolektör ısısı</i>"]
    n_SC_TWT_06["<b>SC-TWT-06</b><br/>Vakum zarfı, getter / iyon<br/>pompası<br/><i>Raf ve çalışma ömrü</i>"]
    n_SC_TWT_07["<b>SC-TWT-07</b><br/>HV uçları ve kapsülleme<br/><i>Kısmi deşarj</i>"]
    n_SC_TWT_08["<b>SC-TWT-08</b><br/>Isıl/mekanik taban (kolektör<br/>ısıl arayüzü, montaj)<br/><i>Isıl direnç, rezonans</i>"]
  end
  kok --> n_MPC_02_sg
  subgraph n_MPC_05_sg["MPC-05 EPC — HV Bölümü"]
    direction TB
    n_SC_EPC_01["<b>SC-EPC-01</b><br/>HV inverter (sabit frekans,<br/>senkron)<br/><i>Verim, anahtarlama frekansı</i>"]
    n_SC_EPC_02["<b>SC-EPC-02</b><br/>HV trafo ve doğrultucu/çarpıcı<br/>yığınları (katot + 4 kolektör)<br/><i>Yalıtım, kayıp</i>"]
    n_SC_EPC_03["<b>SC-EPC-03</b><br/>Katot regülatörü ve çıkış<br/>filtresi<br/><i>Dalgalanma, çıkış kapasitesi</i>"]
    n_SC_EPC_04["<b>SC-EPC-04</b><br/>Isıtıcı beslemesi (katot<br/>potansiyelinde yüzen)<br/><i>Regülasyon, ani akım,<br/>izolasyon</i>"]
    n_SC_EPC_05["<b>SC-EPC-05</b><br/>Grid modülatörü (yüzen deck,<br/>izole tetik)<br/><i>Yükselme/düşme süresi,<br/>fail-safe kesim</i>"]
    n_SC_EPC_06["<b>SC-EPC-06</b><br/>Koruma ve algılama (helix akım<br/>sensörü, ark algılama, HV<br/>kesme)<br/><i>Algılama süresi, doğruluk</i>"]
    n_SC_EPC_07["<b>SC-EPC-07</b><br/>Bleeder ağları (2 bağımsız<br/>yol)<br/><i>Deşarj süresi</i>"]
    n_SC_EPC_08["<b>SC-EPC-08</b><br/>HV kapsülleme ve yalıtım<br/><i>Kısmi deşarj, creepage</i>"]
    n_SC_EPC_09["<b>SC-EPC-09</b><br/>Telemetri bölücüleri (Vk,<br/>kolektör akımları)<br/><i>Doğruluk</i>"]
  end
  kok --> n_MPC_05_sg
  subgraph n_MPC_01_sg["MPC-01 SSPA Sürücü Modülü"]
    direction TB
    n_SC_SSPA_01["<b>SC-SSPA-01</b><br/>Giriş eşleme ve sınırlayıcı<br/>(limiter)<br/><i>VSWR, hasar seviyesi</i>"]
    n_SC_SSPA_02["<b>SC-SSPA-02</b><br/>PIN RF anahtarı<br/><i>İzolasyon, anahtarlama süresi</i>"]
    n_SC_SSPA_03["<b>SC-SSPA-03</b><br/>Sabit eğimli eşitleyici<br/><i>Eğim, artık dalgalanma</i>"]
    n_SC_SSPA_04["<b>SC-SSPA-04</b><br/>Kalibre VGA (değişken<br/>zayıflatıcı + dedektör)<br/><i>Aralık, oturma süresi</i>"]
    n_SC_SSPA_05["<b>SC-SSPA-05</b><br/>Kazanç katları (GaAs/GaN MMIC)<br/><i>Kazanç, Psat, doğrusallık</i>"]
    n_SC_SSPA_06["<b>SC-SSPA-06</b><br/>Bias ve sıralama devresi<br/><i>Kesme süresi, bastırma</i>"]
    n_SC_SSPA_07["<b>SC-SSPA-07</b><br/>Bant kenarı filtreleri<br/><i>Bastırma</i>"]
    n_SC_SSPA_08["<b>SC-SSPA-08</b><br/>RF muhafaza<br/><i>Kavite rezonansı</i>"]
  end
  kok --> n_MPC_01_sg
  subgraph n_MPC_03_sg["MPC-03 Çıkış Montajı"]
    direction TB
    n_SC_OUT_01["<b>SC-OUT-01</b><br/>Çift yönlü kuplör<br/><i>Yönlülük, kayıp</i>"]
    n_SC_OUT_02["<b>SC-OUT-02</b><br/>İleri/yansıyan güç<br/>dedektörleri<br/><i>Dinamik aralık, sıcaklık<br/>kararlılığı</i>"]
    n_SC_OUT_03["<b>SC-OUT-03</b><br/>Sabit 18,5 GHz yüksek güç LPF<br/><i>Bastırma, kayıp, güç</i>"]
    n_SC_OUT_04["<b>SC-OUT-04</b><br/>Yüksek güç çıkış konnektörü /<br/>geçiş<br/><i>Güç kapasitesi, irtifada RF<br/>delinmesi</i>"]
    n_SC_OUT_05["<b>SC-OUT-05</b><br/>Isıl bağ elemanları<br/><i>Isıl direnç</i>"]
  end
  kok --> n_MPC_03_sg
  subgraph n_MPC_04_sg["MPC-04 EPC — Giriş/LV Bölümü"]
    direction TB
    n_SC_LV_01["<b>SC-LV-01</b><br/>EMI filtresi (diferansiyel +<br/>ortak mod)<br/><i>Bastırma, seri kayıp</i>"]
    n_SC_LV_02["<b>SC-LV-02</b><br/>İnrush sınırlayıcı ve giriş<br/>korumaları<br/><i>Akım sınırı, seri direnç</i>"]
    n_SC_LV_03["<b>SC-LV-03</b><br/>Hold-up kondansatör bankı<br/><i>Kullanılabilir enerji</i>"]
    n_SC_LV_04["<b>SC-LV-04</b><br/>DC bara (MPC-05 besleme yolu)<br/><i>Kayıp</i>"]
    n_SC_LV_05["<b>SC-LV-05</b><br/>LV DC/DC dönüştürücüler<br/><i>Verim, dalgalanma</i>"]
    n_SC_LV_06["<b>SC-LV-06</b><br/>Senkronizasyon saati<br/><i>Frekans, faz</i>"]
  end
  kok --> n_MPC_04_sg
  subgraph n_MPC_06_sg["MPC-06 Kontrol Kartı"]
    direction TB
    n_SC_CTL_01["<b>SC-CTL-01</b><br/>MCU/FPGA<br/><i>Gecikme</i>"]
    n_SC_CTL_02["<b>SC-CTL-02</b><br/>RS-422 alıcı-verici<br/><i>Hız, yalıtım</i>"]
    n_SC_CTL_03["<b>SC-CTL-03</b><br/>Ayrık giriş arabirimleri<br/><i>Gecikme, gürültü bağışıklığı</i>"]
    n_SC_CTL_04["<b>SC-CTL-04</b><br/>Programlanamaz inhibit lojiği<br/><i>Gecikme, fail-safe</i>"]
    n_SC_CTL_05["<b>SC-CTL-05</b><br/>Donanım koruma<br/>karşılaştırıcıları<br/><i>Algılama süresi</i>"]
    n_SC_CTL_06["<b>SC-CTL-06</b><br/>ADC ve sinyal koşullandırma<br/><i>Örnekleme hızı, çözünürlük</i>"]
    n_SC_CTL_07["<b>SC-CTL-07</b><br/>Kalıcı bellek ve zaman sayacı<br/><i>Kapasite, saklama süresi</i>"]
    n_SC_CTL_08["<b>SC-CTL-08</b><br/>Bağımsız watchdog<br/><i>Zaman aşımı</i>"]
  end
  kok --> n_MPC_06_sg
  subgraph n_MPC_07_sg["MPC-07 Şasi ve Termal Yapı"]
    direction TB
    n_SC_CHS_01["<b>SC-CHS-01</b><br/>Taban / soğuk plaka<br/><i>Isıl direnç, doğal frekans</i>"]
    n_SC_CHS_02["<b>SC-CHS-02</b><br/>Kapak ve EMI contası<br/><i>Ekranlama etkinliği</i>"]
    n_SC_CHS_03["<b>SC-CHS-03</b><br/>X-ışını zırhı<br/><i>Doz</i>"]
    n_SC_CHS_04["<b>SC-CHS-04</b><br/>Konnektör paneli (filtreli)<br/><i>Filtreleme, kör geçme</i>"]
    n_SC_CHS_05["<b>SC-CHS-05</b><br/>İç kablaj (RF, HV, tetik)<br/><i>Gecikme eşleme, creepage</i>"]
    n_SC_CHS_06["<b>SC-CHS-06</b><br/>Montaj elemanları<br/><i>Sök-tak süresi</i>"]
    n_SC_CHS_07["<b>SC-CHS-07</b><br/>Sıcaklık sensörleri (2 adet)<br/><i>Doğruluk</i>"]
  end
  kok --> n_MPC_07_sg
  subgraph n_MPC_08_sg["MPC-08 MPM Yazılımı (CSCI)"]
    direction TB
    n_SC_SW_01["<b>SC-SW-01</b><br/>Mod/sıralama yöneticisi<br/><i>Geçiş süreleri</i>"]
    n_SC_SW_02["<b>SC-SW-02</b><br/>BIT yöneticisi<br/><i>Süre, kapsama</i>"]
    n_SC_SW_03["<b>SC-SW-03</b><br/>Koruma yöneticisi<br/><i>Eşikler</i>"]
    n_SC_SW_04["<b>SC-SW-04</b><br/>Telemetri ve haberleşme<br/><i>Gecikme, hız</i>"]
    n_SC_SW_05["<b>SC-SW-05</b><br/>Arıza kaydı<br/><i>Güç kaybına dayanıklı yazma</i>"]
  end
  kok --> n_MPC_08_sg
```

## 6. Varyant farkları

### 6.1 Değerler (yapı aynı, değerler varyanta göre)

| Gereksinim | V0 | V1 | V2 | V3 | P |
|---|---|---|---|---|---|
| MPM çıkışı (EHS-PA-002) | ≥ 150 W | ≥ 160 W | ≥ 185 W | ≥ 120 W | ≥ 135 W |
| MPM giriş gücü limiti (EHS-PA-013) | ≤ 620 / ≤ 120 W | ≤ 660 / ≤ 120 W | ≤ 755 / ≤ 120 W | ≤ 505 / ≤ 120 W | ≤ 560 / ≤ 120 W |
| MPM ısısı (EHS-PA-021) | ≈ 466 W | ≈ 494 W | ≈ 566 W | ≈ 380 W | ≈ 423 W |
| MPM kütlesi (EHS-PA-018) | ≤ 4,5 kg | ≤ 4,7 kg | ≤ 5,1 kg | ≤ 4,2 kg | ≤ 4,3 kg |
| Ani akım (MPM-SA-087) | ≤ 45 A; ≤ 10 ms | ≤ 48 A; ≤ 10 ms | ≤ 54 A; ≤ 10 ms | ≤ 37 A; ≤ 10 ms | ≤ 40 A; ≤ 10 ms |
| Lineer kazanç (EHS-PA-106) | ≥ 56 dB; ≥ 20 dB ayar; ≥ 50 dB | ≥ 56,3 dB; ≥ 20 dB ayar; ≥ 50 dB | ≥ 56,9 dB; ≥ 20 dB ayar; ≥ 50 dB | ≥ 55,0 dB; ≥ 20 dB ayar; ≥ 50 dB | ≥ 55,5 dB; ≥ 20 dB ayar; ≥ 50 dB |
| RF yolu (anahtar + kablo) (EHS-PA-033) | ≤ 1,5 dB; ≥ 200 W | ≤ 1,5 dB; ≥ 200 W | ≤ 1,5 dB; ≥ 250 W | ≤ 1,5 dB; ≥ 160 W | ≤ 0,8 dB; ≥ 170 W |
| TX anten (EHS-PA-037) | 4 × 1,0 kg; 50.000 h | 4 × 2,02 kg; 50.000 h | 4 × 2,27 kg; 50.000 h | 4 × 2,20 kg; 50.000 h | 2 × 2,02 kg; 50.000 h |

### 6.2 V1 — `V1_QuadRidge_EgikTekPort.xlsx`

*V1 — AS-48461-07 tek port (diğer port sonlandırılmış), ±45° eğik montaj; hazır parçalar*

#### 6.2.1 TX anten konfigürasyonu (V1)

Yalnız TX anten bileşeni ve konfigürasyon parçaları tabandan farklı; geri kalan PA §3'teki gibi.

```mermaid
flowchart LR
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SP4T) ve<br/>Kablolama"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 2 adet: FR (30°),<br/>FL (330°), AS-48461-07 quad-ridge<br/>horn, tek port (diğer port 50 Ω<br/>yükte), ±45° eğik"]
  n_PC_04 -->|RF| n_PC_05
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 2 adet: AR<br/>(150°), AL (210°), AS-48461-07<br/>quad-ridge horn, tek port (diğer<br/>port 50 Ω yükte), ±45° eğik"]
  n_PC_04 -->|RF| n_PC_06
  subgraph sg_cfg["V1: her TX antenin konfigürasyon parçaları"]
    direction TB
    n_SC_ANT_01["<b>SC-ANT-01</b><br/>AS-48461-07 quad-ridge horn,<br/>port A (±45° eğik montaj)<br/><i>≥ 11,5 dBi, 200 W CW/port</i>"]
    n_SC_ANT_02["<b>SC-ANT-02</b><br/>50 Ω sonlandırma yükü (port B)<br/><i>≥ 5 W CW</i>"]
    n_SC_ANT_03["<b>SC-ANT-03</b><br/>Döner montaj flanşı (45°<br/>adımlı)<br/><i>±45°</i>"]
  end
  n_PC_05 --> sg_cfg
  n_PC_06 --> sg_cfg
```

#### 6.2.x Model fark tablosu (V1 − V0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ±45° eğik doğrusal polarizasyon ile ışınması |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 2 adet: FR (30°), FL (330°); AS-48461-07 quad-ridge horn, tek port (diğer port 50 Ω yükte), ±4… |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 2 adet: AR (150°), AL (210°); AS-48461-07 quad-ridge horn, tek port (diğer port 50 Ω yükte),… |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥150 W CW (TBR); yansıyan güç MPM'e döner | ≥160 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤620 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤660 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ~300 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 494 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 160 W | RF ≥ 180 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 150 W (flanş); yansıyan güç geri döner | RF ≥ 160 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-14 | Akış | Isı akışı ≈ 466 W (yayın) | Isı akışı ≈ 494 W (yayın) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, port A (±45° eğik montaj) · Işıma, eğik doğrusal polarizasyon · ≥ 11,… |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · 50 Ω sonlandırma yükü (port B) · Kullanılmayan portun sonlandırılması · ≥ 5 W CW |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · Döner montaj flanşı (45° adımlı) · Eğik montaj açısı · ±45° |

### 6.3 V2 — `V2_QuadRidge_Dairesel_Hibrit.xlsx`

*V2 — AS-48461-07 iki port + özel geliştirilecek yüksek güçlü 90° hibrit, dairesel polarizasyon*

#### 6.3.1 TX anten konfigürasyonu (V2)

Yalnız TX anten bileşeni ve konfigürasyon parçaları tabandan farklı; geri kalan PA §3'teki gibi.

```mermaid
flowchart LR
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SP4T) ve<br/>Kablolama"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 2 adet: FR (30°),<br/>FL (330°), AS-48461-07 quad-ridge<br/>horn, iki port + 90° hibrit"]
  n_PC_04 -->|RF| n_PC_05
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 2 adet: AR<br/>(150°), AL (210°), AS-48461-07<br/>quad-ridge horn, iki port + 90°<br/>hibrit"]
  n_PC_04 -->|RF| n_PC_06
  subgraph sg_cfg["V2: her TX antenin konfigürasyon parçaları"]
    direction TB
    n_SC_ANT_01["<b>SC-ANT-01</b><br/>AS-48461-07 quad-ridge horn, H<br/>ve V portları<br/><i>200 W CW/port, port izleme<br/>±1,5 dB / ±17°</i>"]
    n_SC_ANT_02["<b>SC-ANT-02</b><br/>Yüksek güçlü 90° hibrit (özel<br/>geliştirme)<br/><i>≥ 250 W CW, ≤ 0,6 dB, ±0,5 dB<br/>/ ±5°</i>"]
    n_SC_ANT_03["<b>SC-ANT-03</b><br/>50 Ω yük (hibritin izole<br/>portu)<br/><i>Yansıyan güç (TBR)</i>"]
  end
  n_PC_05 --> sg_cfg
  n_PC_06 --> sg_cfg
```

#### 6.3.x Model fark tablosu (V2 − V0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve dairesel polarizasyon (90° hibrit) ile ışınma… |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 2 adet: FR (30°), FL (330°); AS-48461-07 quad-ridge horn, iki port + 90° hibrit |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 2 adet: AR (150°), AL (210°); AS-48461-07 quad-ridge horn, iki port + 90° hibrit |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥150 W CW (TBR); yansıyan güç MPM'e döner | ≥185 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤620 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤755 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ~300 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 566 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 160 W | RF ≥ 208 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 150 W (flanş); yansıyan güç geri döner | RF ≥ 185 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-14 | Akış | Isı akışı ≈ 466 W (yayın) | Isı akışı ≈ 566 W (yayın) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, H ve V portları · Işıma (iki ortogonal port) · 200 W CW/port; port iz… |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · Yüksek güçlü 90° hibrit (özel geliştirme) · İki portu 90° fazla besleyerek dairesel polarizasyon ·… |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · 50 Ω yük (hibritin izole portu) · Ters el yansımasının sönümlenmesi · Yansıyan güç (TBR) |

### 6.4 V3 — `V3_QuadRidge_HV_Anahtar.xlsx`

*V3 — AS-48461-07 iki port + hazır yüksek güçlü SPDT anahtar, polarizasyon (H/V) tehdide göre seçilir*

#### 6.4.1 TX anten konfigürasyonu (V3)

Yalnız TX anten bileşeni ve konfigürasyon parçaları tabandan farklı; geri kalan PA §3'teki gibi.

```mermaid
flowchart LR
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SP4T) ve<br/>Kablolama"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 2 adet: FR (30°),<br/>FL (330°), AS-48461-07 quad-ridge<br/>horn, iki port + SPDT polarizasyon<br/>anahtarı"]
  n_PC_04 -->|RF| n_PC_05
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 2 adet: AR<br/>(150°), AL (210°), AS-48461-07<br/>quad-ridge horn, iki port + SPDT<br/>polarizasyon anahtarı"]
  n_PC_04 -->|RF| n_PC_06
  subgraph sg_cfg["V3: her TX antenin konfigürasyon parçaları"]
    direction TB
    n_SC_ANT_01["<b>SC-ANT-01</b><br/>AS-48461-07 quad-ridge horn, H<br/>ve V portları<br/><i>200 W CW/port, portlar arası ≥<br/>25 dB</i>"]
    n_SC_ANT_02["<b>SC-ANT-02</b><br/>Yüksek güçlü SPDT polarizasyon<br/>anahtarı<br/><i>≥ 160 W CW, ≤ 0,5 dB, ≤ 20 ms</i>"]
    n_SC_ANT_03["<b>SC-ANT-03</b><br/>50 Ω yük (seçilmeyen port)<br/><i>≥ 5 W CW</i>"]
    n_SC_ANT_04["<b>SC-ANT-04</b><br/>Anahtar sürücüsü ve komut<br/>hattı<br/><i>≤ 20 ms</i>"]
  end
  n_PC_05 --> sg_cfg
  n_PC_06 --> sg_cfg
  n_PC_01["<b>PC-01</b><br/>RWR LRU (RWR/ESM + sistem<br/>görev yöneticisi)"]
  n_PC_01 -.->|"polarizasyon komutu"| n_SC_ANT_04
```

#### 6.4.x Model fark tablosu (V3 − V0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| LA_Fonksiyonlar | LF-02 | Açıklama | Teknik seçimi, ≥4 tehdit için zaman/frekans/sektör kaynağı atama | Teknik seçimi, ≥4 tehdit için zaman/frekans/sektör kaynağı atama; tehdit polarizasyonuna göre TX polarizasyon… |
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve H/V seçilebilir doğrusal polarizasyon ile ışı… |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 2 adet: FR (30°), FL (330°); AS-48461-07 quad-ridge horn, iki port + SPDT polarizasyon anahtarı |
| PA_Bilesenler | PC-05 | Arayüzler | RF Anahtar | RF Anahtar; PC-01 RWR-GY (polarizasyon anahtarı komutu) |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 2 adet: AR (150°), AL (210°); AS-48461-07 quad-ridge horn, iki port + SPDT polarizasyon anah… |
| PA_Bilesenler | PC-06 | Arayüzler | RF Anahtar | RF Anahtar; PC-01 RWR-GY (polarizasyon anahtarı komutu) |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥150 W CW (TBR); yansıyan güç MPM'e döner | ≥120 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤620 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤505 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ~300 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 380 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 160 W | RF ≥ 135 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 150 W (flanş); yansıyan güç geri döner | RF ≥ 120 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-14 | Akış | Isı akışı ≈ 466 W (yayın) | Isı akışı ≈ 380 W (yayın) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, H ve V portları · Işıma (seçilen port) · 200 W CW/port; portlar arası… |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · Yüksek güçlü SPDT polarizasyon anahtarı · H veya V portunu seçme · ≥ 160 W CW; ≤ 0,5 dB; ≤ 20 ms |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · 50 Ω yük (seçilmeyen port) · Seçilmeyen portun sonlandırılması · ≥ 5 W CW |
| ALT_Bilesenler | SC-ANT-04 | eklendi |  | PC-05/06 · Anahtar sürücüsü ve komut hattı · RWR-GY polarizasyon komutunun uygulanması · ≤ 20 ms |

### 6.5 P — `P_Pod_OnArka.xlsx`

*P — Pod: burun ve kuyrukta 1'er AS-48461-07 (tek port, ±45° eğik), SPDT, 270 VDC pylon beslemesi, ram hava + fan soğutma*

#### 6.5.1 Fiziksel mimari (P)

Mimari tabandan farklı; bütün fiziksel bileşenler yeniden çizildi.

```mermaid
flowchart LR
  n_PC_01["<b>PC-01</b><br/>RWR LRM (RWR/ESM + sistem<br/>görev yöneticisi, 2 kanal<br/>ön/arka)<br/><i>LRM (pod içinde)</i>"]
  n_PC_02["<b>PC-02</b><br/>Jammer LRU (Teknik<br/>Üreteci/DRFM + alıcı ön katı)<br/><i>LRM (pod içinde)</i>"]
  n_PC_03["<b>PC-03</b><br/>MPM (SSPA + TWT + EPC)<br/><i>LRM (pod içinde) — Model 2'de<br/>CI</i>"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SPDT) ve kısa<br/>kablolama<br/><i>LRM (pod içinde)</i>"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 1 adet (burun<br/>radomu, 0°, −5° depresyon<br/>TBR), AS-48461-07 quad-ridge<br/>horn,…<br/><i>LRM (pod içinde)</i>"]
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 1 adet<br/>(kuyruk radomu, 180°, −5°<br/>depresyon TBR), AS-48461-07<br/>quad-ridge…<br/><i>LRM (pod içinde)</i>"]
  n_PC_07["<b>PC-07</b><br/>Pod güç modülü (270 VDC → 28<br/>VDC, %92, SSPC kanallı,<br/>izlemeli)<br/><i>LRM (pod içinde)</i>"]
  n_PC_08["<b>PC-08</b><br/>Pod yapısı: gövde,<br/>burun/kuyruk radomları, askı<br/>kulakları, ram hava girişi ve<br/>fanlar<br/><i>Aracı seviyesinde tek LRU<br/>(yapı)</i>"]
  n_PC_09["<b>PC-09</b><br/>Jammer RX antenleri (2 adet<br/>ön/arka, pod içinde, TBR)<br/><i>LRM (pod içinde)</i>"]
  n_PC_10["<b>PC-10</b><br/>RWR antenleri (2 adet ön/arka,<br/>her biri ±60°, TBR)<br/><i>LRM (pod içinde)</i>"]
  x__HA_g_rev_bilgisayar____YK_[/"İHA görev bilgisayarı /<br/>YKİ"/]
  x_platform_ayr_klar_[/"platform ayrıkları"/]
  x_so_utma[/"soğutma"/]
  x_Pylon_270_VDC[/"Pylon 270 VDC"/]
  x_platform__EH_g___kes__ayr___[/"platform 'EH güç kes'<br/>ayrığı"/]
  x_Platform_pylonu[/"Platform pylonu"/]
  x_ram_hava[/"ram hava"/]
  n_PC_01 --- n_PC_10
  n_PC_01 ---|"pylon umbilikali üzerinden"| x__HA_g_rev_bilgisayar____YK_
  n_PC_01 ---|"darbe işareti"| n_PC_03
  n_PC_01 ---|"veri"| n_PC_07
  n_PC_02 ---|"RX RF"| n_PC_09
  n_PC_01 ---|"komut"| n_PC_02
  n_PC_02 ---|"RF çıkış"| n_PC_03
  n_PC_02 --- n_PC_07
  n_PC_03 ---|"RF çıkış"| n_PC_04
  n_PC_03 --- n_PC_07
  n_PC_03 --- x_platform_ayr_klar_
  n_PC_03 --- x_so_utma
  n_PC_04 ---|"ön/arka"| n_PC_05
  n_PC_04 ---|"ön/arka"| n_PC_06
  n_PC_01 ---|"anahtar komutu"| n_PC_04
  n_PC_07 ---|"MIL-STD-1760 sınıfı umbilikal…"| x_Pylon_270_VDC
  n_PC_07 --- x_platform__EH_g___kes__ayr___
  n_PC_08 ---|"askı, sway-brace, umbilikal"| x_Platform_pylonu
  n_PC_08 --- x_ram_hava
  n_PC_05 ---|"Kosit_Butcesi §2"| n_PC_09
  n_PC_06 ---|"Kosit_Butcesi §2"| n_PC_09
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class x__HA_g_rev_bilgisayar____YK_,x_platform_ayr_klar_,x_so_utma,x_Pylon_270_VDC,x_platform__EH_g___kes__ayr___,x_Platform_pylonu,x_ram_hava dis
```

#### 6.5.2 LA → PA tahsisi (P)

```mermaid
flowchart LR
  subgraph sg_lc["Mantıksal bileşenler (LA)"]
    direction TB
    n_LC_01["<b>LC-01</b><br/>Görev Yönetimi"]
    n_LC_02["<b>LC-02</b><br/>Teknik Üretimi"]
    n_LC_03["<b>LC-03</b><br/>RF Güç Yükseltme"]
    n_LC_04["<b>LC-04</b><br/>RF Dağıtım ve Işıma"]
    n_LC_05["<b>LC-05</b><br/>Emisyon Emniyeti"]
    n_LC_06["<b>LC-06</b><br/>Sağlık İzleme"]
    n_LC_07["<b>LC-07</b><br/>Güç Yönetimi"]
    n_LC_08["<b>LC-08</b><br/>Termal Yönetim"]
    n_LC_09["<b>LC-09</b><br/>Veri Yönetimi"]
    n_LC_10["<b>LC-10</b><br/>Jammer RF Alma"]
    n_LC_11["<b>LC-11</b><br/>Tehdit Algılama (RWR/ESM)"]
  end
  subgraph sg_pc["Fiziksel bileşenler (PA)"]
    direction TB
    n_PC_01["<b>PC-01</b><br/>RWR LRM (RWR/ESM + sistem görev<br/>yöneticisi, 2 kanal ön/arka)<br/><i>LRM (pod içinde)</i>"]
    n_PC_02["<b>PC-02</b><br/>Jammer LRU (Teknik Üreteci/DRFM +<br/>alıcı ön katı)<br/><i>LRM (pod içinde)</i>"]
    n_PC_03["<b>PC-03</b><br/>MPM (SSPA + TWT + EPC)<br/><i>LRM (pod içinde) — Model 2'de CI</i>"]
    n_PC_04["<b>PC-04</b><br/>RF Anahtar (SPDT) ve kısa<br/>kablolama<br/><i>LRM (pod içinde)</i>"]
    n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 1 adet (burun<br/>radomu, 0°, −5° depresyon TBR),<br/>AS-48461-07 quad-ridge horn,…<br/><i>LRM (pod içinde)</i>"]
    n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 1 adet (kuyruk<br/>radomu, 180°, −5° depresyon TBR),<br/>AS-48461-07 quad-ridge…<br/><i>LRM (pod içinde)</i>"]
    n_PC_07["<b>PC-07</b><br/>Pod güç modülü (270 VDC → 28 VDC,<br/>%92, SSPC kanallı, izlemeli)<br/><i>LRM (pod içinde)</i>"]
    n_PC_08["<b>PC-08</b><br/>Pod yapısı: gövde, burun/kuyruk<br/>radomları, askı kulakları, ram<br/>hava girişi ve fanlar<br/><i>Aracı seviyesinde tek LRU (yapı)</i>"]
    n_PC_09["<b>PC-09</b><br/>Jammer RX antenleri (2 adet<br/>ön/arka, pod içinde, TBR)<br/><i>LRM (pod içinde)</i>"]
    n_PC_10["<b>PC-10</b><br/>RWR antenleri (2 adet ön/arka, her<br/>biri ±60°, TBR)<br/><i>LRM (pod içinde)</i>"]
  end
  n_LC_01 --> n_PC_01
  n_LC_02 --> n_PC_02
  n_LC_03 --> n_PC_03
  n_LC_04 --> n_PC_04
  n_LC_04 --> n_PC_05
  n_LC_04 --> n_PC_06
  n_LC_05 --> n_PC_01
  n_LC_05 --> n_PC_03
  n_LC_06 --> n_PC_01
  n_LC_06 -.->|"tüm bileşenler"| sg_pc
  n_LC_07 --> n_PC_07
  n_LC_08 --> n_PC_08
  n_LC_08 -.->|"tüm bileşenler"| sg_pc
  n_LC_09 --> n_PC_01
  n_LC_10 --> n_PC_02
  n_LC_10 --> n_PC_09
  n_LC_11 --> n_PC_01
  n_LC_11 --> n_PC_10
```

#### 6.5.3 TX anten konfigürasyonu (P)

```mermaid
flowchart LR
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SPDT) ve kısa<br/>kablolama"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 1 adet (burun<br/>radomu, 0°, −5° depresyon TBR),<br/>AS-48461-07 quad-ridge horn, tek<br/>port (diğer port 50 Ω yük…"]
  n_PC_04 -->|RF| n_PC_05
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 1 adet (kuyruk<br/>radomu, 180°, −5° depresyon TBR),<br/>AS-48461-07 quad-ridge horn, tek<br/>port (diğer port 50…"]
  n_PC_04 -->|RF| n_PC_06
  subgraph sg_cfg["P: her TX antenin konfigürasyon parçaları"]
    direction TB
    n_SC_ANT_01["<b>SC-ANT-01</b><br/>AS-48461-07 quad-ridge horn,<br/>port A (±45° eğik montaj)<br/><i>≥ 11,5 dBi, 200 W CW/port</i>"]
    n_SC_ANT_02["<b>SC-ANT-02</b><br/>50 Ω sonlandırma yükü (port B)<br/><i>≥ 5 W CW</i>"]
    n_SC_ANT_03["<b>SC-ANT-03</b><br/>Döner montaj flanşı (45°<br/>adımlı, −5° depresyon)<br/><i>±45°, −5° (TBR)</i>"]
    n_SC_ANT_04["<b>SC-ANT-04</b><br/>Radom (burun / kuyruk)<br/><i>≤ 0,5 dB @ 18 GHz (TBR)</i>"]
  end
  n_PC_05 --> sg_cfg
  n_PC_06 --> sg_cfg
```

#### 6.5.x Model fark tablosu (P − V0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| OA_Varliklar | OE-01 | Not |  | Pod varyantı: EH sistemi harici yük (pod) olarak taşınır; karıştırma ve algılama yalnız ön ve arka (kullanıcı… |
| OA_Faaliyetler | OA-01 | MPM ile ilgisi | Yok (RWR LRU, EH sistemi içinde — K-12) | Yok (RWR LRM, pod içinde); pod varyantında yalnız ön/arka sektör, yön sektör düzeyinde |
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin iki TX antenden (ön/arka) birine yönlendirilmesi ve ±45° eğik doğrusal polarizasyon ile ışınması |
| LA_Fonksiyonlar | LF-09 | Açıklama | 28 VDC primer gücün kanal bazında koruması, dağıtımı, sıralaması, izlenmesi ve uzaktan kontrolü | 270 VDC pylon gücünün 28 VDC iç baraya dönüştürülmesi; kanal bazında koruma, dağıtım, sıralama, izleme ve uza… |
| LA_Fonksiyonlar | LF-10 | Açıklama | Dağıtılan ısının platform soğutmasına aktarılması | Dağıtılan ısının pod soğutmasına (ram hava + fan) aktarılması |
| LA_Fonksiyonlar | LF-14 | Açıklama | 6–18 GHz tehdit radarlarının 360° algılanması, kimliklendirilmesi ve yön bulma; jammer/MPM arızasında uyarını… | 6–18 GHz tehdit radarlarının ön ve arka sektörlerde (±60°, TBR) algılanması, kimliklendirilmesi ve sektör (ön… |
| LA_Bilesenler | LC-04 | PA'ya tahsis (fiziksel bileşen) | PC-04 RF Anahtar (SP4T)/Kablolama; PC-05 Ön Antenler (FR, FL); PC-06 Arka Antenler (AR, AL) | PC-04 RF Anahtar (SPDT)/kablolama; PC-05 Ön anten (burun); PC-06 Arka anten (kuyruk) |
| LA_Bilesenler | LC-07 | PA'ya tahsis (fiziksel bileşen) | PC-07 Güç Dağıtım Birimi | PC-07 Pod güç modülü (270 VDC → 28 VDC) |
| LA_Bilesenler | LC-08 | PA'ya tahsis (fiziksel bileşen) | PC-08 Montaj/Soğutma Arayüzü; her PC'nin ısı yolu | PC-08 Pod yapısı ve soğutma (ram hava + fan); her LRM'nin ısı yolu |
| PA_Bilesenler | PC-01 | Fiziksel Bileşen | RWR LRU (RWR/ESM + sistem görev yöneticisi) | RWR LRM (RWR/ESM + sistem görev yöneticisi; 2 kanal ön/arka) |
| PA_Bilesenler | PC-01 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-01 | Arayüzler | PC-10 RWR antenleri, İHA görev bilgisayarı / YKİ, tüm LRU'lar (kontrol), MPM (darbe işareti), PC-07 PDU (veri) | PC-10 RWR antenleri, İHA görev bilgisayarı / YKİ (pylon umbilikali üzerinden), tüm LRM'ler (kontrol), MPM (da… |
| PA_Bilesenler | PC-02 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-03 | Tip | LRU — Model 2'de CI | LRM (pod içinde) — Model 2'de CI |
| PA_Bilesenler | PC-04 | Fiziksel Bileşen | RF Anahtar (SP4T) ve Kablolama | RF Anahtar (SPDT) ve kısa kablolama |
| PA_Bilesenler | PC-04 | Tip | LRU + kablo | LRM (pod içinde) |
| PA_Bilesenler | PC-04 | Arayüzler | MPM, dört TX anten (FR/FL/AR/AL), RWR-GY (anahtar komutu) | MPM, iki TX anten (ön/arka), RWR-GY (anahtar komutu) |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 1 adet (burun radomu, 0°, −5° depresyon TBR); AS-48461-07 quad-ridge horn, tek port (diğer por… |
| PA_Bilesenler | PC-05 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 1 adet (kuyruk radomu, 180°, −5° depresyon TBR); AS-48461-07 quad-ridge horn, tek port (diğe… |
| PA_Bilesenler | PC-06 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-07 | Fiziksel Bileşen | Güç Dağıtım Birimi (PDU, SSPC kanallı, izlemeli) | Pod güç modülü (270 VDC → 28 VDC, %92; SSPC kanallı, izlemeli) |
| PA_Bilesenler | PC-07 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-07 | Arayüzler | Platform 28 VDC barası, tüm PC'ler (güç), PC-01 RWR-GY (veri: kanal durumu/komut), platform 'EH güç kes' ayrı… | Pylon 270 VDC (MIL-STD-1760 sınıfı umbilikal, TBR), tüm PC'ler (28 VDC), PC-01 RWR-GY (veri), platform 'EH gü… |
| PA_Bilesenler | PC-08 | Fiziksel Bileşen | Montaj / Soğutma Arayüzü | Pod yapısı: gövde, burun/kuyruk radomları, askı kulakları, ram hava girişi ve fanlar |
| PA_Bilesenler | PC-08 | Tip | Yapısal | Aracı seviyesinde tek LRU (yapı) |
| PA_Bilesenler | PC-08 | Arayüzler | Platform ECS hava kanalı, tüm LRU'lar | Platform pylonu (askı, sway-brace, umbilikal), ram hava, tüm LRM'ler (montaj, soğutma havası) |
| PA_Bilesenler | PC-09 | Fiziksel Bileşen | Jammer RX antenleri (2 adet ön/arka, TBR) | Jammer RX antenleri (2 adet ön/arka, pod içinde, TBR) |
| PA_Bilesenler | PC-09 | Tip | Gövde antenleri | LRM (pod içinde) |
| PA_Bilesenler | PC-10 | Fiziksel Bileşen | RWR antenleri (4 adet, 360°, TBR) | RWR antenleri (2 adet ön/arka, her biri ±60°, TBR) |
| PA_Bilesenler | PC-10 | Tip | Gövde antenleri | LRM (pod içinde) |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥150 W CW (TBR); yansıyan güç MPM'e döner | ≥135 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Fiziksel arayüz | MIL-STD-704F 28 VDC (TBR; 270 VDC alternatif) | Pod iç 28 VDC barası (pod güç modülünden; pylon 270 VDC, TBR) |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤620 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤560 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Aktör | Soğutma Ortamı (platform soğuk plaka veya pod hava akışı) | Soğutma Ortamı (pod ram hava + fan) |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ~300 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 423 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_Aktorler | ACT-04 | Not | Yüksek irtifada hava yoğunluğu düşük → hava soğutması zayıf | Pod ram hava + fan; yerde ve düşük hızda fan (K-P-03) |
| MPM_Aktorler | ACT-08 | Not | Pervaneli MALE titreşim spektrumu | Pod yapısı; harici yük taşıma titreşimi (K-P-02) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 160 W | RF ≥ 151 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 150 W (flanş); yansıyan güç geri döner | RF ≥ 135 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-14 | Akış | Isı akışı ≈ 466 W (yayın) | Isı akışı ≈ 423 W (yayın) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, port A (±45° eğik montaj) · Işıma, eğik doğrusal polarizasyon · ≥ 11,… |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · 50 Ω sonlandırma yükü (port B) · Kullanılmayan portun sonlandırılması · ≥ 5 W CW |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · Döner montaj flanşı (45° adımlı, −5° depresyon) · Eğik montaj ve depresyon açısı · ±45°; −5° (TBR) |
| ALT_Bilesenler | SC-ANT-04 | eklendi |  | PC-05/06 · Radom (burun / kuyruk) · Çevre koruması, aerodinamik · ≤ 0,5 dB @ 18 GHz (TBR) |
