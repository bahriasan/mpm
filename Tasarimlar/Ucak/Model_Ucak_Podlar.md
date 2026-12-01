# Arcadia modeli — Jet uçağı: jet pod farkları (JP1)

Ortak model: [Model_Ucak.md](Model_Ucak.md) (EH sistemi) ve [Model_Ucak_MPM.md](Model_Ucak_MPM.md) (MPM). Bu dosya yalnız tabana (`J0_Taban_Jet.xlsx`) göre değişenleri gösterir; `tools/model_cizim.py Ucak` ile üretilir.

## 7. Varyant farkları

### 7.1 Değerler (yapı aynı, değerler varyanta göre)

| Gereksinim | J0 | JP1 |
|---|---|---|
| MPM çıkışı (EHS-PA-002) | ≥ 285 W | ≥ 270 W |
| MPM giriş gücü limiti (EHS-PA-013) | ≤ 1140 / ≤ 120 W | ≤ 1085 / ≤ 120 W |
| MPM ısısı (EHS-PA-021) | ≈ 852 W | ≈ 809 W |
| MPM kütlesi (EHS-PA-018) | ≤ 6,1 kg | ≤ 6,0 kg |
| Ani akım (MPM-SA-087) | ≤ 82 A; ≤ 10 ms | ≤ 78 A; ≤ 10 ms |
| Lineer kazanç (EHS-PA-106) | ≥ 58,8 dB; ≥ 20 dB ayar; ≥ 50 dB | ≥ 58,6 dB; ≥ 20 dB ayar; ≥ 50 dB |
| RF yolu (anahtar + kablo) (EHS-PA-033) | ≤ 1,5 dB; ≥ 360 W | ≤ 0,8 dB; ≥ 340 W |
| TX anten (EHS-PA-037) | 4 × 1,0 kg; 50.000 h | 2 × 2,02 kg; 50.000 h |

### 7.2 JP1 — `JP1_Pod_QuadRidge_Jet.xlsx`

*JP1 — Jet pod: burun ve kuyrukta 1'er AS-48461-07 (±45° eğik), SPDT, 115/200 VAC 3 faz pylon (4. nesil jet uçağı uyumlu), ram hava + fan*

#### 7.2.1 Fiziksel mimari (JP1)

Mimari tabandan farklı; bütün fiziksel arayüzler yeniden çizildi.

##### 7.2.1.1 RF sinyal yolu

Kesik çerçeveler sistem dışı aktörlerdir (SA_Aktorler); yuvarlak kutular anten. Oklar akış yönünü, çift yönlü oklar karşılıklı değişimi gösterir.

```mermaid
flowchart TB
  n_SAC_05[/"<b>SAC-05</b><br/>Tehdit radarları"/]
  n_PC_10(["<b>PC-10</b><br/>RWR antenleri"])
  n_PC_01["<b>PC-01</b><br/>RWR LRM"]
  n_PC_09(["<b>PC-09</b><br/>Jammer RX antenleri"])
  n_PC_02["<b>PC-02</b><br/>Jammer LRU"]
  n_PC_03["<b>PC-03</b><br/>MPM"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar ve kısa<br/>kablolama"]
  n_PC_05(["<b>PC-05</b><br/>TX Anten — Ön, 1 adet,<br/>AS-48461-07 quad-ridge<br/>horn, tek port, ±45°<br/>eğik"])
  n_PC_06(["<b>PC-06</b><br/>TX Anten — Arka, 1 adet,<br/>AS-48461-07 quad-ridge<br/>horn, tek port, ±45°<br/>eğik"])
  n_SAC_05 -->|"PI-01<br/>Tehdit radar sinyali"| n_PC_10
  n_PC_10 -->|"PI-02<br/>RWR anten çıkışları"| n_PC_01
  n_SAC_05 -->|"PI-03<br/>Radar sinyali (jammer<br/>alma)"| n_PC_09
  n_PC_09 -->|"PI-04<br/>Jammer RX RF"| n_PC_02
  n_PC_02 -->|"PI-05<br/>Karıştırma sinyali (MPM RF<br/>girişi)"| n_PC_03
  n_PC_03 -->|"PI-06<br/>Yüksek güç RF"| n_PC_04
  n_PC_04 -->|"PI-07<br/>Ön anten (burun)"| n_PC_05
  n_PC_04 -->|"PI-08<br/>Arka anten (kuyruk)"| n_PC_06
  n_PC_05 -->|"PI-09<br/>Karıştırma ışıması"| n_SAC_05
  n_PC_06 -->|"PI-09<br/>Karıştırma ışıması"| n_SAC_05
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_SAC_05 dis
```

##### 7.2.1.2 Besleme

