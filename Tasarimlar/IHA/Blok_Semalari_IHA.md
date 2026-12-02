# Blok şemaları — MALE İHA (fiziksel katman)

Bu doküman `tools/model_cizim.py IHA` ile tabanın (`V0_Taban_IHA.xlsx`) model sayfalarından üretilir; elle düzenlenmez. Arcadia modeli: [Model_IHA.md](Model_IHA.md).

**İçerik:** §1 EH sistemi blok şeması (LRU seviyesi), §2 MPM blok şeması (fiziksel bileşen seviyesi), §3 MPM fiziksel bileşenlerinin iç blok şemaları (alt bileşen seviyesi), §4 devre seviyesi şemalar (tasarım ve tedarik). Varyantlarda yapı aynıdır; farklar (pod mimarisi, jette konvansiyonel TWT) varyant dokümanlarında.

Çizgi renkleri: RF kırmızı, güç ve yüksek gerilim turuncu, kontrol ve ayrık sinyaller mavi, veri mor, ölçüm yeşil, elektron ışını sarı, ısı ve mekanik gri. Kesik çerçeveler dış birimlerdir.

## 1. EH sistemi blok şeması

#### 1.1 EH sistemi — fiziksel bileşenler ve arayüzler

Oklar üzerindeki kimlikler aşağıdaki tabloda (PA_Arayuzler).

```mermaid
flowchart LR
  subgraph sg_eh["EH sistemi"]
    direction LR
    n_PC_01["<b>PC-01</b><br/>RWR LRU"]
    n_PC_02["<b>PC-02</b><br/>Jammer LRU"]
    n_PC_03["<b>PC-03</b><br/>MPM"]
    n_PC_04["<b>PC-04</b><br/>RF Anahtar ve<br/>Kablolama"]
    n_PC_05(["<b>PC-05</b><br/>TX Anten — Ön, 2 adet:<br/>FR, FL"])
    n_PC_06(["<b>PC-06</b><br/>TX Anten — Arka, 2<br/>adet: AR, AL"])
    n_PC_07["<b>PC-07</b><br/>Güç Dağıtım Birimi"]
    n_PC_08["<b>PC-08</b><br/>Montaj / Soğutma<br/>Arayüzü"]
    n_PC_09(["<b>PC-09</b><br/>Jammer RX antenleri"])
    n_PC_10(["<b>PC-10</b><br/>RWR antenleri"])
  end
  n_SAC_05[/"<b>SAC-05</b><br/>Tehdit radarları"/]
  n_SAC_03[/"<b>SAC-03</b><br/>Platform elektrik<br/>sistemi"/]
  n_SAC_01[/"<b>SAC-01</b><br/>YKİ / Operatör"/]
  n_SAC_02[/"<b>SAC-02</b><br/>Platform"/]
  n_SAC_07[/"<b>SAC-07</b><br/>Bakım personeli /<br/>yer destek ekipmanı"/]
  n_SAC_04[/"<b>SAC-04</b><br/>Platform yapısı ve<br/>soğutma"/]
  n_SAC_06[/"<b>SAC-06</b><br/>Eş-konumlu alıcılar"/]
  n_SAC_05 -->|"PI-01"| n_PC_10
  n_PC_10 -->|"PI-02"| n_PC_01
  n_SAC_05 -->|"PI-03"| n_PC_09
  n_PC_09 -->|"PI-04"| n_PC_02
  n_PC_02 -->|"PI-05"| n_PC_03
  n_PC_03 -->|"PI-06"| n_PC_04
  n_PC_04 -->|"PI-07"| n_PC_05
  n_PC_04 -->|"PI-08"| n_PC_06
  n_PC_05 -->|"PI-09"| n_SAC_05
  n_PC_06 -->|"PI-09"| n_SAC_05
  n_SAC_03 -->|"PI-10"| n_PC_07
  n_SAC_03 -->|"PI-11"| n_PC_07
  n_PC_07 -->|"PI-12"| n_PC_01
  n_PC_07 -->|"PI-12"| n_PC_02
  n_PC_07 -->|"PI-12"| n_PC_03
  n_PC_07 -->|"PI-12"| n_PC_04
  n_SAC_01 <-->|"PI-13"| n_PC_01
  n_SAC_02 -->|"PI-14"| n_PC_01
  n_SAC_02 -->|"PI-14"| n_PC_03
  n_PC_01 <-->|"PI-15"| n_PC_02
  n_PC_01 <-->|"PI-16"| n_PC_03
  n_PC_02 -->|"PI-17"| n_PC_03
  n_PC_01 -->|"PI-18"| n_PC_04
  n_PC_01 <-->|"PI-19"| n_PC_07
  n_SAC_07 <-->|"PI-20"| n_PC_01
  n_PC_01 -->|"PI-21"| n_PC_08
  n_PC_02 -->|"PI-21"| n_PC_08
  n_PC_03 -->|"PI-21"| n_PC_08
  n_PC_04 -->|"PI-21"| n_PC_08
  n_PC_07 -->|"PI-21"| n_PC_08
  n_PC_08 -->|"PI-22"| n_SAC_04
  n_PC_05 -->|"PI-23"| n_PC_09
  n_PC_05 -->|"PI-23"| n_PC_10
  n_PC_06 -->|"PI-23"| n_PC_09
  n_PC_06 -->|"PI-23"| n_PC_10
  n_PC_03 -->|"PI-24"| n_SAC_06
  n_PC_05 -->|"PI-24"| n_SAC_06
  n_PC_06 -->|"PI-24"| n_SAC_06
  linkStyle 0 stroke:#c0392b,stroke-width:2px
  linkStyle 1 stroke:#c0392b,stroke-width:2px
  linkStyle 2 stroke:#c0392b,stroke-width:2px
  linkStyle 3 stroke:#c0392b,stroke-width:2px
  linkStyle 4 stroke:#c0392b,stroke-width:2px
  linkStyle 5 stroke:#c0392b,stroke-width:2px
  linkStyle 6 stroke:#c0392b,stroke-width:2px
  linkStyle 7 stroke:#c0392b,stroke-width:2px
  linkStyle 8 stroke:#c0392b,stroke-width:2px
  linkStyle 9 stroke:#c0392b,stroke-width:2px
  linkStyle 10 stroke:#e67e22,stroke-width:2px
  linkStyle 11 stroke:#e67e22,stroke-width:2px
  linkStyle 12 stroke:#e67e22,stroke-width:2px
  linkStyle 13 stroke:#e67e22,stroke-width:2px
  linkStyle 14 stroke:#e67e22,stroke-width:2px
  linkStyle 15 stroke:#e67e22,stroke-width:2px
  linkStyle 16 stroke:#7d3c98,stroke-width:2px
  linkStyle 17 stroke:#7d3c98,stroke-width:2px
  linkStyle 18 stroke:#7d3c98,stroke-width:2px
  linkStyle 19 stroke:#7d3c98,stroke-width:2px
  linkStyle 20 stroke:#7d3c98,stroke-width:2px
  linkStyle 21 stroke:#7d3c98,stroke-width:2px
  linkStyle 22 stroke:#7d3c98,stroke-width:2px
  linkStyle 23 stroke:#7d3c98,stroke-width:2px
  linkStyle 24 stroke:#7d3c98,stroke-width:2px
  linkStyle 25 stroke:#7f8c8d,stroke-width:2px
  linkStyle 26 stroke:#7f8c8d,stroke-width:2px
  linkStyle 27 stroke:#7f8c8d,stroke-width:2px
  linkStyle 28 stroke:#7f8c8d,stroke-width:2px
  linkStyle 29 stroke:#7f8c8d,stroke-width:2px
  linkStyle 30 stroke:#7f8c8d,stroke-width:2px
  linkStyle 31 stroke:#7f8c8d,stroke-width:2px
  linkStyle 32 stroke:#7f8c8d,stroke-width:2px
  linkStyle 33 stroke:#7f8c8d,stroke-width:2px
  linkStyle 34 stroke:#7f8c8d,stroke-width:2px
  linkStyle 35 stroke:#7f8c8d,stroke-width:2px
  linkStyle 36 stroke:#7f8c8d,stroke-width:2px
  linkStyle 37 stroke:#7f8c8d,stroke-width:2px
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_SAC_05,n_SAC_03,n_SAC_01,n_SAC_02,n_SAC_07,n_SAC_04,n_SAC_06 dis
```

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

## 2. MPM blok şeması

#### 2.1 MPM — fiziksel bileşenler, alt bileşenleri ve arayüzler

Her fiziksel bileşen kutusunda alt bileşenleri listelenir; oklar üzerindeki kimlikler aşağıdaki tabloda (MPM_PA_Arayuzler).

```mermaid
flowchart LR
  subgraph sg_mpm["MPM (PC-03)"]
    direction LR
    n_MPC_01["<b>MPC-01 SSPA Sürücü Modülü</b><br/>· Giriş eşleme ve sınırlayıcı<br/>· PIN RF anahtarı<br/>· Sabit eğimli eşitleyici<br/>· Kalibre VGA<br/>· Kazanç katları<br/>· Bias ve sıralama devresi<br/>· Bant kenarı filtreleri<br/>· RF muhafaza"]
    n_MPC_02["<b>MPC-02 Mini-TWT</b><br/>· Elektron tabancası<br/>· Yavaş dalga yapısı<br/>· PPM odaklama yığını<br/>· RF giriş/çıkış geçişleri ve<br/>vakum pencereleri<br/>· 4 kademeli çökertilmiş<br/>kolektör<br/>· Vakum zarfı, getter / iyon<br/>pompası<br/>· HV uçları ve kapsülleme<br/>· Isıl/mekanik taban"]
    n_MPC_03["<b>MPC-03 Çıkış Katı</b><br/>· Çift yönlü kuplör<br/>· İleri/yansıyan güç<br/>dedektörleri<br/>· Sabit 18,5 GHz yüksek güç LPF<br/>· Yüksek güç çıkış konnektörü /<br/>geçiş<br/>· Isıl bağ elemanları"]
    n_MPC_04["<b>MPC-04 EPC</b><br/>· HV inverter<br/>· HV trafo ve doğrultucu/çarpıcı<br/>yığınları<br/>· Katot regülatörü ve çıkış<br/>filtresi<br/>· Isıtıcı beslemesi<br/>· Grid modülatörü<br/>· Koruma ve algılama<br/>· Bleeder ağları<br/>· HV kapsülleme ve yalıtım<br/>· Telemetri bölücüleri<br/>· EMI filtresi<br/>· İnrush sınırlayıcı ve giriş<br/>korumaları<br/>· Hold-up kondansatör bankı<br/>· DC bara<br/>· LV DC/DC dönüştürücüler<br/>· Senkronizasyon saati"]
    n_MPC_05["<b>MPC-05 Kontrol Kartı</b><br/>· MCU/FPGA<br/>· RS-422 alıcı-verici<br/>· Ayrık giriş arabirimleri<br/>· Programlanamaz inhibit lojiği<br/>· Donanım koruma<br/>karşılaştırıcıları<br/>· ADC ve ölçüm ön katı<br/>· Kalıcı bellek ve zaman sayacı<br/>· Bağımsız watchdog"]
    n_MPC_06["<b>MPC-06 MPM Yazılımı</b><br/>· Mod/sıralama yöneticisi<br/>· BIT yöneticisi<br/>· Koruma yöneticisi<br/>· Telemetri ve haberleşme<br/>· Arıza kaydı"]
    n_MPC_07["<b>MPC-07 Şasi ve Termal Yapı</b><br/>· Taban / soğuk plaka<br/>· Kapak ve EMI contası<br/>· X-ışını zırhı<br/>· Konnektör paneli<br/>· İç kablaj<br/>· Montaj elemanları<br/>· Sıcaklık sensörleri"]
  end
  n_ACT_01[/"<b>ACT-01</b><br/>EH Teknik Üreteci /<br/>Uyarıcı"/]
  n_ACT_02[/"<b>ACT-02</b><br/>TX Anteni + RF hattı"/]
  n_ACT_03[/"<b>ACT-03</b><br/>28 VDC Besleme"/]
  n_ACT_05[/"<b>ACT-05</b><br/>RWR LRU"/]
  n_ACT_06[/"<b>ACT-06</b><br/>Platform Ayrık<br/>Sinyalleri"/]
  n_ACT_07[/"<b>ACT-07</b><br/>Bakım Personeli /<br/>Yer Destek Ekipmanı"/]
  n_ACT_04[/"<b>ACT-04</b><br/>Soğutma Ortamı"/]
  n_ACT_08[/"<b>ACT-08</b><br/>Platform Yapısı /<br/>Montaj"/]
  n_ACT_01 -->|"MPI-01"| n_MPC_01
  n_MPC_01 -->|"MPI-02"| n_MPC_02
  n_MPC_02 -->|"MPI-03"| n_MPC_03
  n_MPC_03 -->|"MPI-04"| n_ACT_02
  n_ACT_03 -->|"MPI-05"| n_MPC_04
  n_MPC_04 -->|"MPI-06"| n_MPC_02
  n_MPC_04 -->|"MPI-07"| n_MPC_01
  n_MPC_04 -->|"MPI-07"| n_MPC_05
  n_ACT_05 <-->|"MPI-08"| n_MPC_05
  n_ACT_01 -->|"MPI-09"| n_MPC_05
  n_ACT_06 -->|"MPI-10"| n_MPC_05
  n_MPC_05 -->|"MPI-11"| n_MPC_01
  n_MPC_05 <-->|"MPI-12"| n_MPC_04
  n_MPC_03 -->|"MPI-13"| n_MPC_05
  n_MPC_06 <-->|"MPI-14"| n_MPC_05
  n_ACT_07 <-->|"MPI-15"| n_MPC_05
  n_MPC_01 -->|"MPI-16"| n_MPC_07
  n_MPC_02 -->|"MPI-16"| n_MPC_07
  n_MPC_03 -->|"MPI-16"| n_MPC_07
  n_MPC_04 -->|"MPI-16"| n_MPC_07
  n_MPC_05 -->|"MPI-16"| n_MPC_07
  n_MPC_07 -->|"MPI-17"| n_ACT_04
  n_MPC_07 <-->|"MPI-18"| n_ACT_08
  linkStyle 0 stroke:#c0392b,stroke-width:2px
  linkStyle 1 stroke:#c0392b,stroke-width:2px
  linkStyle 2 stroke:#c0392b,stroke-width:2px
  linkStyle 3 stroke:#c0392b,stroke-width:2px
  linkStyle 4 stroke:#e67e22,stroke-width:2px
  linkStyle 5 stroke:#e67e22,stroke-width:2px
  linkStyle 6 stroke:#e67e22,stroke-width:2px
  linkStyle 7 stroke:#e67e22,stroke-width:2px
  linkStyle 8 stroke:#2471a3,stroke-width:2px
  linkStyle 9 stroke:#2471a3,stroke-width:2px
  linkStyle 10 stroke:#2471a3,stroke-width:2px
  linkStyle 11 stroke:#2471a3,stroke-width:2px
  linkStyle 12 stroke:#2471a3,stroke-width:2px
  linkStyle 13 stroke:#2471a3,stroke-width:2px
  linkStyle 14 stroke:#2471a3,stroke-width:2px
  linkStyle 15 stroke:#2471a3,stroke-width:2px
  linkStyle 16 stroke:#7f8c8d,stroke-width:2px
  linkStyle 17 stroke:#7f8c8d,stroke-width:2px
  linkStyle 18 stroke:#7f8c8d,stroke-width:2px
  linkStyle 19 stroke:#7f8c8d,stroke-width:2px
  linkStyle 20 stroke:#7f8c8d,stroke-width:2px
  linkStyle 21 stroke:#7f8c8d,stroke-width:2px
  linkStyle 22 stroke:#7f8c8d,stroke-width:2px
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_01,n_ACT_02,n_ACT_03,n_ACT_05,n_ACT_06,n_ACT_07,n_ACT_04,n_ACT_08 dis
```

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

## 3. MPM fiziksel bileşenlerinin iç blok şemaları

Her şemada bileşenin kendi alt bileşenleri düz çerçevede; bağlandığı diğer bileşenlerin alt bileşenleri kesik çerçevede, dış birimler paralelkenar. Bağlantılar ALT_Arayuzler'den (SCI-xx).

#### 3.1 MPC-01 SSPA Sürücü Modülü

*Elektronik kart + RF modül*

```mermaid
flowchart LR
  subgraph sg_m["MPC-01 SSPA Sürücü Modülü"]
    direction LR
    n_SC_SSPA_01["<b>SC-SSPA-01</b><br/>Giriş eşleme ve<br/>sınırlayıcı"]
    n_SC_SSPA_02["<b>SC-SSPA-02</b><br/>PIN RF anahtarı"]
    n_SC_SSPA_03["<b>SC-SSPA-03</b><br/>Sabit eğimli<br/>eşitleyici"]
    n_SC_SSPA_04["<b>SC-SSPA-04</b><br/>Kalibre VGA"]
    n_SC_SSPA_05["<b>SC-SSPA-05</b><br/>Kazanç katları"]
    n_SC_SSPA_06["<b>SC-SSPA-06</b><br/>Bias ve sıralama<br/>devresi"]
    n_SC_SSPA_07["<b>SC-SSPA-07</b><br/>Bant kenarı filtreleri"]
    n_SC_SSPA_08["<b>SC-SSPA-08</b><br/>RF muhafaza"]
  end
  subgraph sg_n_MPC_02["MPC-02 Mini-TWT"]
    direction TB
    n_SC_TWT_04["<b>SC-TWT-04</b><br/>RF giriş/çıkış<br/>geçişleri ve vakum<br/>pencereleri"]
  end
  style sg_n_MPC_02 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_05["MPC-05 Kontrol Kartı"]
    direction TB
    n_SC_CTL_06["<b>SC-CTL-06</b><br/>ADC ve ölçüm ön katı"]
    n_SC_CTL_04["<b>SC-CTL-04</b><br/>Programlanamaz inhibit<br/>lojiği"]
    n_SC_CTL_01["<b>SC-CTL-01</b><br/>MCU/FPGA"]
    n_SC_CTL_05["<b>SC-CTL-05</b><br/>Donanım koruma<br/>karşılaştırıcıları"]
  end
  style sg_n_MPC_05 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_07["MPC-07 Şasi ve Termal Yapı"]
    direction TB
    n_SC_CHS_01["<b>SC-CHS-01</b><br/>Taban / soğuk plaka"]
  end
  style sg_n_MPC_07 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_04["MPC-04 EPC"]
    direction TB
    n_SC_LV_05["<b>SC-LV-05</b><br/>LV DC/DC<br/>dönüştürücüler"]
  end
  style sg_n_MPC_04 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  n_ACT_01[/"<b>ACT-01</b><br/>EH Teknik Üreteci /<br/>Uyarıcı"/]
  n_ACT_01 -->|"RF giriş (−60…+3<br/>dBm)"| n_SC_SSPA_01
  n_SC_SSPA_01 -->|"Sınırlanmış RF"| n_SC_SSPA_02
  n_SC_SSPA_02 -->|"Anahtarlanmış RF"| n_SC_SSPA_04
  n_SC_SSPA_04 -->|"Seviyesi ayarlı RF"| n_SC_SSPA_03
  n_SC_SSPA_03 -->|"Eğimi düzeltilmiş RF"| n_SC_SSPA_05
  n_SC_SSPA_05 -->|"Yükseltilmiş RF"| n_SC_SSPA_07
  n_SC_SSPA_07 -->|"RF sürüş ≈ +12 dBm"| n_SC_TWT_04
  n_SC_SSPA_06 -->|"Gate/drain bias<br/>(gate önce)"| n_SC_SSPA_05
  n_SC_SSPA_04 -->|"Giriş seviyesi<br/>dedektörü"| n_SC_CTL_06
  n_SC_SSPA_08 -->|"Muhafaza ısıl bağı"| n_SC_CHS_01
  n_SC_LV_05 -->|"SSPA drain/gate<br/>beslemeleri"| n_SC_SSPA_06
  n_SC_CTL_04 -->|"Donanım inhibiti:<br/>bias kesme"| n_SC_SSPA_06
  n_SC_CTL_01 -->|"Blanking / susturma"| n_SC_SSPA_02
  n_SC_CTL_01 -->|"Kazanç ayarı (VGA)"| n_SC_SSPA_04
  n_SC_CTL_05 -->|"Koruma kesmesi (RF)"| n_SC_SSPA_02
  linkStyle 0 stroke:#c0392b,stroke-width:2px
  linkStyle 1 stroke:#c0392b,stroke-width:2px
  linkStyle 2 stroke:#c0392b,stroke-width:2px
  linkStyle 3 stroke:#c0392b,stroke-width:2px
  linkStyle 4 stroke:#c0392b,stroke-width:2px
  linkStyle 5 stroke:#c0392b,stroke-width:2px
  linkStyle 6 stroke:#c0392b,stroke-width:2px
  linkStyle 7 stroke:#e67e22,stroke-width:2px
  linkStyle 8 stroke:#138d75,stroke-width:2px
  linkStyle 9 stroke:#7f8c8d,stroke-width:2px
  linkStyle 10 stroke:#e67e22,stroke-width:2px
  linkStyle 11 stroke:#2471a3,stroke-width:2px
  linkStyle 12 stroke:#2471a3,stroke-width:2px
  linkStyle 13 stroke:#2471a3,stroke-width:2px
  linkStyle 14 stroke:#2471a3,stroke-width:2px
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_01 dis
```

| Kimlik | Kaynak | Yön | Hedef | Tür | Akış |
|---|---|---|---|---|---|
| SCI-01 | ACT-01 | → | SC-SSPA-01 | RF | RF giriş (−60…+3 dBm) |
| SCI-02 | SC-SSPA-01 | → | SC-SSPA-02 | RF | Sınırlanmış RF |
| SCI-03 | SC-SSPA-02 | → | SC-SSPA-04 | RF | Anahtarlanmış RF |
| SCI-04 | SC-SSPA-04 | → | SC-SSPA-03 | RF | Seviyesi ayarlı RF |
| SCI-05 | SC-SSPA-03 | → | SC-SSPA-05 | RF | Eğimi düzeltilmiş RF |
| SCI-06 | SC-SSPA-05 | → | SC-SSPA-07 | RF | Yükseltilmiş RF |
| SCI-07 | SC-SSPA-07 | → | SC-TWT-04 | RF | RF sürüş ≈ +12 dBm |
| SCI-08 | SC-SSPA-06 | → | SC-SSPA-05 | Güç | Gate/drain bias (gate önce) |
| SCI-09 | SC-SSPA-04 | → | SC-CTL-06 | Ölçüm | Giriş seviyesi dedektörü |
| SCI-10 | SC-SSPA-08 | → | SC-CHS-01 | Isı | Muhafaza ısıl bağı |
| SCI-38 | SC-LV-05 | → | SC-SSPA-06 | Güç | SSPA drain/gate beslemeleri |
| SCI-62 | SC-CTL-04 | → | SC-SSPA-06 | Kontrol | Donanım inhibiti: bias kesme |
| SCI-64 | SC-CTL-01 | → | SC-SSPA-02 | Kontrol | Blanking / susturma |
| SCI-65 | SC-CTL-01 | → | SC-SSPA-04 | Kontrol | Kazanç ayarı (VGA) |
| SCI-69 | SC-CTL-05 | → | SC-SSPA-02 | Kontrol | Koruma kesmesi (RF) |