```mermaid
flowchart LR
  n_SAC_03[/"<b>SAC-03</b><br/>Platform elektrik<br/>sistemi"/]
  n_PC_07["<b>PC-07</b><br/>Pod güç modülü"]
  n_PC_01["<b>PC-01</b><br/>RWR LRM"]
  n_PC_02["<b>PC-02</b><br/>Jammer LRU"]
  n_PC_03["<b>PC-03</b><br/>MPM"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar ve kısa<br/>kablolama"]
  n_SAC_03 -->|"PI-10<br/>Pylon gücü 115/200 VAC 3<br/>faz 400 Hz (umbilikal) →<br/>pod güç modülü"| n_PC_07
  n_SAC_03 -->|"PI-11<br/>'EH güç kes' ayrığı"| n_PC_07
  n_PC_07 -->|"PI-12<br/>İç 28 VDC bara (SSPC<br/>kanalları)"| n_PC_01
  n_PC_07 -->|"PI-12<br/>İç 28 VDC bara (SSPC<br/>kanalları)"| n_PC_02
  n_PC_07 -->|"PI-12<br/>İç 28 VDC bara (SSPC<br/>kanalları)"| n_PC_03
  n_PC_07 -->|"PI-12<br/>İç 28 VDC bara (SSPC<br/>kanalları)"| n_PC_04
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_SAC_03 dis
```

##### 7.2.1.3 Kontrol, veri ve ayrık sinyaller

```mermaid
flowchart TB
  n_SAC_01[/"<b>SAC-01</b><br/>Pilot / görev<br/>bilgisayarı"/]
  n_PC_01["<b>PC-01</b><br/>RWR LRM"]
  n_SAC_02[/"<b>SAC-02</b><br/>Platform"/]
  n_PC_03["<b>PC-03</b><br/>MPM"]
  n_PC_02["<b>PC-02</b><br/>Jammer LRU"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar ve kısa<br/>kablolama"]
  n_PC_07["<b>PC-07</b><br/>Pod güç modülü"]
  n_SAC_07[/"<b>SAC-07</b><br/>Bakım personeli / yer<br/>destek ekipmanı"/]
  n_SAC_01 <-->|"PI-13<br/>Görev verisi, yetki, EMCON<br/>↔ durum ve rapor (pylon<br/>umbilikali üzerinden)"| n_PC_01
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

##### 7.2.1.4 Termal, mekanik ve elektromanyetik (eş-konum)

```mermaid
flowchart LR
  n_PC_01["<b>PC-01</b><br/>RWR LRM"]
  n_PC_08["<b>PC-08</b><br/>Pod yapısı: gövde,<br/>burun/kuyruk radomları,<br/>askı kulakları, ram hava<br/>girişi ve fanlar"]
  n_PC_02["<b>PC-02</b><br/>Jammer LRU"]
  n_PC_03["<b>PC-03</b><br/>MPM"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar ve kısa<br/>kablolama"]
  n_PC_07["<b>PC-07</b><br/>Pod güç modülü"]
  n_SAC_04[/"<b>SAC-04</b><br/>Platform yapısı ve<br/>soğutma"/]
  n_PC_05(["<b>PC-05</b><br/>TX Anten — Ön, 1 adet,<br/>AS-48461-07 quad-ridge<br/>horn, tek port, ±45°<br/>eğik"])
  n_PC_09(["<b>PC-09</b><br/>Jammer RX antenleri"])
  n_PC_10(["<b>PC-10</b><br/>RWR antenleri"])
  n_PC_06(["<b>PC-06</b><br/>TX Anten — Arka, 1 adet,<br/>AS-48461-07 quad-ridge<br/>horn, tek port, ±45°<br/>eğik"])
  n_SAC_06[/"<b>SAC-06</b><br/>Eş-konumlu alıcılar"/]
  n_PC_01 -->|"PI-21<br/>Isı ve montaj yükleri"| n_PC_08
  n_PC_02 -->|"PI-21<br/>Isı ve montaj yükleri"| n_PC_08
  n_PC_03 -->|"PI-21<br/>Isı ve montaj yükleri"| n_PC_08
  n_PC_04 -->|"PI-21<br/>Isı ve montaj yükleri"| n_PC_08
  n_PC_07 -->|"PI-21<br/>Isı ve montaj yükleri"| n_PC_08
  n_PC_08 -->|"PI-22<br/>Isı (ram hava + fan),<br/>pylon askısı ve sway-brace"| n_SAC_04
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

##### 7.2.1.5 Arayüz tablosu (PA_Arayuzler)

| Kimlik | Kaynak | Yön | Hedef | Tür | Akış |
|---|---|---|---|---|---|
| PI-01 | SAC-05 | → | PC-10 | RF | Tehdit radar sinyali |
| PI-02 | PC-10 | → | PC-01 | RF | RWR anten çıkışları |
| PI-03 | SAC-05 | → | PC-09 | RF | Radar sinyali (jammer alma) |
| PI-04 | PC-09 | → | PC-02 | RF | Jammer RX RF |
| PI-05 | PC-02 | → | PC-03 | RF | Karıştırma sinyali (MPM RF girişi) |
| PI-06 | PC-03 | → | PC-04 | RF | Yüksek güç RF |
| PI-07 | PC-04 | → | PC-05 | RF | Ön anten (burun) |
| PI-08 | PC-04 | → | PC-06 | RF | Arka anten (kuyruk) |
| PI-09 | PC-05, PC-06 | → | SAC-05 | RF | Karıştırma ışıması |
| PI-10 | SAC-03 | → | PC-07 | Güç | Pylon gücü 115/200 VAC 3 faz 400 Hz (umbilikal) → pod güç modülü |
| PI-11 | SAC-03 | → | PC-07 | Güç | 'EH güç kes' ayrığı |
| PI-12 | PC-07 | → | PC-01, PC-02, PC-03, PC-04 | Güç | İç 28 VDC bara (SSPC kanalları) |
| PI-13 | SAC-01 | ↔ | PC-01 | Veri / ayrık | Görev verisi, yetki, EMCON ↔ durum ve rapor (pylon umbilikali üzerinden) |
| PI-14 | SAC-02 | → | PC-01, PC-03 | Veri / ayrık | Master Arm, WoW, EMCON hard-inhibit |
| PI-15 | PC-01 | ↔ | PC-02 | Veri / ayrık | Teknik ve kaynak ataması ↔ durum |
| PI-16 | PC-01 | ↔ | PC-03 | Veri / ayrık | Mod komutları ↔ telemetri (RS-422); look-through susturma |
| PI-17 | PC-02 | → | PC-03 | Veri / ayrık | Teknik blanking (TTL) |
| PI-18 | PC-01 | → | PC-04 | Veri / ayrık | Anten seçimi |
| PI-19 | PC-01 | ↔ | PC-07 | Veri / ayrık | Kanal kontrolü ↔ akım/gerilim durumu |
| PI-20 | SAC-07 | ↔ | PC-01 | Veri / ayrık | Bakım portu: IBIT, kayıt, yükleme |
| PI-21 | PC-01, PC-02, PC-03, PC-04, PC-07 | → | PC-08 | Termal / mekanik / EM | Isı ve montaj yükleri |
| PI-22 | PC-08 | → | SAC-04 | Termal / mekanik / EM | Isı (ram hava + fan), pylon askısı ve sway-brace |
| PI-23 | PC-05, PC-06 | → | PC-09, PC-10 | Termal / mekanik / EM | Antenler arası kuplaj (EsKonum_Butcesi §2) |
| PI-24 | PC-03, PC-05, PC-06 | → | SAC-06 | Termal / mekanik / EM | İstenmeyen emisyon (eş-konum girişimi) |

#### 7.2.2 LA → PA tahsisi (JP1)

```mermaid
flowchart TB
  n_PC_01["<b>PC-01</b> RWR LRM<br/>· LC-01 Görev Yönetimi<br/>· LC-05 Emisyon Emniyeti<br/>· LC-06 Sağlık İzleme<br/>· LC-09 Veri Yönetimi<br/>· LC-11 Tehdit Algılama"]
  n_PC_02["<b>PC-02</b> Jammer LRU<br/>· LC-02 Teknik Üretimi<br/>· LC-10 Jammer RF Alma"]
  n_PC_03["<b>PC-03</b> MPM<br/>· LC-03 RF Güç Yükseltme<br/>· LC-05 Emisyon Emniyeti"]
  n_PC_04["<b>PC-04</b> RF Anahtar ve kısa kablolama<br/>· LC-04 RF Dağıtım ve Işıma"]
  n_PC_05["<b>PC-05</b> TX Anten — Ön, 1 adet, AS-48461-07<br/>quad-ridge horn, tek port, ±45°<br/>eğik<br/>· LC-04 RF Dağıtım ve Işıma"]
  n_PC_06["<b>PC-06</b> TX Anten — Arka, 1 adet,<br/>AS-48461-07 quad-ridge horn, tek<br/>port, ±45° eğik<br/>· LC-04 RF Dağıtım ve Işıma"]
  n_PC_07["<b>PC-07</b> Pod güç modülü<br/>· LC-07 Güç Yönetimi"]
  n_PC_08["<b>PC-08</b> Pod yapısı: gövde, burun/kuyruk<br/>radomları, askı kulakları, ram<br/>hava girişi ve fanlar<br/>· LC-08 Termal Yönetim"]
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

#### 7.2.3 TX anten konfigürasyonu (JP1)

```mermaid
flowchart TB
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SPDT) ve kısa<br/>kablolama"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 1 adet (burun<br/>radomu, 0°, −5° depresyon TBR),<br/>AS-48461-07 quad-ridge horn, tek<br/>port (diğer port 50 Ω yükte), ±45°<br/>eğik"]
  n_PC_04 -->|RF| n_PC_05
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 1 adet (kuyruk<br/>radomu, 180°, −5° depresyon TBR),<br/>AS-48461-07 quad-ridge horn, tek<br/>port (diğer port 50 Ω yükte), ±45°<br/>eğik"]
  n_PC_04 -->|RF| n_PC_06
  subgraph sg_cfg["JP1: her TX antenin konfigürasyon parçaları"]
    direction TB
    n_SC_ANT_01["<b>SC-ANT-01</b><br/>AS-48461-07 quad-ridge horn,<br/>port A (±45° eğik montaj)<br/><i>≥ 11,5 dBi, 200 W CW/port</i>"]
    n_SC_ANT_02["<b>SC-ANT-02</b><br/>50 Ω sonlandırma yükü (port B)<br/><i>≥ 5 W CW</i>"]
    n_SC_ANT_03["<b>SC-ANT-03</b><br/>Döner montaj flanşı (45°<br/>adımlı, −5° depresyon)<br/><i>±45°, −5° (TBR)</i>"]
    n_SC_ANT_04["<b>SC-ANT-04</b><br/>Radom (burun / kuyruk)<br/><i>≤ 0,5 dB @ 18 GHz (TBR)</i>"]
  end
  n_PC_05 --> sg_cfg
  n_PC_06 --> sg_cfg