#### 3.2 MPC-02 Mini-TWT

*RF yükselteç tüpü (6–18 GHz helis TWT)*

```mermaid
flowchart LR
  subgraph sg_m["MPC-02 Mini-TWT"]
    direction LR
    n_SC_TWT_01["<b>SC-TWT-01</b><br/>Elektron tabancası"]
    n_SC_TWT_02["<b>SC-TWT-02</b><br/>Yavaş dalga yapısı"]
    n_SC_TWT_03["<b>SC-TWT-03</b><br/>PPM odaklama yığını"]
    n_SC_TWT_04["<b>SC-TWT-04</b><br/>RF giriş/çıkış<br/>geçişleri ve vakum<br/>pencereleri"]
    n_SC_TWT_05["<b>SC-TWT-05</b><br/>4 kademeli çökertilmiş<br/>kolektör"]
    n_SC_TWT_06["<b>SC-TWT-06</b><br/>Vakum zarfı, getter /<br/>iyon pompası"]
    n_SC_TWT_07["<b>SC-TWT-07</b><br/>HV uçları ve<br/>kapsülleme"]
    n_SC_TWT_08["<b>SC-TWT-08</b><br/>Isıl/mekanik taban"]
  end
  subgraph sg_n_MPC_01["MPC-01 SSPA Sürücü Modülü"]
    direction TB
    n_SC_SSPA_07["<b>SC-SSPA-07</b><br/>Bant kenarı filtreleri"]
  end
  style sg_n_MPC_01 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_03["MPC-03 Çıkış Katı"]
    direction TB
    n_SC_OUT_03["<b>SC-OUT-03</b><br/>Sabit 18,5 GHz yüksek<br/>güç LPF"]
  end
  style sg_n_MPC_03 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_04["MPC-04 EPC"]
    direction TB
    n_SC_EPC_06["<b>SC-EPC-06</b><br/>Koruma ve algılama"]
    n_SC_EPC_03["<b>SC-EPC-03</b><br/>Katot regülatörü ve<br/>çıkış filtresi"]
    n_SC_EPC_02["<b>SC-EPC-02</b><br/>HV trafo ve<br/>doğrultucu/çarpıcı<br/>yığınları"]
    n_SC_EPC_04["<b>SC-EPC-04</b><br/>Isıtıcı beslemesi"]
    n_SC_EPC_05["<b>SC-EPC-05</b><br/>Grid modülatörü"]
  end
  style sg_n_MPC_04 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_07["MPC-07 Şasi ve Termal Yapı"]
    direction TB
    n_SC_CHS_01["<b>SC-CHS-01</b><br/>Taban / soğuk plaka"]
    n_SC_CHS_03["<b>SC-CHS-03</b><br/>X-ışını zırhı"]
  end
  style sg_n_MPC_07 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  n_SC_SSPA_07 -->|"RF sürüş ≈ +12 dBm"| n_SC_TWT_04
  n_SC_TWT_04 -->|"RF giriş (giriş<br/>penceresi)"| n_SC_TWT_02
  n_SC_TWT_02 -->|"Yükseltilmiş RF<br/>(çıkış penceresi)"| n_SC_TWT_04
  n_SC_TWT_04 -->|"Yüksek güç RF"| n_SC_OUT_03
  n_SC_TWT_07 -->|"Katot HV, ısıtıcı,<br/>grid"| n_SC_TWT_01
  n_SC_TWT_07 -->|"Kolektör gerilimleri<br/>(4 kademe)"| n_SC_TWT_05
  n_SC_TWT_01 -->|"Elektron demeti"| n_SC_TWT_02
  n_SC_TWT_03 -->|"Odaklama alanı"| n_SC_TWT_02
  n_SC_TWT_02 -->|"Harcanmış demet"| n_SC_TWT_05
  n_SC_TWT_06 -->|"Vakum"| n_SC_TWT_02
  n_SC_TWT_02 -->|"Helis akımı (dönüş<br/>yolu)"| n_SC_EPC_06
  n_SC_TWT_05 -->|"Kolektör ısısı"| n_SC_TWT_08
  n_SC_TWT_08 -->|"Tüp ısısı"| n_SC_CHS_01
  n_SC_EPC_03 -->|"Katot HV (≈ −6 kV)"| n_SC_TWT_07
  n_SC_EPC_02 -->|"Kolektör HV (4<br/>kademe)"| n_SC_TWT_07
  n_SC_EPC_04 -->|"Isıtıcı (katot<br/>potansiyelinde)"| n_SC_TWT_07
  n_SC_EPC_05 -->|"Grid (ışın aç/kes)"| n_SC_TWT_07
  n_SC_CHS_03 -->|"X-ışını zırhı"| n_SC_TWT_02
  linkStyle 0 stroke:#c0392b,stroke-width:2px
  linkStyle 1 stroke:#c0392b,stroke-width:2px
  linkStyle 2 stroke:#c0392b,stroke-width:2px
  linkStyle 3 stroke:#c0392b,stroke-width:2px
  linkStyle 4 stroke:#e67e22,stroke-width:2px
  linkStyle 5 stroke:#e67e22,stroke-width:2px
  linkStyle 6 stroke:#b7950b,stroke-width:2px
  linkStyle 7 stroke:#b7950b,stroke-width:2px
  linkStyle 8 stroke:#b7950b,stroke-width:2px
  linkStyle 9 stroke:#a6acaf,stroke-width:2px
  linkStyle 10 stroke:#138d75,stroke-width:2px
  linkStyle 11 stroke:#7f8c8d,stroke-width:2px
  linkStyle 12 stroke:#7f8c8d,stroke-width:2px
  linkStyle 13 stroke:#e67e22,stroke-width:2px
  linkStyle 14 stroke:#e67e22,stroke-width:2px
  linkStyle 15 stroke:#e67e22,stroke-width:2px
  linkStyle 16 stroke:#2471a3,stroke-width:2px
  linkStyle 17 stroke:#a6acaf,stroke-width:2px
```

| Kimlik | Kaynak | Yön | Hedef | Tür | Akış |
|---|---|---|---|---|---|
| SCI-07 | SC-SSPA-07 | → | SC-TWT-04 | RF | RF sürüş ≈ +12 dBm |
| SCI-11 | SC-TWT-04 | → | SC-TWT-02 | RF | RF giriş (giriş penceresi) |
| SCI-12 | SC-TWT-02 | → | SC-TWT-04 | RF | Yükseltilmiş RF (çıkış penceresi) |
| SCI-13 | SC-TWT-04 | → | SC-OUT-03 | RF | Yüksek güç RF |
| SCI-14 | SC-TWT-07 | → | SC-TWT-01 | Güç | Katot HV, ısıtıcı, grid |
| SCI-15 | SC-TWT-07 | → | SC-TWT-05 | Güç | Kolektör gerilimleri (4 kademe) |
| SCI-16 | SC-TWT-01 | → | SC-TWT-02 | Işın | Elektron demeti |
| SCI-17 | SC-TWT-03 | → | SC-TWT-02 | Işın | Odaklama alanı |
| SCI-18 | SC-TWT-02 | → | SC-TWT-05 | Işın | Harcanmış demet |
| SCI-19 | SC-TWT-06 | → | SC-TWT-02 | Mekanik | Vakum |
| SCI-20 | SC-TWT-02 | → | SC-EPC-06 | Ölçüm | Helis akımı (dönüş yolu) |
| SCI-21 | SC-TWT-05 | → | SC-TWT-08 | Isı | Kolektör ısısı |
| SCI-22 | SC-TWT-08 | → | SC-CHS-01 | Isı | Tüp ısısı |
| SCI-45 | SC-EPC-03 | → | SC-TWT-07 | Güç | Katot HV (≈ −6 kV) |
| SCI-46 | SC-EPC-02 | → | SC-TWT-07 | Güç | Kolektör HV (4 kademe) |
| SCI-47 | SC-EPC-04 | → | SC-TWT-07 | Güç | Isıtıcı (katot potansiyelinde) |
| SCI-48 | SC-EPC-05 | → | SC-TWT-07 | Kontrol | Grid (ışın aç/kes) |
| SCI-92 | SC-CHS-03 | → | SC-TWT-02 | Mekanik | X-ışını zırhı |

#### 3.3 MPC-03 Çıkış Katı

*RF montaj grubu (LPF + kuplör + dedektörler + çıkış konnektörü)*

```mermaid
flowchart LR
  subgraph sg_m["MPC-03 Çıkış Katı"]
    direction LR
    n_SC_OUT_01["<b>SC-OUT-01</b><br/>Çift yönlü kuplör"]
    n_SC_OUT_02["<b>SC-OUT-02</b><br/>İleri/yansıyan güç<br/>dedektörleri"]
    n_SC_OUT_03["<b>SC-OUT-03</b><br/>Sabit 18,5 GHz yüksek<br/>güç LPF"]
    n_SC_OUT_04["<b>SC-OUT-04</b><br/>Yüksek güç çıkış<br/>konnektörü / geçiş"]
    n_SC_OUT_05["<b>SC-OUT-05</b><br/>Isıl bağ elemanları"]
  end
  subgraph sg_n_MPC_02["MPC-02 Mini-TWT"]
    direction TB
    n_SC_TWT_04["<b>SC-TWT-04</b><br/>RF giriş/çıkış<br/>geçişleri ve vakum<br/>pencereleri"]
  end
  style sg_n_MPC_02 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_05["MPC-05 Kontrol Kartı"]
    direction TB
    n_SC_CTL_05["<b>SC-CTL-05</b><br/>Donanım koruma<br/>karşılaştırıcıları"]
    n_SC_CTL_06["<b>SC-CTL-06</b><br/>ADC ve ölçüm ön katı"]
  end
  style sg_n_MPC_05 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_07["MPC-07 Şasi ve Termal Yapı"]
    direction TB
    n_SC_CHS_01["<b>SC-CHS-01</b><br/>Taban / soğuk plaka"]
  end
  style sg_n_MPC_07 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  n_ACT_02[/"<b>ACT-02</b><br/>TX Anteni + RF hattı"/]
  n_SC_TWT_04 -->|"Yüksek güç RF"| n_SC_OUT_03
  n_SC_OUT_03 -->|"Süzülmüş RF"| n_SC_OUT_01
  n_SC_OUT_01 -->|"Çıkış RF"| n_SC_OUT_04
  n_SC_OUT_04 -->|"RF çıkış (flanş),<br/>yansıyan güç geri<br/>döner"| n_ACT_02
  n_SC_OUT_01 -->|"İleri / yansıyan<br/>örnek"| n_SC_OUT_02
  n_SC_OUT_02 -->|"Yansıyan güç<br/>(koruma)"| n_SC_CTL_05
  n_SC_OUT_02 -->|"İleri ve yansıyan<br/>güç (telemetri)"| n_SC_CTL_06
  n_SC_OUT_03 -->|"LPF kaybı"| n_SC_OUT_05
  n_SC_OUT_05 -->|"Çıkış katı ısısı"| n_SC_CHS_01
  linkStyle 0 stroke:#c0392b,stroke-width:2px
  linkStyle 1 stroke:#c0392b,stroke-width:2px
  linkStyle 2 stroke:#c0392b,stroke-width:2px
  linkStyle 3 stroke:#c0392b,stroke-width:2px
  linkStyle 4 stroke:#c0392b,stroke-width:2px
  linkStyle 5 stroke:#138d75,stroke-width:2px
  linkStyle 6 stroke:#138d75,stroke-width:2px
  linkStyle 7 stroke:#7f8c8d,stroke-width:2px
  linkStyle 8 stroke:#7f8c8d,stroke-width:2px
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_02 dis
```