```

#### 7.2.4 MPM fiziksel bileşenleri (JP1)

MPM fiziksel yapısı tabandan farklı (yükselteç sınıfı).

```mermaid
flowchart TB
  n_MPC_01["<b>MPC-01</b> SSPA Sürücü Modülü<br/><i>Elektronik kart + RF modül</i><br/>· MLC-01 RF Giriş Katı<br/>· MLC-02 Sürücü Yükselteç"]
  n_MPC_02["<b>MPC-02</b> Konvansiyonel TWT<br/><i>RF yükselteç tüpü (6–18 GHz helis<br/>TWT, konvansiyonel)</i><br/>· MLC-03 TWT Yükselteç"]
  n_MPC_03["<b>MPC-03</b> Çıkış Katı<br/><i>RF montaj grubu (LPF + kuplör +<br/>dedektörler + çıkış konnektörü)</i><br/>· MLC-04 Çıkış Katı"]
  n_MPC_04["<b>MPC-04</b> EPC<br/><i>Güç kaynağı: giriş/LV bölümü<br/>(elektronik kart) + HV bölümü<br/>(kapsüllü)</i><br/>· MLC-05 Besleme Giriş Katı<br/>· MLC-06 HV Üretimi ve Işın Modülasyonu<br/>· MLC-09 Arıza Algılama ve Koruma Kesmesi"]
  n_MPC_05["<b>MPC-05</b> Kontrol Kartı<br/><i>Elektronik kart</i><br/>· MLC-07 Kontrol ve Sıralama<br/>· MLC-08 Emisyon Emniyeti (donanım)<br/>· MLC-09 Arıza Algılama ve Koruma Kesmesi<br/>· MLC-10 İzleme ve BIT"]
  n_MPC_06["<b>MPC-06</b> MPM Yazılımı<br/><i>Yazılım konfigürasyon kalemi (YKK,<br/>İng. CSCI) — MPC-05 Kontrol<br/>Kartı'nda çalışır</i><br/>· MLC-07 Kontrol ve Sıralama<br/>· MLC-10 İzleme ve BIT"]
  n_MPC_07["<b>MPC-07</b> Şasi ve Termal Yapı<br/><i>Yapısal</i><br/>· MLC-11 Termal ve Yapısal"]
  n_MPC_01 ~~~ n_MPC_03
  n_MPC_03 ~~~ n_MPC_05
  n_MPC_05 ~~~ n_MPC_07
  n_MPC_02 ~~~ n_MPC_04
  n_MPC_04 ~~~ n_MPC_06
```

#### 7.2.5 MPM konfigürasyon ağacı (JP1)

Alt bileşenler (konfigürasyon parçaları) aşağıdaki tabloda, fiziksel bileşen sırasıyla.

```mermaid
flowchart LR
  kok(["<b>MPM (PC-03)</b>"])
  n_MPC_01["<b>MPC-01</b><br/>SSPA Sürücü Modülü<br/><i>8 alt bileşen</i>"]
  kok --> n_MPC_01
  n_MPC_02["<b>MPC-02</b><br/>Konvansiyonel TWT<br/><i>8 alt bileşen</i>"]
  kok --> n_MPC_02
  n_MPC_03["<b>MPC-03</b><br/>Çıkış Katı<br/><i>5 alt bileşen</i>"]
  kok --> n_MPC_03
  n_MPC_04["<b>MPC-04</b><br/>EPC<br/><i>15 alt bileşen</i>"]
  kok --> n_MPC_04
  n_MPC_05["<b>MPC-05</b><br/>Kontrol Kartı<br/><i>8 alt bileşen</i>"]
  kok --> n_MPC_05
  n_MPC_06["<b>MPC-06</b><br/>MPM Yazılımı<br/><i>5 alt bileşen</i>"]
  kok --> n_MPC_06
  n_MPC_07["<b>MPC-07</b><br/>Şasi ve Termal Yapı<br/><i>7 alt bileşen</i>"]
  kok --> n_MPC_07