| Kimlik | Kaynak | Yön | Hedef | Tür | Akış |
|---|---|---|---|---|---|
| SCI-13 | SC-TWT-04 | → | SC-OUT-03 | RF | Yüksek güç RF |
| SCI-23 | SC-OUT-03 | → | SC-OUT-01 | RF | Süzülmüş RF |
| SCI-24 | SC-OUT-01 | → | SC-OUT-04 | RF | Çıkış RF |
| SCI-25 | SC-OUT-04 | → | ACT-02 | RF | RF çıkış (flanş); yansıyan güç geri döner |
| SCI-26 | SC-OUT-01 | → | SC-OUT-02 | RF | İleri / yansıyan örnek |
| SCI-27 | SC-OUT-02 | → | SC-CTL-05 | Ölçüm | Yansıyan güç (koruma) |
| SCI-28 | SC-OUT-02 | → | SC-CTL-06 | Ölçüm | İleri ve yansıyan güç (telemetri) |
| SCI-29 | SC-OUT-03 | → | SC-OUT-05 | Isı | LPF kaybı |
| SCI-30 | SC-OUT-05 | → | SC-CHS-01 | Isı | Çıkış katı ısısı |

#### 3.4 MPC-04 EPC

*Güç kaynağı: giriş/LV bölümü (elektronik kart) + HV bölümü (kapsüllü)*

```mermaid
flowchart LR
  subgraph sg_m["MPC-04 EPC"]
    direction LR
    subgraph sg_SC_EPC["HV bölümü"]
      direction LR
      n_SC_EPC_01["<b>SC-EPC-01</b><br/>HV inverter"]
      n_SC_EPC_02["<b>SC-EPC-02</b><br/>HV trafo ve<br/>doğrultucu/çarpıcı<br/>yığınları"]
      n_SC_EPC_03["<b>SC-EPC-03</b><br/>Katot regülatörü ve<br/>çıkış filtresi"]
      n_SC_EPC_04["<b>SC-EPC-04</b><br/>Isıtıcı beslemesi"]
      n_SC_EPC_05["<b>SC-EPC-05</b><br/>Grid modülatörü"]
      n_SC_EPC_06["<b>SC-EPC-06</b><br/>Koruma ve algılama"]
      n_SC_EPC_07["<b>SC-EPC-07</b><br/>Bleeder ağları"]
      n_SC_EPC_08["<b>SC-EPC-08</b><br/>HV kapsülleme ve<br/>yalıtım"]
      n_SC_EPC_09["<b>SC-EPC-09</b><br/>Telemetri bölücüleri"]
    end
    subgraph sg_SC_LV["Giriş/LV bölümü"]
      direction LR
      n_SC_LV_01["<b>SC-LV-01</b><br/>EMI filtresi"]
      n_SC_LV_02["<b>SC-LV-02</b><br/>İnrush sınırlayıcı ve<br/>giriş korumaları"]
      n_SC_LV_03["<b>SC-LV-03</b><br/>Hold-up kondansatör<br/>bankı"]
      n_SC_LV_04["<b>SC-LV-04</b><br/>DC bara"]
      n_SC_LV_05["<b>SC-LV-05</b><br/>LV DC/DC<br/>dönüştürücüler"]
      n_SC_LV_06["<b>SC-LV-06</b><br/>Senkronizasyon saati"]
    end
  end
  subgraph sg_n_MPC_02["MPC-02 Mini-TWT"]
    direction TB
    n_SC_TWT_02["<b>SC-TWT-02</b><br/>Yavaş dalga yapısı"]
    n_SC_TWT_07["<b>SC-TWT-07</b><br/>HV uçları ve<br/>kapsülleme"]
  end
  style sg_n_MPC_02 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_01["MPC-01 SSPA Sürücü Modülü"]
    direction TB
    n_SC_SSPA_06["<b>SC-SSPA-06</b><br/>Bias ve sıralama<br/>devresi"]
  end
  style sg_n_MPC_01 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_05["MPC-05 Kontrol Kartı"]
    direction TB
    n_SC_CTL_01["<b>SC-CTL-01</b><br/>MCU/FPGA"]
    n_SC_CTL_05["<b>SC-CTL-05</b><br/>Donanım koruma<br/>karşılaştırıcıları"]
    n_SC_CTL_06["<b>SC-CTL-06</b><br/>ADC ve ölçüm ön katı"]
    n_SC_CTL_04["<b>SC-CTL-04</b><br/>Programlanamaz inhibit<br/>lojiği"]
  end
  style sg_n_MPC_05 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_07["MPC-07 Şasi ve Termal Yapı"]
    direction TB
    n_SC_CHS_01["<b>SC-CHS-01</b><br/>Taban / soğuk plaka"]
  end
  style sg_n_MPC_07 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  n_ACT_03[/"<b>ACT-03</b><br/>28 VDC Besleme"/]
  n_SC_TWT_02 -->|"Helis akımı (dönüş<br/>yolu)"| n_SC_EPC_06
  n_ACT_03 -->|"28 VDC besleme"| n_SC_LV_01
  n_SC_LV_01 -->|"Filtrelenmiş 28 VDC"| n_SC_LV_02
  n_SC_LV_02 -->|"Korumalı 28 VDC"| n_SC_LV_04
  n_SC_LV_04 -->|"Şarj"| n_SC_LV_03
  n_SC_LV_03 -->|"Kesintide besleme<br/>(hold-up)"| n_SC_LV_05
  n_SC_LV_04 -->|"DC bara"| n_SC_LV_05
  n_SC_LV_04 -->|"DC bara (HV için)"| n_SC_EPC_01
  n_SC_LV_05 -->|"SSPA drain/gate<br/>beslemeleri"| n_SC_SSPA_06
  n_SC_LV_05 -->|"Kontrol beslemeleri"| n_SC_CTL_01
  n_SC_LV_06 -->|"Senkron saat"| n_SC_LV_05
  n_SC_LV_06 -->|"Senkron saat"| n_SC_EPC_01
  n_SC_EPC_01 -->|"Yüksek frekanslı AC"| n_SC_EPC_02
  n_SC_EPC_01 -->|"Isıtıcı sargısı"| n_SC_EPC_04
  n_SC_EPC_02 -->|"Ham katot HV"| n_SC_EPC_03
  n_SC_EPC_03 -->|"Katot HV (≈ −6 kV)"| n_SC_TWT_07
  n_SC_EPC_02 -->|"Kolektör HV (4<br/>kademe)"| n_SC_TWT_07
  n_SC_EPC_04 -->|"Isıtıcı (katot<br/>potansiyelinde)"| n_SC_TWT_07
  n_SC_EPC_05 -->|"Grid (ışın aç/kes)"| n_SC_TWT_07
  n_SC_EPC_03 -->|"HV deşarj yolu"| n_SC_EPC_07
  n_SC_EPC_08 -->|"Kapsülleme / yalıtım"| n_SC_EPC_02
  n_SC_EPC_06 -->|"Hızlı HV kesme"| n_SC_EPC_01
  n_SC_EPC_06 -->|"Helis akımı, ark"| n_SC_CTL_05
  n_SC_EPC_02 -->|"Gerilim / akım<br/>örnekleri"| n_SC_EPC_09
  n_SC_EPC_09 -->|"Vk, kolektör<br/>akımları"| n_SC_CTL_06
  n_SC_EPC_01 -->|"Dönüştürücü<br/>kayıpları"| n_SC_CHS_01
  n_SC_CTL_04 -->|"Donanım inhibiti:<br/>ışın kesme"| n_SC_EPC_05
  n_SC_CTL_01 -->|"HV aç/kapa, sıralama"| n_SC_EPC_01
  n_SC_CTL_01 -->|"Grid tetiği (izole)"| n_SC_EPC_05
  n_SC_CTL_05 -->|"Koruma kesmesi (HV)"| n_SC_EPC_01
  linkStyle 0 stroke:#138d75,stroke-width:2px
  linkStyle 1 stroke:#e67e22,stroke-width:2px
  linkStyle 2 stroke:#e67e22,stroke-width:2px
  linkStyle 3 stroke:#e67e22,stroke-width:2px
  linkStyle 4 stroke:#e67e22,stroke-width:2px
  linkStyle 5 stroke:#e67e22,stroke-width:2px
  linkStyle 6 stroke:#e67e22,stroke-width:2px
  linkStyle 7 stroke:#e67e22,stroke-width:2px
  linkStyle 8 stroke:#e67e22,stroke-width:2px
  linkStyle 9 stroke:#e67e22,stroke-width:2px
  linkStyle 10 stroke:#2471a3,stroke-width:2px
  linkStyle 11 stroke:#2471a3,stroke-width:2px
  linkStyle 12 stroke:#e67e22,stroke-width:2px
  linkStyle 13 stroke:#e67e22,stroke-width:2px
  linkStyle 14 stroke:#e67e22,stroke-width:2px
  linkStyle 15 stroke:#e67e22,stroke-width:2px
  linkStyle 16 stroke:#e67e22,stroke-width:2px
  linkStyle 17 stroke:#e67e22,stroke-width:2px
  linkStyle 18 stroke:#2471a3,stroke-width:2px
  linkStyle 19 stroke:#e67e22,stroke-width:2px
  linkStyle 20 stroke:#a6acaf,stroke-width:2px
  linkStyle 21 stroke:#2471a3,stroke-width:2px
  linkStyle 22 stroke:#138d75,stroke-width:2px
  linkStyle 23 stroke:#138d75,stroke-width:2px
  linkStyle 24 stroke:#138d75,stroke-width:2px
  linkStyle 25 stroke:#7f8c8d,stroke-width:2px
  linkStyle 26 stroke:#2471a3,stroke-width:2px
  linkStyle 27 stroke:#2471a3,stroke-width:2px
  linkStyle 28 stroke:#2471a3,stroke-width:2px
  linkStyle 29 stroke:#2471a3,stroke-width:2px
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_03 dis
```

| Kimlik | Kaynak | Yön | Hedef | Tür | Akış |
|---|---|---|---|---|---|
| SCI-20 | SC-TWT-02 | → | SC-EPC-06 | Ölçüm | Helis akımı (dönüş yolu) |
| SCI-31 | ACT-03 | → | SC-LV-01 | Güç | 28 VDC besleme |
| SCI-32 | SC-LV-01 | → | SC-LV-02 | Güç | Filtrelenmiş 28 VDC |
| SCI-33 | SC-LV-02 | → | SC-LV-04 | Güç | Korumalı 28 VDC |
| SCI-34 | SC-LV-04 | → | SC-LV-03 | Güç | Şarj |
| SCI-35 | SC-LV-03 | → | SC-LV-05 | Güç | Kesintide besleme (hold-up) |
| SCI-36 | SC-LV-04 | → | SC-LV-05 | Güç | DC bara |
| SCI-37 | SC-LV-04 | → | SC-EPC-01 | Güç | DC bara (HV için) |
| SCI-38 | SC-LV-05 | → | SC-SSPA-06 | Güç | SSPA drain/gate beslemeleri |
| SCI-39 | SC-LV-05 | → | SC-CTL-01 | Güç | Kontrol beslemeleri |
| SCI-40 | SC-LV-06 | → | SC-LV-05 | Kontrol | Senkron saat |
| SCI-41 | SC-LV-06 | → | SC-EPC-01 | Kontrol | Senkron saat |
| SCI-42 | SC-EPC-01 | → | SC-EPC-02 | Güç | Yüksek frekanslı AC |
| SCI-43 | SC-EPC-01 | → | SC-EPC-04 | Güç | Isıtıcı sargısı |
| SCI-44 | SC-EPC-02 | → | SC-EPC-03 | Güç | Ham katot HV |
| SCI-45 | SC-EPC-03 | → | SC-TWT-07 | Güç | Katot HV (≈ −6 kV) |
| SCI-46 | SC-EPC-02 | → | SC-TWT-07 | Güç | Kolektör HV (4 kademe) |
| SCI-47 | SC-EPC-04 | → | SC-TWT-07 | Güç | Isıtıcı (katot potansiyelinde) |
| SCI-48 | SC-EPC-05 | → | SC-TWT-07 | Kontrol | Grid (ışın aç/kes) |
| SCI-49 | SC-EPC-03 | → | SC-EPC-07 | Güç | HV deşarj yolu |
| SCI-50 | SC-EPC-08 | → | SC-EPC-02 | Mekanik | Kapsülleme / yalıtım |
| SCI-51 | SC-EPC-06 | → | SC-EPC-01 | Kontrol | Hızlı HV kesme |
| SCI-52 | SC-EPC-06 | → | SC-CTL-05 | Ölçüm | Helis akımı, ark |
| SCI-53 | SC-EPC-02 | → | SC-EPC-09 | Ölçüm | Gerilim / akım örnekleri |
| SCI-54 | SC-EPC-09 | → | SC-CTL-06 | Ölçüm | Vk, kolektör akımları |
| SCI-55 | SC-EPC-01 | → | SC-CHS-01 | Isı | Dönüştürücü kayıpları |
| SCI-63 | SC-CTL-04 | → | SC-EPC-05 | Kontrol | Donanım inhibiti: ışın kesme |
| SCI-66 | SC-CTL-01 | → | SC-EPC-01 | Kontrol | HV aç/kapa, sıralama |
| SCI-67 | SC-CTL-01 | → | SC-EPC-05 | Kontrol | Grid tetiği (izole) |
| SCI-68 | SC-CTL-05 | → | SC-EPC-01 | Kontrol | Koruma kesmesi (HV) |

#### 3.5 MPC-05 Kontrol Kartı

*Elektronik kart*

```mermaid
flowchart LR
  subgraph sg_m["MPC-05 Kontrol Kartı"]
    direction LR
    n_SC_CTL_01["<b>SC-CTL-01</b><br/>MCU/FPGA"]
    n_SC_CTL_02["<b>SC-CTL-02</b><br/>RS-422 alıcı-verici"]
    n_SC_CTL_03["<b>SC-CTL-03</b><br/>Ayrık giriş<br/>arabirimleri"]
    n_SC_CTL_04["<b>SC-CTL-04</b><br/>Programlanamaz inhibit<br/>lojiği"]
    n_SC_CTL_05["<b>SC-CTL-05</b><br/>Donanım koruma<br/>karşılaştırıcıları"]
    n_SC_CTL_06["<b>SC-CTL-06</b><br/>ADC ve ölçüm ön katı"]
    n_SC_CTL_07["<b>SC-CTL-07</b><br/>Kalıcı bellek ve zaman<br/>sayacı"]
    n_SC_CTL_08["<b>SC-CTL-08</b><br/>Bağımsız watchdog"]
  end
  subgraph sg_n_MPC_01["MPC-01 SSPA Sürücü Modülü"]
    direction TB
    n_SC_SSPA_04["<b>SC-SSPA-04</b><br/>Kalibre VGA"]
    n_SC_SSPA_06["<b>SC-SSPA-06</b><br/>Bias ve sıralama<br/>devresi"]
    n_SC_SSPA_02["<b>SC-SSPA-02</b><br/>PIN RF anahtarı"]
  end
  style sg_n_MPC_01 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_03["MPC-03 Çıkış Katı"]
    direction TB
    n_SC_OUT_02["<b>SC-OUT-02</b><br/>İleri/yansıyan güç<br/>dedektörleri"]
  end
  style sg_n_MPC_03 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_04["MPC-04 EPC"]
    direction TB
    n_SC_LV_05["<b>SC-LV-05</b><br/>LV DC/DC<br/>dönüştürücüler"]
    n_SC_EPC_06["<b>SC-EPC-06</b><br/>Koruma ve algılama"]
    n_SC_EPC_09["<b>SC-EPC-09</b><br/>Telemetri bölücüleri"]
    n_SC_EPC_05["<b>SC-EPC-05</b><br/>Grid modülatörü"]
    n_SC_EPC_01["<b>SC-EPC-01</b><br/>HV inverter"]
  end
  style sg_n_MPC_04 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_07["MPC-07 Şasi ve Termal Yapı"]
    direction TB
    n_SC_CHS_07["<b>SC-CHS-07</b><br/>Sıcaklık sensörleri"]
  end
  style sg_n_MPC_07 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_06["MPC-06 MPM Yazılımı"]
    direction TB
    n_SC_SW_04["<b>SC-SW-04</b><br/>Telemetri ve<br/>haberleşme"]
    n_SC_SW_05["<b>SC-SW-05</b><br/>Arıza kaydı"]
    n_SC_SW_02["<b>SC-SW-02</b><br/>BIT yöneticisi"]
    n_SC_SW_03["<b>SC-SW-03</b><br/>Koruma yöneticisi"]
    n_SC_SW_01["<b>SC-SW-01</b><br/>Mod/sıralama<br/>yöneticisi"]
  end
  style sg_n_MPC_06 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  n_ACT_05[/"<b>ACT-05</b><br/>RWR LRU"/]
  n_ACT_01[/"<b>ACT-01</b><br/>EH Teknik Üreteci /<br/>Uyarıcı"/]
  n_ACT_06[/"<b>ACT-06</b><br/>Platform Ayrık<br/>Sinyalleri"/]
  n_ACT_07[/"<b>ACT-07</b><br/>Bakım Personeli /<br/>Yer Destek Ekipmanı"/]
  n_SC_SSPA_04 -->|"Giriş seviyesi<br/>dedektörü"| n_SC_CTL_06
  n_SC_OUT_02 -->|"Yansıyan güç<br/>(koruma)"| n_SC_CTL_05
  n_SC_OUT_02 -->|"İleri ve yansıyan<br/>güç (telemetri)"| n_SC_CTL_06
  n_SC_LV_05 -->|"Kontrol beslemeleri"| n_SC_CTL_01
  n_SC_EPC_06 -->|"Helis akımı, ark"| n_SC_CTL_05
  n_SC_EPC_09 -->|"Vk, kolektör<br/>akımları"| n_SC_CTL_06
  n_ACT_05 <-->|"RS-422 komut ↔<br/>telemetri"| n_SC_CTL_02
  n_SC_CTL_02 <-->|"Mesajlar"| n_SC_CTL_01
  n_ACT_01 -->|"Blanking (TTL)"| n_SC_CTL_03
  n_ACT_06 -->|"EMCON, WoW, Master<br/>Arm"| n_SC_CTL_03
  n_SC_CTL_03 -->|"TX, blanking"| n_SC_CTL_01
  n_SC_CTL_03 -->|"EMCON, WoW"| n_SC_CTL_04
  n_SC_CTL_04 -->|"Donanım inhibiti:<br/>bias kesme"| n_SC_SSPA_06
  n_SC_CTL_04 -->|"Donanım inhibiti:<br/>ışın kesme"| n_SC_EPC_05
  n_SC_CTL_01 -->|"Blanking / susturma"| n_SC_SSPA_02
  n_SC_CTL_01 -->|"Kazanç ayarı (VGA)"| n_SC_SSPA_04
  n_SC_CTL_01 -->|"HV aç/kapa, sıralama"| n_SC_EPC_01
  n_SC_CTL_01 -->|"Grid tetiği (izole)"| n_SC_EPC_05
  n_SC_CTL_05 -->|"Koruma kesmesi (HV)"| n_SC_EPC_01
  n_SC_CTL_05 -->|"Koruma kesmesi (RF)"| n_SC_SSPA_02
  n_SC_CTL_05 -->|"Olay bildirimi"| n_SC_CTL_01
  n_SC_CTL_06 -->|"Telemetri örnekleri"| n_SC_CTL_01
  n_SC_CHS_07 -->|"Aşırı sıcaklık"| n_SC_CTL_05
  n_SC_CHS_07 -->|"Taban sıcaklığı"| n_SC_CTL_06
  n_SC_CTL_01 <-->|"Arıza kaydı, çalışma<br/>saati"| n_SC_CTL_07
  n_SC_CTL_08 <-->|"Watchdog (yeniden<br/>başlatma)"| n_SC_CTL_01
  n_ACT_07 <-->|"Bakım (RWR-GY<br/>üzerinden veya<br/>doğrudan)"| n_SC_CTL_02
  n_SC_SW_04 <-->|"RWR-GY protokolü"| n_SC_CTL_02
  n_SC_SW_05 -->|"Kalıcı kayıt"| n_SC_CTL_07
  n_SC_CTL_06 -->|"Ölçümler"| n_SC_SW_02
  n_SC_CTL_05 -->|"Donanım koruma<br/>olayları"| n_SC_SW_03
  n_SC_SW_01 <-->|"MCU/FPGA üzerinde<br/>çalışır"| n_SC_CTL_01
  linkStyle 0 stroke:#138d75,stroke-width:2px
  linkStyle 1 stroke:#138d75,stroke-width:2px
  linkStyle 2 stroke:#138d75,stroke-width:2px
  linkStyle 3 stroke:#e67e22,stroke-width:2px
  linkStyle 4 stroke:#138d75,stroke-width:2px
  linkStyle 5 stroke:#138d75,stroke-width:2px
  linkStyle 6 stroke:#7d3c98,stroke-width:2px
  linkStyle 7 stroke:#7d3c98,stroke-width:2px
  linkStyle 8 stroke:#2471a3,stroke-width:2px
  linkStyle 9 stroke:#2471a3,stroke-width:2px
  linkStyle 10 stroke:#2471a3,stroke-width:2px
  linkStyle 11 stroke:#2471a3,stroke-width:2px
  linkStyle 12 stroke:#2471a3,stroke-width:2px
  linkStyle 13 stroke:#2471a3,stroke-width:2px
  linkStyle 14 stroke:#2471a3,stroke-width:2px
  linkStyle 15 stroke:#2471a3,stroke-width:2px
  linkStyle 16 stroke:#2471a3,stroke-width:2px
  linkStyle 17 stroke:#2471a3,stroke-width:2px
  linkStyle 18 stroke:#2471a3,stroke-width:2px
  linkStyle 19 stroke:#2471a3,stroke-width:2px
  linkStyle 20 stroke:#2471a3,stroke-width:2px
  linkStyle 21 stroke:#138d75,stroke-width:2px
  linkStyle 22 stroke:#138d75,stroke-width:2px
  linkStyle 23 stroke:#138d75,stroke-width:2px
  linkStyle 24 stroke:#7d3c98,stroke-width:2px
  linkStyle 25 stroke:#2471a3,stroke-width:2px
  linkStyle 26 stroke:#7d3c98,stroke-width:2px
  linkStyle 27 stroke:#5d6d7e,stroke-width:2px
  linkStyle 28 stroke:#5d6d7e,stroke-width:2px
  linkStyle 29 stroke:#138d75,stroke-width:2px
  linkStyle 30 stroke:#2471a3,stroke-width:2px
  linkStyle 31 stroke:#5d6d7e,stroke-width:2px
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_05,n_ACT_01,n_ACT_06,n_ACT_07 dis
```