```

| Fiziksel bileşen | Alt bileşen | Ad | İşlev | Kritik parametre |
|---|---|---|---|---|
| MPC-01 | SC-SSPA-01 | Giriş eşleme ve sınırlayıcı (limiter) | Giriş uyumu, aşırı giriş koruması | VSWR, hasar seviyesi |
| MPC-01 | SC-SSPA-02 | PIN RF anahtarı | Blanking (sürücü tarafı) | İzolasyon, anahtarlama süresi |
| MPC-01 | SC-SSPA-03 | Sabit eğimli eşitleyici | TWT sürüş eğiminin telafisi | Eğim, artık dalgalanma |
| MPC-01 | SC-SSPA-04 | Kalibre VGA (değişken zayıflatıcı + dedektör) | Giriş seviyesi ve kazanç dağılımı telafisi | Aralık, oturma süresi |
| MPC-01 | SC-SSPA-05 | Kazanç katları (GaAs/GaN MMIC) | Ön yükseltme | Kazanç, Psat, doğrusallık |
| MPC-01 | SC-SSPA-06 | Bias ve sıralama devresi | Gate-önce-drain sıralaması, inhibit ile bias kesme | Kesme süresi, bastırma |
| MPC-01 | SC-SSPA-07 | Bant kenarı filtreleri | Bant dışı kazanç düşüşü | Bastırma |
| MPC-01 | SC-SSPA-08 | RF muhafaza | Ekranlama, ısıl bağ | Kavite rezonansı |
| MPC-02 | SC-TWT-01 | Elektron tabancası (katot, ısıtıcı, shadow grid, anot) | Işın üretimi ve modülasyonu | Katot akım yoğunluğu, grid kesim gerilimi, Cgk |
| MPC-02 | SC-TWT-02 | Yavaş dalga yapısı (helix, destek çubukları, sever/zayıflatıcı) | Kazanç, bant, harmonik bastırma, kararlılık | Kazanç, 2. harmonik, faz itmesi, AM/PM |
| MPC-02 | SC-TWT-03 | PPM odaklama yığını | Işın odaklama | Helix intercept akımı, titreşim duyarlılığı |
| MPC-02 | SC-TWT-04 | RF giriş/çıkış geçişleri ve vakum pencereleri | Eşleme, güç taşıma | VSWR, güç kapasitesi |
| MPC-02 | SC-TWT-05 | 4 kademeli çökertilmiş kolektör (MDC) | Verim (enerji geri kazanımı), ısı atımı | Toplam verim, kolektör ısısı |
| MPC-02 | SC-TWT-06 | Vakum zarfı, getter / iyon pompası | Vakum ömrü | Raf ve çalışma ömrü |
| MPC-02 | SC-TWT-07 | HV uçları ve kapsülleme | Yüksek irtifada yalıtım | Kısmi deşarj |
| MPC-02 | SC-TWT-08 | Isıl/mekanik taban (kolektör ısıl arayüzü, montaj) | Isı yolu, mekanik dayanım | Isıl direnç, rezonans |
| MPC-03 | SC-OUT-01 | Çift yönlü kuplör | İleri/yansıyan güç örnekleme | Yönlülük, kayıp |
| MPC-03 | SC-OUT-02 | İleri/yansıyan güç dedektörleri | Koruma ve telemetri | Dinamik aralık, sıcaklık kararlılığı |
| MPC-03 | SC-OUT-03 | Sabit 18,5 GHz yüksek güç LPF | Bant dışı harmonik bastırma | Bastırma, kayıp, güç |
| MPC-03 | SC-OUT-04 | Yüksek güç çıkış konnektörü / geçiş | Dış RF arayüzü | Güç kapasitesi, irtifada RF delinmesi |
| MPC-03 | SC-OUT-05 | Isıl bağ elemanları | Kayıp ısısının tabana iletimi | Isıl direnç |
| MPC-04 | SC-EPC-01 | HV inverter (sabit frekans, senkron) | DC baradan HV üretimi | Verim, anahtarlama frekansı |
| MPC-04 | SC-EPC-02 | HV trafo ve doğrultucu/çarpıcı yığınları (katot + 4 kolektör) | Gerilim kademeleri | Yalıtım, kayıp |
| MPC-04 | SC-EPC-03 | Katot regülatörü ve çıkış filtresi | Regülasyon, dalgalanma, droop, ark enerjisi sınırı | Dalgalanma, çıkış kapasitesi |
| MPC-04 | SC-EPC-04 | Isıtıcı beslemesi (katot potansiyelinde yüzen) | Katot ısıtma | Regülasyon, ani akım, izolasyon |
| MPC-04 | SC-EPC-05 | Grid modülatörü (yüzen deck, izole tetik) | Işın açma/kesme | Yükselme/düşme süresi, fail-safe kesim |
| MPC-04 | SC-EPC-06 | Koruma ve algılama (helix akım sensörü, ark algılama, HV kesme) | Hızlı koruma | Algılama süresi, doğruluk |
| MPC-04 | SC-EPC-07 | Bleeder ağları (2 bağımsız yol) | HV deşarjı | Deşarj süresi |
| MPC-04 | SC-EPC-08 | HV kapsülleme ve yalıtım | Yüksek irtifada yalıtım | Kısmi deşarj, creepage |
| MPC-04 | SC-EPC-09 | Telemetri bölücüleri (Vk, kolektör akımları) | İzleme | Doğruluk |
| MPC-04 | SC-LV-01 | EMI filtresi (diferansiyel + ortak mod) | İletim EMC'si | Bastırma, seri kayıp |
| MPC-04 | SC-LV-02 | İnrush sınırlayıcı ve giriş korumaları | Ani akım, ters polarite, aşırı gerilim | Akım sınırı, seri direnç |
| MPC-04 | SC-LV-03 | Hold-up kondansatör bankı | Kesintide kontrol beslemesi | Kullanılabilir enerji |
| MPC-04 | SC-LV-04 | DC bara (MPC-04 besleme yolu) | EPC HV'ye güç aktarımı | Kayıp |
| MPC-04 | SC-LV-05 | LV DC/DC dönüştürücüler | SSPA drain/gate, kontrol beslemeleri | Verim, dalgalanma |
| MPC-04 | SC-LV-06 | Senkronizasyon saati | Tüm dönüştürücülerin ortak frekansı | Frekans, faz |
| MPC-05 | SC-CTL-01 | MCU/FPGA | Mod kontrolü, zaman kritik tetik yolu | Gecikme |
| MPC-05 | SC-CTL-02 | RS-422 alıcı-verici | RWR-GY haberleşmesi | Hız, yalıtım |
| MPC-05 | SC-CTL-03 | Ayrık giriş arabirimleri | TX, blanking, EMCON, WoW, sahte yük | Gecikme, gürültü bağışıklığı |
| MPC-05 | SC-CTL-04 | Programlanamaz inhibit lojiği | Emisyon emniyeti (yazılımdan bağımsız) | Gecikme, fail-safe |
| MPC-05 | SC-CTL-05 | Donanım koruma karşılaştırıcıları | Helix akımı, yansıyan güç, aşırı sıcaklık | Algılama süresi |
| MPC-05 | SC-CTL-06 | ADC ve ölçüm ön katı | Telemetri ölçümü | Örnekleme hızı, çözünürlük |
| MPC-05 | SC-CTL-07 | Kalıcı bellek ve zaman sayacı | Arıza kaydı, çalışma saati | Kapasite, saklama süresi |
| MPC-05 | SC-CTL-08 | Bağımsız watchdog | Yazılım askıda kalma tespiti | Zaman aşımı |
| MPC-06 | SC-SW-01 | Mod/sıralama yöneticisi | Durum makinesi, ısınma ve HV sıralaması | Geçiş süreleri |
| MPC-06 | SC-SW-02 | BIT yöneticisi | PBIT/CBIT/IBIT | Süre, kapsama |
| MPC-06 | SC-SW-03 | Koruma yöneticisi | Yeniden deneme, foldback, kilitleme | Eşikler |
| MPC-06 | SC-SW-04 | Telemetri ve haberleşme | RWR-GY protokolü | Gecikme, hız |
| MPC-06 | SC-SW-05 | Arıza kaydı | Olay günlüğü | Güç kaybına dayanıklı yazma |
| MPC-07 | SC-CHS-01 | Taban / soğuk plaka | Isı yolu, ana yapı | Isıl direnç, doğal frekans |
| MPC-07 | SC-CHS-02 | Kapak ve EMI contası | Ekranlama | Ekranlama etkinliği |
| MPC-07 | SC-CHS-03 | X-ışını zırhı | Personel emniyeti | Doz |
| MPC-07 | SC-CHS-04 | Konnektör paneli (filtreli) | Dış arayüzler | Filtreleme, kör geçme |
| MPC-07 | SC-CHS-05 | İç kablaj (RF, HV, tetik) | Bileşenler arası bağlantı | Gecikme eşleme, creepage |
| MPC-07 | SC-CHS-06 | Montaj elemanları | LRU sök-tak, titreşim/şok dayanımı | Sök-tak süresi |
| MPC-07 | SC-CHS-07 | Sıcaklık sensörleri (2 adet) | Taban sıcaklığı | Doğruluk |

#### 7.2.x Model fark tablosu (JP1 − J0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| OA_Varliklar | OE-01 | Not |  | Pod varyantı: EH sistemi harici yük (pod) olarak taşınır; karıştırma ve algılama yalnız ön ve arka (kullanıcı kararı 2026-11-30) |
| OA_Faaliyetler | OA-01 | MPM ile ilgisi | Yok (RWR LRU, EH sistemi içinde — K-12) | Yok (RWR LRM, pod içinde); pod varyantında yalnız ön/arka sektör, yön sektör düzeyinde |
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin iki TX antenden (ön/arka) birine yönlendirilmesi ve ±45° eğik doğrusal polarizasyon ile ışınması |
| LA_Fonksiyonlar | LF-09 | Açıklama | 28 VDC platform beslemesinin kanal bazında koruması, dağıtımı, sıralaması, izlenmesi ve uzaktan kontrolü | 115/200 VAC 3 faz 400 Hz pylon gücünün 28 VDC iç baraya dönüştürülmesi; kanal bazında koruma, dağıtım, sıralama, izleme ve uzaktan kontrol |
| LA_Fonksiyonlar | LF-10 | Açıklama | Dağıtılan ısının platform soğutmasına aktarılması | Dağıtılan ısının pod soğutmasına (ram hava + fan) aktarılması |
| LA_Fonksiyonlar | LF-14 | Açıklama | 6–18 GHz tehdit radarlarının 360° algılanması, kimliklendirilmesi ve yön bulma; jammer/MPM arızasında uyarının sürmesi | 6–18 GHz tehdit radarlarının ön ve arka sektörlerde (±60°, TBR) algılanması, kimliklendirilmesi ve sektör (ön/arka) belirleme; jammer/MPM arızasında uyarının sürmesi |
| LA_Bilesenler | LC-04 | PA'ya tahsis (fiziksel bileşen) | PC-04 RF Anahtar (SP4T)/Kablolama; PC-05 Ön Antenler (FR, FL); PC-06 Arka Antenler (AR, AL) | PC-04 RF Anahtar (SPDT)/kablolama; PC-05 Ön anten (burun); PC-06 Arka anten (kuyruk) |
| LA_Bilesenler | LC-07 | PA'ya tahsis (fiziksel bileşen) | PC-07 Güç Dağıtım Birimi | PC-07 Pod güç modülü (115/200 VAC 3 faz 400 Hz → 28 VDC) |
| LA_Bilesenler | LC-08 | PA'ya tahsis (fiziksel bileşen) | PC-08 Montaj/Soğutma Arayüzü; her PC'nin ısı yolu | PC-08 Pod yapısı ve soğutma (ram hava + fan); her LRM'nin ısı yolu |
| PA_Bilesenler | PC-01 | Fiziksel Bileşen | RWR LRU (RWR/ESM + sistem görev yöneticisi) | RWR LRM (RWR/ESM + sistem görev yöneticisi; 2 kanal ön/arka) |
| PA_Bilesenler | PC-01 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-01 | Arayüzler | PC-10 RWR antenleri, uçak görev bilgisayarı (insansızda YKİ), tüm LRU'lar (kontrol), MPM (darbe işareti), PC-07 PDU (veri) | PC-10 RWR antenleri, uçak görev bilgisayarı (insansızda YKİ) (pylon umbilikali üzerinden), tüm LRM'ler (kontrol), MPM (darbe işareti), PC-07 güç modülü (veri) |
| PA_Bilesenler | PC-02 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-03 | Tip | LRU — Model 2'de CI | LRM (pod içinde) — Model 2'de CI |
| PA_Bilesenler | PC-04 | Fiziksel Bileşen | RF Anahtar (SP4T) ve Kablolama | RF Anahtar (SPDT) ve kısa kablolama |
| PA_Bilesenler | PC-04 | Tip | LRU + kablo | LRM (pod içinde) |
| PA_Bilesenler | PC-04 | Arayüzler | MPM, dört TX anten (FR/FL/AR/AL), RWR-GY (anahtar komutu) | MPM, iki TX anten (ön/arka), RWR-GY (anahtar komutu) |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 1 adet (burun radomu, 0°, −5° depresyon TBR); AS-48461-07 quad-ridge horn, tek port (diğer port 50 Ω yükte), ±45° eğik |
| PA_Bilesenler | PC-05 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 1 adet (kuyruk radomu, 180°, −5° depresyon TBR); AS-48461-07 quad-ridge horn, tek port (diğer port 50 Ω yükte), ±45° eğik |
| PA_Bilesenler | PC-06 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-07 | Fiziksel Bileşen | Güç Dağıtım Birimi (PDU, SSPC kanallı, izlemeli) | Pod güç modülü (115/200 VAC 3 faz 400 Hz → 28 VDC, %92; SSPC kanallı, izlemeli) |
| PA_Bilesenler | PC-07 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-07 | Arayüzler | Platform 28 VDC barası, tüm PC'ler (güç), PC-01 RWR-GY (veri: kanal durumu/komut), platform 'EH güç kes' ayrığı | Pylon 115/200 VAC 3 faz 400 Hz (MIL-STD-1760 sınıfı umbilikal, TBR), tüm PC'ler (28 VDC), PC-01 RWR-GY (veri), platform 'EH güç kes' ayrığı |
| PA_Bilesenler | PC-08 | Fiziksel Bileşen | Montaj / Soğutma Arayüzü | Pod yapısı: gövde, burun/kuyruk radomları, askı kulakları, ram hava girişi ve fanlar |
| PA_Bilesenler | PC-08 | Tip | Yapısal | Aracı seviyesinde tek LRU (yapı) |
| PA_Bilesenler | PC-08 | Arayüzler | Uçak ECS (avionik soğutma havası; sıvı PAO seçeneği K-J-03), tüm LRU'lar | Platform pylonu (askı, sway-brace, umbilikal), ram hava, tüm LRM'ler (montaj, soğutma havası) |
| PA_Bilesenler | PC-09 | Fiziksel Bileşen | Jammer RX antenleri (2 adet ön/arka, TBR) | Jammer RX antenleri (2 adet ön/arka, pod içinde, TBR) |
| PA_Bilesenler | PC-09 | Tip | Gövde antenleri (jet gövdesine gömülü, K-J-04) | LRM (pod içinde) |
| PA_Bilesenler | PC-10 | Fiziksel Bileşen | RWR antenleri (4 adet, 360°, TBR) | RWR antenleri (2 adet ön/arka, her biri ±60°, TBR) |
| PA_Bilesenler | PC-10 | Tip | Gövde antenleri (jet gövdesine gömülü, K-J-04) | LRM (pod içinde) |
| PA_Arayuzler | PI-07 | Akış | Ön antenler (FR/FL) | Ön anten (burun) |
| PA_Arayuzler | PI-08 | Akış | Arka antenler (AR/AL) | Arka anten (kuyruk) |
| PA_Arayuzler | PI-10 | Akış | 28 VDC platform beslemesi | Pylon gücü 115/200 VAC 3 faz 400 Hz (umbilikal) → pod güç modülü |
| PA_Arayuzler | PI-12 | Akış | 28 VDC (SSPC kanalları) | İç 28 VDC bara (SSPC kanalları) |
| PA_Arayuzler | PI-13 | Akış | Görev verisi, yetki, EMCON ↔ durum ve rapor | Görev verisi, yetki, EMCON ↔ durum ve rapor (pylon umbilikali üzerinden) |
| PA_Arayuzler | PI-22 | Akış | Isı (ECS havası), montaj | Isı (ram hava + fan), pylon askısı ve sway-brace |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥285 W CW (TBR); yansıyan güç MPM'e döner | ≥270 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Fiziksel arayüz | MIL-STD-704F 28 VDC (4. nesil jet uçağı: 28 VDC ve 115/200 VAC 3 faz 400 Hz mevcut; 270 VDC yok) | Pod iç 28 VDC barası (pod güç modülünden; pylon 115/200 VAC 3 faz 400 Hz) |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤1140 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤1085 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Aktör | Soğutma Ortamı (jet ECS avionik soğutma havası; sıvı PAO seçeneği) | Soğutma Ortamı (pod ram hava + fan) |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ≈ 852 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 809 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_Aktorler | ACT-04 | Not | Jet ECS hava sıcaklığı ve debisi platforma bağlı (K-J-03) | Pod ram hava + fan; yerde ve düşük hızda fan (K-JP1-03) |
| MPM_Aktorler | ACT-08 | Not | Jet titreşim spektrumu (514.8 Kat. 12) ve 9 g ivme | Pod yapısı; harici yük taşıma titreşimi (K-JP1-02) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 320 W | RF ≥ 303 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 285 W (flanş); yansıyan güç geri döner | RF ≥ 270 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-19 | Akış | Isı atımı ≈ 852 W (yayın) | Isı atımı ≈ 809 W (yayın) |
| MPM_PA_Bilesenler | MPC-02 | Fiziksel Bileşen | Konvansiyonel TWT (≈ 320 W, tek tüp, TBR) | Konvansiyonel TWT (≈ 303 W, tek tüp, TBR) |
| MPM_PA_Bilesenler | MPC-02 | Teknoloji (aday, TBR) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J0-05) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-JP1-08) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, port A (±45° eğik montaj) · Işıma, eğik doğrusal polarizasyon · ≥ 11,5 dBi; 200 W CW/port |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · 50 Ω sonlandırma yükü (port B) · Kullanılmayan portun sonlandırılması · ≥ 5 W CW |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · Döner montaj flanşı (45° adımlı, −5° depresyon) · Eğik montaj ve depresyon açısı · ±45°; −5° (TBR) |
| ALT_Bilesenler | SC-ANT-04 | eklendi |  | PC-05/06 · Radom (burun / kuyruk) · Çevre koruması, aerodinamik · ≤ 0,5 dB @ 18 GHz (TBR) |