| Kimlik | Kaynak | Yön | Hedef | Tür | Akış |
|---|---|---|---|---|---|
| SCI-09 | SC-SSPA-04 | → | SC-CTL-06 | Ölçüm | Giriş seviyesi dedektörü |
| SCI-27 | SC-OUT-02 | → | SC-CTL-05 | Ölçüm | Yansıyan güç (koruma) |
| SCI-28 | SC-OUT-02 | → | SC-CTL-06 | Ölçüm | İleri ve yansıyan güç (telemetri) |
| SCI-39 | SC-LV-05 | → | SC-CTL-01 | Güç | Kontrol beslemeleri |
| SCI-52 | SC-EPC-06 | → | SC-CTL-05 | Ölçüm | Helis akımı, ark |
| SCI-54 | SC-EPC-09 | → | SC-CTL-06 | Ölçüm | Vk, kolektör akımları |
| SCI-56 | ACT-05 | ↔ | SC-CTL-02 | Veri | RS-422 komut ↔ telemetri |
| SCI-57 | SC-CTL-02 | ↔ | SC-CTL-01 | Veri | Mesajlar |
| SCI-58 | ACT-01 | → | SC-CTL-03 | Ayrık | Blanking (TTL) |
| SCI-59 | ACT-06 | → | SC-CTL-03 | Ayrık | EMCON, WoW, Master Arm |
| SCI-60 | SC-CTL-03 | → | SC-CTL-01 | Ayrık | TX, blanking |
| SCI-61 | SC-CTL-03 | → | SC-CTL-04 | Ayrık | EMCON, WoW |
| SCI-62 | SC-CTL-04 | → | SC-SSPA-06 | Kontrol | Donanım inhibiti: bias kesme |
| SCI-63 | SC-CTL-04 | → | SC-EPC-05 | Kontrol | Donanım inhibiti: ışın kesme |
| SCI-64 | SC-CTL-01 | → | SC-SSPA-02 | Kontrol | Blanking / susturma |
| SCI-65 | SC-CTL-01 | → | SC-SSPA-04 | Kontrol | Kazanç ayarı (VGA) |
| SCI-66 | SC-CTL-01 | → | SC-EPC-01 | Kontrol | HV aç/kapa, sıralama |
| SCI-67 | SC-CTL-01 | → | SC-EPC-05 | Kontrol | Grid tetiği (izole) |
| SCI-68 | SC-CTL-05 | → | SC-EPC-01 | Kontrol | Koruma kesmesi (HV) |
| SCI-69 | SC-CTL-05 | → | SC-SSPA-02 | Kontrol | Koruma kesmesi (RF) |
| SCI-70 | SC-CTL-05 | → | SC-CTL-01 | Kontrol | Olay bildirimi |
| SCI-71 | SC-CTL-06 | → | SC-CTL-01 | Ölçüm | Telemetri örnekleri |
| SCI-72 | SC-CHS-07 | → | SC-CTL-05 | Ölçüm | Aşırı sıcaklık |
| SCI-73 | SC-CHS-07 | → | SC-CTL-06 | Ölçüm | Taban sıcaklığı |
| SCI-74 | SC-CTL-01 | ↔ | SC-CTL-07 | Veri | Arıza kaydı, çalışma saati |
| SCI-75 | SC-CTL-08 | ↔ | SC-CTL-01 | Kontrol | Watchdog (yeniden başlatma) |
| SCI-76 | ACT-07 | ↔ | SC-CTL-02 | Veri | Bakım (RWR-GY üzerinden veya doğrudan) |
| SCI-82 | SC-SW-04 | ↔ | SC-CTL-02 | Yazılım | RWR-GY protokolü |
| SCI-83 | SC-SW-05 | → | SC-CTL-07 | Yazılım | Kalıcı kayıt |
| SCI-84 | SC-CTL-06 | → | SC-SW-02 | Ölçüm | Ölçümler |
| SCI-85 | SC-CTL-05 | → | SC-SW-03 | Kontrol | Donanım koruma olayları |
| SCI-86 | SC-SW-01 | ↔ | SC-CTL-01 | Yazılım | MCU/FPGA üzerinde çalışır |

#### 3.6 MPC-06 MPM Yazılımı

*Yazılım konfigürasyon kalemi (YKK; İng. CSCI) — MPC-05 Kontrol Kartı'nda çalışır*

```mermaid
flowchart LR
  subgraph sg_m["MPC-06 MPM Yazılımı"]
    direction LR
    n_SC_SW_01["<b>SC-SW-01</b><br/>Mod/sıralama<br/>yöneticisi"]
    n_SC_SW_02["<b>SC-SW-02</b><br/>BIT yöneticisi"]
    n_SC_SW_03["<b>SC-SW-03</b><br/>Koruma yöneticisi"]
    n_SC_SW_04["<b>SC-SW-04</b><br/>Telemetri ve<br/>haberleşme"]
    n_SC_SW_05["<b>SC-SW-05</b><br/>Arıza kaydı"]
  end
  subgraph sg_n_MPC_05["MPC-05 Kontrol Kartı"]
    direction TB
    n_SC_CTL_02["<b>SC-CTL-02</b><br/>RS-422 alıcı-verici"]
    n_SC_CTL_07["<b>SC-CTL-07</b><br/>Kalıcı bellek ve zaman<br/>sayacı"]
    n_SC_CTL_06["<b>SC-CTL-06</b><br/>ADC ve ölçüm ön katı"]
    n_SC_CTL_05["<b>SC-CTL-05</b><br/>Donanım koruma<br/>karşılaştırıcıları"]
    n_SC_CTL_01["<b>SC-CTL-01</b><br/>MCU/FPGA"]
  end
  style sg_n_MPC_05 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  n_SC_SW_04 <-->|"Mod komutları ↔<br/>durum"| n_SC_SW_01
  n_SC_SW_03 -->|"Foldback / kilitleme"| n_SC_SW_01
  n_SC_SW_02 -->|"BIT sonuçları"| n_SC_SW_04
  n_SC_SW_02 -->|"BIT olayları"| n_SC_SW_05
  n_SC_SW_03 -->|"Koruma olayları"| n_SC_SW_05
  n_SC_SW_04 <-->|"RWR-GY protokolü"| n_SC_CTL_02
  n_SC_SW_05 -->|"Kalıcı kayıt"| n_SC_CTL_07
  n_SC_CTL_06 -->|"Ölçümler"| n_SC_SW_02
  n_SC_CTL_05 -->|"Donanım koruma<br/>olayları"| n_SC_SW_03
  n_SC_SW_01 <-->|"MCU/FPGA üzerinde<br/>çalışır"| n_SC_CTL_01
  linkStyle 0 stroke:#5d6d7e,stroke-width:2px
  linkStyle 1 stroke:#5d6d7e,stroke-width:2px
  linkStyle 2 stroke:#5d6d7e,stroke-width:2px
  linkStyle 3 stroke:#5d6d7e,stroke-width:2px
  linkStyle 4 stroke:#5d6d7e,stroke-width:2px
  linkStyle 5 stroke:#5d6d7e,stroke-width:2px
  linkStyle 6 stroke:#5d6d7e,stroke-width:2px
  linkStyle 7 stroke:#138d75,stroke-width:2px
  linkStyle 8 stroke:#2471a3,stroke-width:2px
  linkStyle 9 stroke:#5d6d7e,stroke-width:2px
```

| Kimlik | Kaynak | Yön | Hedef | Tür | Akış |
|---|---|---|---|---|---|
| SCI-77 | SC-SW-04 | ↔ | SC-SW-01 | Yazılım | Mod komutları ↔ durum |
| SCI-78 | SC-SW-03 | → | SC-SW-01 | Yazılım | Foldback / kilitleme |
| SCI-79 | SC-SW-02 | → | SC-SW-04 | Yazılım | BIT sonuçları |
| SCI-80 | SC-SW-02 | → | SC-SW-05 | Yazılım | BIT olayları |
| SCI-81 | SC-SW-03 | → | SC-SW-05 | Yazılım | Koruma olayları |
| SCI-82 | SC-SW-04 | ↔ | SC-CTL-02 | Yazılım | RWR-GY protokolü |
| SCI-83 | SC-SW-05 | → | SC-CTL-07 | Yazılım | Kalıcı kayıt |
| SCI-84 | SC-CTL-06 | → | SC-SW-02 | Ölçüm | Ölçümler |
| SCI-85 | SC-CTL-05 | → | SC-SW-03 | Kontrol | Donanım koruma olayları |
| SCI-86 | SC-SW-01 | ↔ | SC-CTL-01 | Yazılım | MCU/FPGA üzerinde çalışır |

#### 3.7 MPC-07 Şasi ve Termal Yapı

*Yapısal*

```mermaid
flowchart LR
  subgraph sg_m["MPC-07 Şasi ve Termal Yapı"]
    direction LR
    n_SC_CHS_01["<b>SC-CHS-01</b><br/>Taban / soğuk plaka"]
    n_SC_CHS_02["<b>SC-CHS-02</b><br/>Kapak ve EMI contası"]
    n_SC_CHS_03["<b>SC-CHS-03</b><br/>X-ışını zırhı"]
    n_SC_CHS_04["<b>SC-CHS-04</b><br/>Konnektör paneli"]
    n_SC_CHS_05["<b>SC-CHS-05</b><br/>İç kablaj"]
    n_SC_CHS_06["<b>SC-CHS-06</b><br/>Montaj elemanları"]
    n_SC_CHS_07["<b>SC-CHS-07</b><br/>Sıcaklık sensörleri"]
  end
  subgraph sg_n_MPC_01["MPC-01 SSPA Sürücü Modülü"]
    direction TB
    n_SC_SSPA_08["<b>SC-SSPA-08</b><br/>RF muhafaza"]
  end
  style sg_n_MPC_01 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_02["MPC-02 Mini-TWT"]
    direction TB
    n_SC_TWT_08["<b>SC-TWT-08</b><br/>Isıl/mekanik taban"]
    n_SC_TWT_02["<b>SC-TWT-02</b><br/>Yavaş dalga yapısı"]
  end
  style sg_n_MPC_02 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_03["MPC-03 Çıkış Katı"]
    direction TB
    n_SC_OUT_05["<b>SC-OUT-05</b><br/>Isıl bağ elemanları"]
  end
  style sg_n_MPC_03 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_04["MPC-04 EPC"]
    direction TB
    n_SC_EPC_01["<b>SC-EPC-01</b><br/>HV inverter"]
  end
  style sg_n_MPC_04 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  subgraph sg_n_MPC_05["MPC-05 Kontrol Kartı"]
    direction TB
    n_SC_CTL_05["<b>SC-CTL-05</b><br/>Donanım koruma<br/>karşılaştırıcıları"]
    n_SC_CTL_06["<b>SC-CTL-06</b><br/>ADC ve ölçüm ön katı"]
  end
  style sg_n_MPC_05 fill:#fafafa,stroke:#999,stroke-dasharray: 3 3
  n_ACT_01[/"<b>ACT-01</b><br/>EH Teknik Üreteci /<br/>Uyarıcı"/]
  n_ACT_03[/"<b>ACT-03</b><br/>28 VDC Besleme"/]
  n_ACT_05[/"<b>ACT-05</b><br/>RWR LRU"/]
  n_ACT_06[/"<b>ACT-06</b><br/>Platform Ayrık<br/>Sinyalleri"/]
  n_ACT_04[/"<b>ACT-04</b><br/>Soğutma Ortamı"/]
  n_ACT_08[/"<b>ACT-08</b><br/>Platform Yapısı /<br/>Montaj"/]
  n_SC_SSPA_08 -->|"Muhafaza ısıl bağı"| n_SC_CHS_01
  n_SC_TWT_08 -->|"Tüp ısısı"| n_SC_CHS_01
  n_SC_OUT_05 -->|"Çıkış katı ısısı"| n_SC_CHS_01
  n_SC_EPC_01 -->|"Dönüştürücü<br/>kayıpları"| n_SC_CHS_01
  n_SC_CHS_07 -->|"Aşırı sıcaklık"| n_SC_CTL_05
  n_SC_CHS_07 -->|"Taban sıcaklığı"| n_SC_CTL_06
  n_ACT_01 -->|"Dış konnektörler<br/>(filtreli)"| n_SC_CHS_04
  n_ACT_03 -->|"Dış konnektörler<br/>(filtreli)"| n_SC_CHS_04
  n_ACT_05 -->|"Dış konnektörler<br/>(filtreli)"| n_SC_CHS_04
  n_ACT_06 -->|"Dış konnektörler<br/>(filtreli)"| n_SC_CHS_04
  n_SC_CHS_04 -->|"İç kablaj (RF, HV,<br/>tetik)"| n_SC_CHS_05
  n_SC_CHS_01 -->|"Isı atımı (taban<br/>plakası)"| n_ACT_04
  n_SC_CHS_01 -->|"Taban sıcaklığı"| n_SC_CHS_07
  n_SC_CHS_02 -->|"Kapak, EMI contası"| n_SC_CHS_01
  n_SC_CHS_03 -->|"X-ışını zırhı"| n_SC_TWT_02
  n_SC_CHS_01 -->|"Yapı → montaj"| n_SC_CHS_06
  n_SC_CHS_06 <-->|"Montaj, topraklama"| n_ACT_08
  linkStyle 0 stroke:#7f8c8d,stroke-width:2px
  linkStyle 1 stroke:#7f8c8d,stroke-width:2px
  linkStyle 2 stroke:#7f8c8d,stroke-width:2px
  linkStyle 3 stroke:#7f8c8d,stroke-width:2px
  linkStyle 4 stroke:#138d75,stroke-width:2px
  linkStyle 5 stroke:#138d75,stroke-width:2px
  linkStyle 6 stroke:#566573,stroke-width:2px
  linkStyle 7 stroke:#566573,stroke-width:2px
  linkStyle 8 stroke:#566573,stroke-width:2px
  linkStyle 9 stroke:#566573,stroke-width:2px
  linkStyle 10 stroke:#566573,stroke-width:2px
  linkStyle 11 stroke:#7f8c8d,stroke-width:2px
  linkStyle 12 stroke:#138d75,stroke-width:2px
  linkStyle 13 stroke:#a6acaf,stroke-width:2px
  linkStyle 14 stroke:#a6acaf,stroke-width:2px
  linkStyle 15 stroke:#a6acaf,stroke-width:2px
  linkStyle 16 stroke:#a6acaf,stroke-width:2px
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class n_ACT_01,n_ACT_03,n_ACT_05,n_ACT_06,n_ACT_04,n_ACT_08 dis
```

| Kimlik | Kaynak | Yön | Hedef | Tür | Akış |
|---|---|---|---|---|---|
| SCI-10 | SC-SSPA-08 | → | SC-CHS-01 | Isı | Muhafaza ısıl bağı |
| SCI-22 | SC-TWT-08 | → | SC-CHS-01 | Isı | Tüp ısısı |
| SCI-30 | SC-OUT-05 | → | SC-CHS-01 | Isı | Çıkış katı ısısı |
| SCI-55 | SC-EPC-01 | → | SC-CHS-01 | Isı | Dönüştürücü kayıpları |
| SCI-72 | SC-CHS-07 | → | SC-CTL-05 | Ölçüm | Aşırı sıcaklık |
| SCI-73 | SC-CHS-07 | → | SC-CTL-06 | Ölçüm | Taban sıcaklığı |
| SCI-87 | ACT-01, ACT-03, ACT-05, ACT-06 | → | SC-CHS-04 | Bağlantı | Dış konnektörler (filtreli) |
| SCI-88 | SC-CHS-04 | → | SC-CHS-05 | Bağlantı | İç kablaj (RF, HV, tetik) |
| SCI-89 | SC-CHS-01 | → | ACT-04 | Isı | Isı atımı (taban plakası) |
| SCI-90 | SC-CHS-01 | → | SC-CHS-07 | Ölçüm | Taban sıcaklığı |
| SCI-91 | SC-CHS-02 | → | SC-CHS-01 | Mekanik | Kapak, EMI contası |
| SCI-92 | SC-CHS-03 | → | SC-TWT-02 | Mekanik | X-ışını zırhı |
| SCI-93 | SC-CHS-01 | → | SC-CHS-06 | Mekanik | Yapı → montaj |
| SCI-94 | SC-CHS-06 | ↔ | ACT-08 | Mekanik | Montaj, topraklama |

## 4. Devre seviyesi şemalar (tasarım ve tedarik aşaması)

Bu bölüm MPM fiziksel bileşenlerini devre seviyesinde gösterir. Şemalar `tools/devre/` altındaki kaynaklardan `py tools/devre_semalari.py` ile üretilir (`Devre/*.svg`). Değerler İHA tabanının (V0) `ALT_TWT_EPC_ICD`, `MPM_PA_Butceler`, `MPM_LA_Butceler` sayfalarından ve ALT gereksinimlerinden alınmıştır; hepsi TBR'dir ve seçilecek tedarikçinin verisiyle güncellenecektir. Jet varyantlarında TWT tipi ve güç seviyeleri farklı olduğu için bu bölüm yalnız İHA dokümanındadır.

### 4.1 MPC-02 TWT

TWT'nin besleme ve sinyal bağlantıları: tüpün helis ve gövdesi topraktadır; katot −6 kV'tadır, kolektörler katota göre kademeli (çökertilmiş) gerilimlerdedir.

![TWT devre şeması](Devre/1_TWT.svg)

- **Elektron tabancası:** ısıtıcı (H), katot (K), gölge grid (G) ve anot (A). Elektron demeti katottan çıkıp helisin içinden kolektöre gider.
- **Helis:** SSPA'dan gelen RF (+12 dBm) helisin başından girer, yükseltilmiş RF sonundan çıkış katına gider. Helis boyunca kalıcı mıknatıslar (PPM) demeti dar tutar.
- **Kolektör:** 4 kademeli çökertilmiş kolektör (C1–C4), katot geriliminin %40/55/70/85'inde. Harcanmış demetin enerjisini geri kazanarak verimi artırır; oranlar tedarikçi optimizasyonuna bağlıdır.
- **Isıtıcı beslemesi:** 6,3 V; ısıtıcı katoda bağlı olduğu için bu besleme katot potansiyelinde (−6 kV) yüzer, yalıtımı tam katot gerilimine dayanmalıdır.
- **Katot beslemesi:** gövdeye göre −6 kV, dalgalanma ≤ 0,1 V p-p. Tipik 1 °/V faz itmesiyle daha büyük dalgalanma −63 dBc yan bant sınırını aşar; EPC tasarımının ana zorluğudur.
- **Grid modülatörü:** ışını 500 V salınımla ≤ 120 ns'de açıp kapatır; blanking ve donanım inhibiti bu yoldan çalışır.
- **Helis akımı:** helise çarpan demet akımı dönüş yolundaki dirençten ölçülür ve EPC koruma devresine gider.

**Tedarik notu:** bu değerler seçilecek tüpe göre değişir; tedarikçiye soru listesi (RFI) olarak gitmesi gereken parametrelerdir.

### 4.2 MPC-04 EPC (elektronik güç kaynağı)

28 VDC tek bir senkron invertörden geçer, çok sargılı bir HV trafosuyla TWT'nin dört beslemesine ayrılır; yüksek gerilim kısmının tamamı kapsüllü bir bölümdedir.

![EPC devre şeması](Devre/2_EPC.svg)

- **Giriş tarafı:** EMI filtresi (diferansiyel ve ortak mod), ani akım (inrush) sınırlayıcı, ters polarite ve aşırı gerilim koruması, hold-up kondansatörlü DC bara. DC baradan HV invertöre ve SSPA ile kontrol kartını besleyen LV DC/DC'lere dağılır.
- **Senkron saat:** tüm dönüştürücüler aynı frekansta anahtarlanır; gürültü belli frekanslarda toplanır ve filtrelenebilir.
- **Katot:** trafo sekonderi → çarpıcı → regülatör, çıkış −6 kV. −63 dBc ve 1 °/V ile izin verilen dalgalanma ≈ 0,08 V p-p (6 kV'ta ≈ 13 ppm).
- **Katot çıkış kondansatörü:** ark olursa tüpe boşalan enerji ≤ 1 J kalsın diye ≤ ≈ 55 nF; 20 µs regülasyon gecikmesinde gerilim çökmesi %1'i geçmesin diye ≥ ≈ 2,5 nF.
- **Kolektörler:** her kademenin kendi çarpıcı yığını vardır.
- **Isıtıcı beslemesi:** ayrı bir sargıdan, katot potansiyelinde yüzer; soğuk ısıtıcı açılışta yüksek akım çektiği için yumuşak başlatmalıdır.
- **Grid modülatörü:** katot potansiyelinde yüzen, kendi beslemesi olan bir devre; tetiği kontrol kartından yalıtılmış yoldan (optik veya trafo) gelir. 500 V'u 30 pF'a 120 ns'de sürmek için ≈ 0,125 A tepe akım gerekir.
- **Bleeder ve telemetri:** HV'yi boşaltan iki bağımsız direnç yolu; katot gerilimi ve kolektör akımları için ölçüm bölücüleri.
- **Koruma:** helis akımı ve ark algılanınca invertör kontrol kartını beklemeden ≤ 10 µs'de kesilir.

**Tedarik notu:** EPC'nin kendimiz tarafından tasarlanması mı, TWT ile eşleştirilmiş hazır bir EPC (MPM tedarikçisinin kendi EPC'si) alınması mı en kritik karardır; 0,08 V p-p dalgalanma ve yüzen grid devresi tüp tedarikçisiyle birlikte ayarlanması gereken konulardır.

### 4.3 MPC-01 SSPA sürücü modülü

Sinyal önce korunur, susturulur ve seviyelendirilir; sonra eşitleyici ve iki yükselteç katı TWT'yi bant boyunca aynı seviyede doyuma sürer.

![SSPA devre şeması](Devre/3_SSPA.svg)

- **Sınırlayıcı:** en başta; uyarıcı arızasında ≥ +20 dBm sürekli girişe dayanır. Giriş VSWR'ı ≤ 1,8:1.
- **PIN RF anahtarı:** blanking düşük güç seviyesinde ≤ 80 ns'de yapılır; koruma kesmesi de bu anahtardan geçer.
- **VGA ve dedektör:** seviye kontrolü otomatik kazanç kontrolüyle değil, kalibre edilmiş adımlarla yapılır (≥ 20 dB, ±0,5 dB, ≤ 2 µs oturma). Dedektör giriş seviyesini kontrol kartına bildirir.
- **Eşitleyici:** 6 GHz'te 18 GHz'e göre ≥ 6 dB daha fazla zayıflatır; TWT'nin frekansla değişen sürüş ihtiyacını telafi eder (TWT ile birlikte ±1 dB).
- **İki MMIC katı:** küçük sinyal katı (GaAs) ve güç katı (GaN, doyum ≥ +15 dBm). TWT'yi +12 dBm'de sürerken sürücü doyumun ≥ 3 dB altında kalır; AM/PM ≤ 1 °/dB, IM3 ≤ −30 dBc.
- **Bant kenarı filtresi:** TWT'ye bant dışı gürültü ve harmonik gitmez.
- **Kazanç bütçesi:** −3 dBm en düşük girişten +12 dBm sürüşe 15 dB net; ≈ 12–13 dB pasif kayıpla MMIC'ler toplamda ≈ 30–35 dB vermelidir.
- **Bias ve sıralama:** GaN transistörler negatif gate gerilimiyle kapalı tutulur; drain gate'ten önce gelirse transistör yanabilir. Önce gate, sonra drain açılır; kapatırken tersi. EMCON inhibiti bias'ı ≤ 0,3 µs'de keser (≥ 30 dB).

**Tedarik notu:** iki MMIC'li yapı ve GaAs/GaN ayrımı varsayımdır; kesin kazanç dağılımı açık karar K-09'a bağlıdır. Modül hazır bir 6–18 GHz sürücü olarak alınabilir; bu durumda eşitleyici eğimi, VGA kalibrasyonu, bias sıralaması ve inhibit girişi özel olarak istenmelidir.

### 4.4 MPC-03 Çıkış katı

Tek bir pasif RF montajı: TWT çıkışındaki harmonikleri süzer, flanştaki ileri ve yansıyan gücü ölçer ve gücü irtifada güvenle dışarı verir.

![Çıkış katı devre şeması](Devre/4_Cikis_Kati.svg)

- **LPF (18,5 GHz alçak geçiren):** en başta; 20–40 GHz'te ≥ 20 dB, 18–20 GHz'te ≥ 5 dB bastırır. Kuplörden önce olduğu için dedektörler harmonikleri değil gerçek bant içi gücü ölçer.
- **Çift yönlü kuplör:** filtreden sonra, konnektöre yakın; ölçülen ileri güç flanşa en yakın değerdir, antenden dönen yansıma da koruma devresince arada kayıp olmadan görülür.
- **DC blok / yüksek geçiren:** 2 GHz altını ≥ 30 dB keser (bant altı emisyon ve EPC anahtarlama gürültüsü).
- **Konnektör:** 168 W kullanımda ≥ 250 W anma; 55.000 ft'te (≈ 9 kPa) RF delinmesi (korona) veya multipaction olmamalıdır. Montajdaki en riskli parçadır; tip ICD'de TBD, dalga kılavuzu alternatif.
- **Kayıp ve ısı:** 0,5 dB toplam kayıp 168 W'ta ≈ 18 W ısıdır; çoğu LPF'dedir ve LPF taban plakasına iyi bağlanmalıdır (+71 °C tabanda ≤ +125 °C).
- **İleri dedektör:** kalibrasyon referansı; ±0,5 dB, ≤ 0,5 µs. "RF aktif" sinyali buradan türetilir (≤ 1 µs).
- **Yansıyan dedektör:** kontrol kartındaki donanım karşılaştırıcısına gider; eşik aşılırsa yazılımı beklemeden ≤ 10 µs'de sürüş kesilir.
- **Yönlülük:** 15 dB yönlülükle 2:1 VSWR'da yansıma ölçümü ±1,5–2 dB hatalı olabilir; koruma eşiği bu belirsizliğe göre pay bırakılarak ayarlanmalı, daha hassas ölçüm için ≥ 20 dB yönlülük gerekir.

**Tedarik notu:** LPF, kuplör ve dedektörlerin tek parça entegre montaj olarak tek tedarikçiden alınması önerilir (geçiş kaybı ve hacim). Tedarikçiye en önemli test konnektörün düşük basınçta güç testidir.

### 4.5 MPC-05 Kontrol kartı

İki katman: üstte yazılımlı kontrol, altta ondan tamamen bağımsız donanım emniyeti. Yazılım arızalansa veya askıda kalsa bile emisyonu kesme ve tüpü koruma alttaki katmanda kalır.

![Kontrol kartı devre şeması](Devre/5_Kontrol_Karti.svg)

- **MCU/FPGA:** modlar, HV açma sıralaması, VGA kalibrasyonu ve telemetri. Blanking TTL ve TX ayrıkları FPGA içinde sabit lojikle grid ve PIN anahtarına ≤ 0,5 µs'de gider (iki çıkış arası kayma ≤ 20 ns).
- **Dış susturma:** programlanamaz lojikle blanking yoluna ≤ 50 ns'de bağlanır, 20 kHz'e kadar tekrar edebilir.
- **RS-422:** yalıtımlı, ≥ 115,2 kbit/s; komut, telemetri ve bakım. Zaman kritik hiçbir şey bu hatta bırakılmaz.
- **ADC:** ≥ 12 bit, ≥ 1 kHz; katot gerilimi, kolektör ve helis akımları, ileri/yansıyan güç, SSPA giriş dedektörü, iki sıcaklık kanalı.
- **Kalıcı bellek:** ≥ 256 arıza olayı, çalışma saati ve kalibrasyon tabloları (CRC'li). Kartta pil yoktur; flash yazma donanımla WoW'a kilitlidir.
- **İnhibit lojiği:** ayrık kapılardan; girişleri EMCON, "yerde (WoW) VE sahte yük takılı değil" ve watchdog hatası; çıkışları ≤ 0,2 µs'de SSPA bias kesme ve grid kesim. Bağlantı VEYA'dır: FPGA inhibit ekleyebilir, kaldıramaz.
- **Watchdog:** kendi saatiyle; yazılım ≤ 100 ms'de sinyal vermezse inhibit'i devreye alır ve işlemciyi yeniden başlatır.
- **Karşılaştırıcılar:** helis aşırı akımı ≤ 2 µs, yansıyan güç ≤ 10 µs, aşırı sıcaklık. Eşikler donanımla ayarlı ve histerezislidir; çıkışları HV invertörünü ve RF anahtarını doğrudan keser, FPGA'ya yalnız olay bildirir.
- **Şemada gösterilmeyenler:** FPGA'dan inhibit lojiğine "yalnız ekler" hattı, karşılaştırıcılardan FPGA'ya olay bildirimi, IBIT sırasında karşılaştırıcılara ve inhibit yoluna test sinyali basan devre.

**Tasarım notu:** bu kart özel tasarım olmalıdır. FMEA tek nokta arızasıyla inhibit'in kaybolmadığını göstermelidir; bu, SSPA bias ve grid kesiminin birbirinden bağımsız iki yoldan sürülmesini gerektirebilir. FPGA DO-254 benzeri süreçle doğrulanmalı, parçalar −55…+125 °C sınıfında olmalıdır.

### 4.6 MPC-06 MPM yazılımı (YKK)

Dört katmanlı yazılım; emniyetin son sözü altındaki donanımdadır: yazılım bir inhibit'i ekleyebilir ama hiçbirini kaldıramaz.

![Yazılım mimarisi](Devre/6_Yazilim.svg)

- **Haberleşme (SW-04):** RS-422 protokolü; komutlar ≤ 1 ms'de işlenir, telemetri ≥ 10 Hz. Susturma tablosu değişiklikleri ≤ 100 ms'de uygulanır. Test Enable için test cihazı kimliği doğrulanır; sonuç yayını kendisi açmaz, kontrol kartındaki donanım kilidine iletilir.
- **Mod yöneticisi (SW-01):** Kapalı → Isınma → Bekleme-1 → Bekleme-2 → Yayın durum makinesi, bakım modu ve yayın içindeki güç modları (lineer, sabit güç, doyum, kalibrasyon). HV'ye sıcaklık kompanzasyonlu ısınma bitince izin verir; HV rampası ≤ 2 s. Kalibrasyon (≤ 30 s) ve foldback sayacı (%40 / 1 s) da buradadır.
- **Koruma yöneticisi (SW-03):** donanım kesmesinden sonraki davranış. Helis aşırı akımında ≥ 1 s arayla en çok 3 yeniden deneme, sonra kilit; +75…+85 °C arası güç azaltma, +85 °C'de RF kesme; ısıl modelle soğutma kaybı şüphesi.
- **BIT yöneticisi (SW-02):** PBIT ≤ 5 s, CBIT döngüsü ≤ 100 ms, IBIT ≤ 60 s; yanlış alarm N/M kalıcılık filtresiyle önlenir, her arıza kodu FMECA'ya izlenebilir.
- **Arıza kaydı (SW-05):** zaman damgalı ve atomik yazma; giriş gücü kaybında olay ≤ 20 ms'de hold-up enerjisiyle kaydedilir.
- **Sürücüler:** ADC, ayrık G/Ç, FPGA yazmaçları, kalıcı bellek, watchdog, UART. Uygulama donanıma yalnız bu katmandan erişir.
- **Yükleyici (şemada yok):** çift imaj (A/B), CRC-32 ve dijital imza; hatalı yüklemede önceki sürüme dönülür.
- **Geliştirme:** MISRA C:2012, statik analiz, %100 ifade ve karar kapsamı; kritiklik seviyesi MIL-STD-882E yazılım emniyet analizinden.

**Tasarım notu:** zaman kritik işler (blanking ≤ 0,5 µs, susturma ≤ 50 ns, koruma ≤ 10 µs) yazılımda değil FPGA lojiğindedir; yazılım milisaniye ölçeğinde kalır. Bu ayrım yazılımın kritiklik seviyesini ve sertifikasyon yükünü düşürür.

### 4.7 MPC-07 Şasi ve termal yapı

Şasi tamamen iletimle soğutulur: iç hava akışı yoktur, bütün ısı taban plakası üzerinden platformun soğutma arayüzüne gider. Kesitteki yerleşim temsilîdir.

![Şasi ve termal yapı kesiti](Devre/7_Sasi_Termal.svg)

- **Isı bütçesi (yayın):** flanşta 150 W için TWT çıkışı 168 W; tüp verimi %33 ile EPC'den ≈ 510 W ışın gücü çekilir. TWT ≈ 350 W, EPC ≈ 71 W, çıkış katı ≈ 18 W, SSPA 15 W, kontrol ve LV 12 W; toplam ≈ 466 W.
- **Kolektör arayüzü:** ≤ 0,07 °C/W; kolektördeki ≈ 300 W için taban +71 °C'deyken flanş ≈ +92 °C. Montaj yüzeyi düzlüğü ≤ 0,05 mm.
- **Isıyı yaymak:** kolektör altında plaka kalınlığı veya gömülü ısı borusu gerekebilir; ısıl analiz gösterecektir.
- **Sıcaklık sensörleri:** iki bağımsız sensör kolektör yanında, ±1 °C; koruma yöneticisinin güç azaltma ve kesme kararları bunlara dayanır.
- **Kontrol kartı:** ısısını kama kilitlerle yan duvara aktarır.
- **Dış yüzey:** en kötü durumda ≤ +150 °C (yakıt buharı tutuşma marjı); ≥ +60 °C olabiliyorsa sıcak yüzey uyarısı.
- **X-ışını zırhı:** TWT etrafında; yüzeyden 5 cm'de ≤ 0,5 mR/h.
- **Kapak ve EMI contası:** 10 kHz–18 GHz ve 0,2–2 GHz'te ≥ 60 dB; toz geçirmez (IP5X), nefes/drenaj elemanı.
- **Konnektör paneli:** filtreli MIL-DTL-38999 Seri III; güç ve sinyal ayrı, her konnektör farklı anahtar konumunda; ekranlar 360° sonlandırılır.
- **İç kablaj:** tetik kablolarında gecikme farkı ≤ 30 ns; HV kabloları yalıtım mesafesi (creepage) kurallarına göre.
- **Mekanik:** ilk doğal frekans ≥ 500 Hz ve pervane harmoniklerinden uzak; 20 g / 11 ms şok; TWT'de titreşim kaynaklı faz modülasyonu ≤ 2° rms.
- **Sök-tak ve bütçe:** 4 tutsak vida, hizalama pimi ve kör geçme konnektörlerle ≤ 30 dk; şasi ≤ 1,0 kg, ≤ 0,8 L.

**Yerleşim notu:** RF portlarının ve konnektör panelinin gerçek yeri mekanik yerleşim çalışmasında belirlenecektir; EPC'nin konnektör paneline yakın, TWT kolektörünün soğutma arayüzünün en serin bölgesinde olması önerilir.
