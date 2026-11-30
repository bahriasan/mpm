# Arcadia modeli — Jet uçağı: jet pod farkları (JP1, JP4)

Ortak model (OA, LA, PA, MPM, konfigürasyon ağacı) ve ortaklık matrisi: [Model_Ucak.md](Model_Ucak.md). Bu dosya yalnız tabana (`J0_Taban_Jet.xlsx`) göre değişenleri gösterir; `tools/model_cizim.py Ucak` ile üretilir.

## 6. Varyant farkları

### 6.1 Değerler (yapı aynı, değerler varyanta göre)

| Gereksinim | J0 | JP1 | JP4 |
|---|---|---|---|
| MPM çıkışı (EHS-PA-002) | ≥ 150 W | ≥ 135 W | ≥ 635 W |
| MPM giriş gücü limiti (EHS-PA-013) | ≤ 620 / ≤ 120 W | ≤ 560 / ≤ 120 W | ≤ 2595 / ≤ 120 W |
| MPM ısısı (EHS-PA-021) | ≈ 466 W | ≈ 423 W | ≈ 1958 W |
| MPM kütlesi (EHS-PA-018) | ≤ 4,5 kg | ≤ 4,3 kg | ≤ 11,6 kg |
| Ani akım (MPM-SA-087) | ≤ 45 A; ≤ 10 ms | ≤ 40 A; ≤ 10 ms | ≤ 22 A tepe/faz; ≤ 10 ms |
| Lineer kazanç (EHS-PA-106) | ≥ 56 dB; ≥ 20 dB ayar; ≥ 50 dB | ≥ 55,5 dB; ≥ 20 dB ayar; ≥ 50 dB | ≥ 62,3 dB; ≥ 20 dB ayar; ≥ 50 dB |
| RF yolu (anahtar + kablo) (EHS-PA-033) | ≤ 1,5 dB; ≥ 200 W | ≤ 0,8 dB; ≥ 170 W | ≤ 0,8 dB; ≥ 800 W |
| TX anten (EHS-PA-037) | 4 × 1,0 kg; 50.000 h | 2 × 2,02 kg; 50.000 h | 2 × 0,53 kg; 50.000 h |

### 6.2 JP1 — `JP1_Pod_QuadRidge_Jet.xlsx`

*JP1 — Jet pod: burun ve kuyrukta 1'er AS-48461-07 (±45° eğik), SPDT, 115/200 VAC 3 faz pylon (4. nesil jet uçağı uyumlu), ram hava + fan*

#### 6.2.1 Fiziksel mimari (JP1)

Mimari tabandan farklı; bütün fiziksel bileşenler yeniden çizildi.

```mermaid
flowchart TB
  n_PC_01["<b>PC-01</b><br/>RWR LRM (RWR/ESM + sistem<br/>görev yöneticisi, 2 kanal<br/>ön/arka)<br/><i>LRM (pod içinde)</i>"]
  n_PC_02["<b>PC-02</b><br/>Jammer LRU (Teknik<br/>Üreteci/DRFM + alıcı ön katı)<br/><i>LRM (pod içinde)</i>"]
  n_PC_03["<b>PC-03</b><br/>MPM (SSPA + TWT + EPC)<br/><i>LRM (pod içinde) — Model 2'de<br/>CI</i>"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SPDT) ve kısa<br/>kablolama<br/><i>LRM (pod içinde)</i>"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 1 adet (burun<br/>radomu, 0°, −5° depresyon<br/>TBR), AS-48461-07 quad-ridge<br/>horn,…<br/><i>LRM (pod içinde)</i>"]
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 1 adet<br/>(kuyruk radomu, 180°, −5°<br/>depresyon TBR), AS-48461-07<br/>quad-ridge…<br/><i>LRM (pod içinde)</i>"]
  n_PC_07["<b>PC-07</b><br/>Pod güç modülü (115/200 VAC 3<br/>faz 400 Hz → 28 VDC, %92, SSPC<br/>kanallı, izlemeli)<br/><i>LRM (pod içinde)</i>"]
  n_PC_08["<b>PC-08</b><br/>Pod yapısı: gövde,<br/>burun/kuyruk radomları, askı<br/>kulakları, ram hava girişi ve<br/>fanlar<br/><i>Aracı seviyesinde tek LRU<br/>(yapı)</i>"]
  n_PC_09["<b>PC-09</b><br/>Jammer RX antenleri (2 adet<br/>ön/arka, pod içinde, TBR)<br/><i>LRM (pod içinde)</i>"]
  n_PC_10["<b>PC-10</b><br/>RWR antenleri (2 adet ön/arka,<br/>her biri ±60°, TBR)<br/><i>LRM (pod içinde)</i>"]
  x_u_ak_g_rev_bilgisayar_[/"uçak görev bilgisayarı"/]
  x_platform_ayr_klar_[/"platform ayrıkları"/]
  x_so_utma[/"soğutma"/]
  x_Pylon_115_200_VAC_3_faz_400_Hz[/"Pylon 115/200 VAC 3 faz<br/>400 Hz"/]
  x_platform__EH_g___kes__ayr___[/"platform 'EH güç kes'<br/>ayrığı"/]
  x_Platform_pylonu[/"Platform pylonu"/]
  x_ram_hava[/"ram hava"/]
  n_PC_01 --- n_PC_10
  n_PC_01 ---|"insansızda YKİ"| x_u_ak_g_rev_bilgisayar_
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
  n_PC_07 ---|"MIL-STD-1760 sınıfı umbilikal…"| x_Pylon_115_200_VAC_3_faz_400_Hz
  n_PC_07 --- x_platform__EH_g___kes__ayr___
  n_PC_08 ---|"askı, sway-brace, umbilikal"| x_Platform_pylonu
  n_PC_08 --- x_ram_hava
  n_PC_05 ---|"Kosit_Butcesi §2"| n_PC_09
  n_PC_06 ---|"Kosit_Butcesi §2"| n_PC_09
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class x_u_ak_g_rev_bilgisayar_,x_platform_ayr_klar_,x_so_utma,x_Pylon_115_200_VAC_3_faz_400_Hz,x_platform__EH_g___kes__ayr___,x_Platform_pylonu,x_ram_hava dis
```

#### 6.2.2 LA → PA tahsisi (JP1)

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
    n_PC_07["<b>PC-07</b><br/>Pod güç modülü (115/200 VAC 3 faz<br/>400 Hz → 28 VDC, %92, SSPC<br/>kanallı, izlemeli)<br/><i>LRM (pod içinde)</i>"]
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

#### 6.2.3 TX anten konfigürasyonu (JP1)

```mermaid
flowchart TB
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SPDT) ve kısa<br/>kablolama"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 1 adet (burun<br/>radomu, 0°, −5° depresyon TBR),<br/>AS-48461-07 quad-ridge horn, tek<br/>port (diğer port 50 Ω yük…"]
  n_PC_04 -->|RF| n_PC_05
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 1 adet (kuyruk<br/>radomu, 180°, −5° depresyon TBR),<br/>AS-48461-07 quad-ridge horn, tek<br/>port (diğer port 50…"]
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

#### 6.2.x Model fark tablosu (JP1 − J0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| OA_Varliklar | OE-01 | Not |  | Pod varyantı: EH sistemi harici yük (pod) olarak taşınır; karıştırma ve algılama yalnız ön ve arka (kullanıcı… |
| OA_Faaliyetler | OA-01 | MPM ile ilgisi | Yok (RWR LRU, EH sistemi içinde — K-12) | Yok (RWR LRM, pod içinde); pod varyantında yalnız ön/arka sektör, yön sektör düzeyinde |
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin iki TX antenden (ön/arka) birine yönlendirilmesi ve ±45° eğik doğrusal polarizasyon ile ışınması |
| LA_Fonksiyonlar | LF-09 | Açıklama | 28 VDC primer gücün kanal bazında koruması, dağıtımı, sıralaması, izlenmesi ve uzaktan kontrolü | 115/200 VAC 3 faz 400 Hz pylon gücünün 28 VDC iç baraya dönüştürülmesi; kanal bazında koruma, dağıtım, sırala… |
| LA_Fonksiyonlar | LF-10 | Açıklama | Dağıtılan ısının platform soğutmasına aktarılması | Dağıtılan ısının pod soğutmasına (ram hava + fan) aktarılması |
| LA_Fonksiyonlar | LF-14 | Açıklama | 6–18 GHz tehdit radarlarının 360° algılanması, kimliklendirilmesi ve yön bulma; jammer/MPM arızasında uyarını… | 6–18 GHz tehdit radarlarının ön ve arka sektörlerde (±60°, TBR) algılanması, kimliklendirilmesi ve sektör (ön… |
| LA_Bilesenler | LC-04 | PA'ya tahsis (fiziksel bileşen) | PC-04 RF Anahtar (SP4T)/Kablolama; PC-05 Ön Antenler (FR, FL); PC-06 Arka Antenler (AR, AL) | PC-04 RF Anahtar (SPDT)/kablolama; PC-05 Ön anten (burun); PC-06 Arka anten (kuyruk) |
| LA_Bilesenler | LC-07 | PA'ya tahsis (fiziksel bileşen) | PC-07 Güç Dağıtım Birimi | PC-07 Pod güç modülü (115/200 VAC 3 faz 400 Hz → 28 VDC) |
| LA_Bilesenler | LC-08 | PA'ya tahsis (fiziksel bileşen) | PC-08 Montaj/Soğutma Arayüzü; her PC'nin ısı yolu | PC-08 Pod yapısı ve soğutma (ram hava + fan); her LRM'nin ısı yolu |
| PA_Bilesenler | PC-01 | Fiziksel Bileşen | RWR LRU (RWR/ESM + sistem görev yöneticisi) | RWR LRM (RWR/ESM + sistem görev yöneticisi; 2 kanal ön/arka) |
| PA_Bilesenler | PC-01 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-01 | Arayüzler | PC-10 RWR antenleri, uçak görev bilgisayarı (insansızda YKİ), tüm LRU'lar (kontrol), MPM (darbe işareti), PC-… | PC-10 RWR antenleri, uçak görev bilgisayarı (insansızda YKİ) (pylon umbilikali üzerinden), tüm LRM'ler (kontr… |
| PA_Bilesenler | PC-02 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-03 | Tip | LRU — Model 2'de CI | LRM (pod içinde) — Model 2'de CI |
| PA_Bilesenler | PC-04 | Fiziksel Bileşen | RF Anahtar (SP4T) ve Kablolama | RF Anahtar (SPDT) ve kısa kablolama |
| PA_Bilesenler | PC-04 | Tip | LRU + kablo | LRM (pod içinde) |
| PA_Bilesenler | PC-04 | Arayüzler | MPM, dört TX anten (FR/FL/AR/AL), RWR-GY (anahtar komutu) | MPM, iki TX anten (ön/arka), RWR-GY (anahtar komutu) |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 1 adet (burun radomu, 0°, −5° depresyon TBR); AS-48461-07 quad-ridge horn, tek port (diğer por… |
| PA_Bilesenler | PC-05 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 1 adet (kuyruk radomu, 180°, −5° depresyon TBR); AS-48461-07 quad-ridge horn, tek port (diğe… |
| PA_Bilesenler | PC-06 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-07 | Fiziksel Bileşen | Güç Dağıtım Birimi (PDU, SSPC kanallı, izlemeli) | Pod güç modülü (115/200 VAC 3 faz 400 Hz → 28 VDC, %92; SSPC kanallı, izlemeli) |
| PA_Bilesenler | PC-07 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-07 | Arayüzler | Platform 28 VDC barası, tüm PC'ler (güç), PC-01 RWR-GY (veri: kanal durumu/komut), platform 'EH güç kes' ayrı… | Pylon 115/200 VAC 3 faz 400 Hz (MIL-STD-1760 sınıfı umbilikal, TBR), tüm PC'ler (28 VDC), PC-01 RWR-GY (veri)… |
| PA_Bilesenler | PC-08 | Fiziksel Bileşen | Montaj / Soğutma Arayüzü | Pod yapısı: gövde, burun/kuyruk radomları, askı kulakları, ram hava girişi ve fanlar |
| PA_Bilesenler | PC-08 | Tip | Yapısal | Aracı seviyesinde tek LRU (yapı) |
| PA_Bilesenler | PC-08 | Arayüzler | Uçak ECS (avionik soğutma havası; sıvı PAO seçeneği K-J-03), tüm LRU'lar | Platform pylonu (askı, sway-brace, umbilikal), ram hava, tüm LRM'ler (montaj, soğutma havası) |
| PA_Bilesenler | PC-09 | Fiziksel Bileşen | Jammer RX antenleri (2 adet ön/arka, TBR) | Jammer RX antenleri (2 adet ön/arka, pod içinde, TBR) |
| PA_Bilesenler | PC-09 | Tip | Gövde antenleri (jet gövdesine gömülü, K-J-04) | LRM (pod içinde) |
| PA_Bilesenler | PC-10 | Fiziksel Bileşen | RWR antenleri (4 adet, 360°, TBR) | RWR antenleri (2 adet ön/arka, her biri ±60°, TBR) |
| PA_Bilesenler | PC-10 | Tip | Gövde antenleri (jet gövdesine gömülü, K-J-04) | LRM (pod içinde) |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥150 W CW (TBR); yansıyan güç MPM'e döner | ≥135 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Fiziksel arayüz | MIL-STD-704F 28 VDC (4. nesil jet uçağı: 28 VDC ve 115/200 VAC 3 faz 400 Hz mevcut; 270 VDC yok) | Pod iç 28 VDC barası (pod güç modülünden; pylon 115/200 VAC 3 faz 400 Hz) |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤620 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤560 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Aktör | Soğutma Ortamı (jet ECS avionik soğutma havası; sıvı PAO seçeneği) | Soğutma Ortamı (pod ram hava + fan) |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ~300 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 423 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_Aktorler | ACT-04 | Not | Jet ECS hava sıcaklığı ve debisi platforma bağlı (K-J-03) | Pod ram hava + fan; yerde ve düşük hızda fan (K-JP1-03) |
| MPM_Aktorler | ACT-08 | Not | Jet titreşim spektrumu (514.8 Kat. 12) ve 9 g ivme | Pod yapısı; harici yük taşıma titreşimi (K-JP1-02) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 160 W | RF ≥ 151 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 150 W (flanş); yansıyan güç geri döner | RF ≥ 135 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-14 | Akış | Isı akışı ≈ 466 W (yayın) | Isı akışı ≈ 423 W (yayın) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, port A (±45° eğik montaj) · Işıma, eğik doğrusal polarizasyon · ≥ 11,… |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · 50 Ω sonlandırma yükü (port B) · Kullanılmayan portun sonlandırılması · ≥ 5 W CW |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · Döner montaj flanşı (45° adımlı, −5° depresyon) · Eğik montaj ve depresyon açısı · ±45°; −5° (TBR) |
| ALT_Bilesenler | SC-ANT-04 | eklendi |  | PC-05/06 · Radom (burun / kuyruk) · Çevre koruması, aerodinamik · ≤ 0,5 dB @ 18 GHz (TBR) |

### 6.3 JP4 — `JP4_Pod_127RH1_Jet.xlsx`

*JP4 — Jet pod: burun ve kuyrukta 1'er CAES/Frontgrade 127RH1 (±45° eğik), SPDT, 115/200 VAC 3 faz pylon (4. nesil jet uçağı uyumlu), ram hava + fan*

#### 6.3.1 Fiziksel mimari (JP4)

Mimari tabandan farklı; bütün fiziksel bileşenler yeniden çizildi.

```mermaid
flowchart TB
  n_PC_01["<b>PC-01</b><br/>RWR LRM (RWR/ESM + sistem<br/>görev yöneticisi, 2 kanal<br/>ön/arka)<br/><i>LRM (pod içinde)</i>"]
  n_PC_02["<b>PC-02</b><br/>Jammer LRU (Teknik<br/>Üreteci/DRFM + alıcı ön katı)<br/><i>LRM (pod içinde)</i>"]
  n_PC_03["<b>PC-03</b><br/>MPM (SSPA + konvansiyonel TWT<br/>+ EPC, 115/200 VAC 3 faz<br/>girişli)<br/><i>LRM (pod içinde) — Model 2'de<br/>CI</i>"]
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SPDT) ve kısa<br/>kablolama<br/><i>LRM (pod içinde)</i>"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 1 adet (burun<br/>radomu, 0°, −5° depresyon<br/>TBR), CAES/Frontgrade 127RH1<br/>EW ho…<br/><i>LRM (pod içinde)</i>"]
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 1 adet<br/>(kuyruk radomu, 180°, −5°<br/>depresyon TBR),<br/>CAES/Frontgrade 127RH1…<br/><i>LRM (pod içinde)</i>"]
  n_PC_07["<b>PC-07</b><br/>Pod güç modülü (115/200 VAC 3<br/>faz 400 Hz → 28 VDC, %92, SSPC<br/>kanallı, izlemeli)<br/><i>LRM (pod içinde)</i>"]
  n_PC_08["<b>PC-08</b><br/>Pod yapısı: gövde,<br/>burun/kuyruk radomları, askı<br/>kulakları, ram hava girişi ve<br/>fanlar<br/><i>Aracı seviyesinde tek LRU<br/>(yapı)</i>"]
  n_PC_09["<b>PC-09</b><br/>Jammer RX antenleri (2 adet<br/>ön/arka, pod içinde, TBR)<br/><i>LRM (pod içinde)</i>"]
  n_PC_10["<b>PC-10</b><br/>RWR antenleri (2 adet ön/arka,<br/>her biri ±60°, TBR)<br/><i>LRM (pod içinde)</i>"]
  x_u_ak_g_rev_bilgisayar_[/"uçak görev bilgisayarı"/]
  x_platform_ayr_klar_[/"platform ayrıkları"/]
  x_so_utma[/"soğutma"/]
  x_Pylon_115_200_VAC_3_faz_400_Hz[/"Pylon 115/200 VAC 3 faz<br/>400 Hz"/]
  x_platform__EH_g___kes__ayr___[/"platform 'EH güç kes'<br/>ayrığı"/]
  x_Platform_pylonu[/"Platform pylonu"/]
  x_ram_hava[/"ram hava"/]
  n_PC_01 --- n_PC_10
  n_PC_01 ---|"insansızda YKİ"| x_u_ak_g_rev_bilgisayar_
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
  n_PC_07 ---|"MIL-STD-1760 sınıfı umbilikal…"| x_Pylon_115_200_VAC_3_faz_400_Hz
  n_PC_07 --- x_platform__EH_g___kes__ayr___
  n_PC_08 ---|"askı, sway-brace, umbilikal"| x_Platform_pylonu
  n_PC_08 --- x_ram_hava
  n_PC_05 ---|"Kosit_Butcesi §2"| n_PC_09
  n_PC_06 ---|"Kosit_Butcesi §2"| n_PC_09
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class x_u_ak_g_rev_bilgisayar_,x_platform_ayr_klar_,x_so_utma,x_Pylon_115_200_VAC_3_faz_400_Hz,x_platform__EH_g___kes__ayr___,x_Platform_pylonu,x_ram_hava dis
```

#### 6.3.2 LA → PA tahsisi (JP4)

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
    n_PC_03["<b>PC-03</b><br/>MPM (SSPA + konvansiyonel TWT +<br/>EPC, 115/200 VAC 3 faz girişli)<br/><i>LRM (pod içinde) — Model 2'de CI</i>"]
    n_PC_04["<b>PC-04</b><br/>RF Anahtar (SPDT) ve kısa<br/>kablolama<br/><i>LRM (pod içinde)</i>"]
    n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 1 adet (burun<br/>radomu, 0°, −5° depresyon TBR),<br/>CAES/Frontgrade 127RH1 EW ho…<br/><i>LRM (pod içinde)</i>"]
    n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 1 adet (kuyruk<br/>radomu, 180°, −5° depresyon TBR),<br/>CAES/Frontgrade 127RH1…<br/><i>LRM (pod içinde)</i>"]
    n_PC_07["<b>PC-07</b><br/>Pod güç modülü (115/200 VAC 3 faz<br/>400 Hz → 28 VDC, %92, SSPC<br/>kanallı, izlemeli)<br/><i>LRM (pod içinde)</i>"]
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

#### 6.3.3 TX anten konfigürasyonu (JP4)

```mermaid
flowchart TB
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SPDT) ve kısa<br/>kablolama"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 1 adet (burun<br/>radomu, 0°, −5° depresyon TBR),<br/>CAES/Frontgrade 127RH1 EW hornu,<br/>WRD650–koaks adaptörlü (≥…"]
  n_PC_04 -->|RF| n_PC_05
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 1 adet (kuyruk<br/>radomu, 180°, −5° depresyon TBR),<br/>CAES/Frontgrade 127RH1 EW hornu,<br/>WRD650–koaks adaptör…"]
  n_PC_04 -->|RF| n_PC_06
  subgraph sg_cfg["JP4: her TX antenin konfigürasyon parçaları"]
    direction TB
    n_SC_ANT_01["<b>SC-ANT-01</b><br/>CAES/Frontgrade 127RH1 EW<br/>hornu (±45° eğik montaj)<br/><i>5–8 dBi, E 30° / H 60°, güç<br/>TBR</i>"]
    n_SC_ANT_02["<b>SC-ANT-02</b><br/>WRD650 dalga kılavuzu – koaks<br/>adaptörü<br/><i>≥ 800 W CW, 0,2 dB</i>"]
    n_SC_ANT_03["<b>SC-ANT-03</b><br/>Döner montaj flanşı (45°<br/>adımlı, −5° depresyon)<br/><i>±45°, −5° (TBR)</i>"]
    n_SC_ANT_04["<b>SC-ANT-04</b><br/>Radom (burun / kuyruk)<br/><i>≤ 0,5 dB @ 18 GHz (TBR)</i>"]
  end
  n_PC_05 --> sg_cfg
  n_PC_06 --> sg_cfg
```

#### 6.3.4 MPM fiziksel bileşen arayüzleri (JP4)

MPM fiziksel yapısı tabandan farklı (yükselteç sınıfı / güç girişi).

```mermaid
flowchart TB
  n_MPC_01["<b>MPC-01</b><br/>SSPA Sürücü Modülü"]
  n_MPC_02["<b>MPC-02</b><br/>Konvansiyonel TWT (≈ 712<br/>W, TBR)"]
  n_MPC_03["<b>MPC-03</b><br/>Çıkış Montajı"]
  n_MPC_04["<b>MPC-04</b><br/>EPC — Giriş/LV Bölümü"]
  n_MPC_05["<b>MPC-05</b><br/>EPC — HV Bölümü"]
  n_MPC_06["<b>MPC-06</b><br/>Kontrol Kartı"]
  n_MPC_07["<b>MPC-07</b><br/>Şasi ve Termal Yapı"]
  n_MPC_08["<b>MPC-08</b><br/>MPM Yazılımı (CSCI)"]
  x_Exciter[/"Exciter"/]
  x_RF_Anahtar[/"RF Anahtar"/]
  x_115_200_VAC_3_faz_400_Hz[/"115/200 VAC 3 faz 400 Hz"/]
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
  n_MPC_04 ---|"dış"| x_115_200_VAC_3_faz_400_Hz
  n_MPC_04 --- n_MPC_05
  n_MPC_04 --- n_MPC_06
  n_MPC_05 ---|"kontrol/telemetri"| n_MPC_06
  n_MPC_06 ---|"dış"| x_RWR_GY
  n_MPC_06 ---|"dış"| x_platform_ayr_klar_
  n_MPC_07 ---|"dış"| x_Platform_montaj__ve_so_utma
  n_MPC_06 --- n_MPC_08
  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3
  class x_Exciter,x_RF_Anahtar,x_115_200_VAC_3_faz_400_Hz,x_RWR_GY,x_platform_ayr_klar_,x_Platform_montaj__ve_so_utma dis
```

#### 6.3.5 MPM konfigürasyon ağacı (JP4)

```mermaid
flowchart LR
  kok(["<b>MPM (PC-03)</b>"])
  subgraph n_MPC_02_sg["MPC-02 Konvansiyonel TWT (≈ 712 W, TBR)"]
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
    n_SC_LV_01["<b>SC-LV-01</b><br/>EMI filtresi (3 faz AC,<br/>diferansiyel + ortak mod)<br/><i>Bastırma, seri kayıp</i>"]
    n_SC_LV_02["<b>SC-LV-02</b><br/>İnrush sınırlayıcı ve giriş<br/>korumaları<br/><i>Akım sınırı, seri direnç</i>"]
    n_SC_LV_03["<b>SC-LV-03</b><br/>Hold-up kondansatör bankı (PFC<br/>çıkış barasında, ≈ 650 V)<br/><i>Kullanılabilir enerji</i>"]
    n_SC_LV_04["<b>SC-LV-04</b><br/>DC bara (MPC-05 besleme yolu)<br/><i>Kayıp</i>"]
    n_SC_LV_05["<b>SC-LV-05</b><br/>LV DC/DC dönüştürücüler<br/><i>Verim, dalgalanma</i>"]
    n_SC_LV_06["<b>SC-LV-06</b><br/>Senkronizasyon saati<br/><i>Frekans, faz</i>"]
    n_SC_LV_07["<b>SC-LV-07</b><br/>3 faz aktif PFC doğrultucu<br/><i>Verim ≥ %96, PF ≥ 0,95, akım<br/>harmonikleri, faz dengesizliği</i>"]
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

#### 6.3.x Model fark tablosu (JP4 − J0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| OA_Varliklar | OE-01 | Not |  | Pod varyantı: EH sistemi harici yük (pod) olarak taşınır; karıştırma ve algılama yalnız ön ve arka (kullanıcı… |
| OA_Faaliyetler | OA-01 | MPM ile ilgisi | Yok (RWR LRU, EH sistemi içinde — K-12) | Yok (RWR LRM, pod içinde); pod varyantında yalnız ön/arka sektör, yön sektör düzeyinde |
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin iki TX antenden (ön/arka) birine yönlendirilmesi ve ±45° eğik doğrusal polarizasyon ile ışınması |
| LA_Fonksiyonlar | LF-09 | Açıklama | 28 VDC primer gücün kanal bazında koruması, dağıtımı, sıralaması, izlenmesi ve uzaktan kontrolü | 115/200 VAC 3 faz 400 Hz pylon gücünün 28 VDC iç baraya dönüştürülmesi; LC-03'e 115/200 VAC 3 faz dağıtımı; k… |
| LA_Fonksiyonlar | LF-10 | Açıklama | Dağıtılan ısının platform soğutmasına aktarılması | Dağıtılan ısının pod soğutmasına (ram hava + fan) aktarılması |
| LA_Fonksiyonlar | LF-14 | Açıklama | 6–18 GHz tehdit radarlarının 360° algılanması, kimliklendirilmesi ve yön bulma; jammer/MPM arızasında uyarını… | 6–18 GHz tehdit radarlarının ön ve arka sektörlerde (±60°, TBR) algılanması, kimliklendirilmesi ve sektör (ön… |
| LA_Bilesenler | LC-04 | PA'ya tahsis (fiziksel bileşen) | PC-04 RF Anahtar (SP4T)/Kablolama; PC-05 Ön Antenler (FR, FL); PC-06 Arka Antenler (AR, AL) | PC-04 RF Anahtar (SPDT)/kablolama; PC-05 Ön anten (burun); PC-06 Arka anten (kuyruk) |
| LA_Bilesenler | LC-07 | PA'ya tahsis (fiziksel bileşen) | PC-07 Güç Dağıtım Birimi | PC-07 Pod güç modülü (115/200 VAC 3 faz 400 Hz → 28 VDC) |
| LA_Bilesenler | LC-08 | PA'ya tahsis (fiziksel bileşen) | PC-08 Montaj/Soğutma Arayüzü; her PC'nin ısı yolu | PC-08 Pod yapısı ve soğutma (ram hava + fan); her LRM'nin ısı yolu |
| PA_Bilesenler | PC-01 | Fiziksel Bileşen | RWR LRU (RWR/ESM + sistem görev yöneticisi) | RWR LRM (RWR/ESM + sistem görev yöneticisi; 2 kanal ön/arka) |
| PA_Bilesenler | PC-01 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-01 | Arayüzler | PC-10 RWR antenleri, uçak görev bilgisayarı (insansızda YKİ), tüm LRU'lar (kontrol), MPM (darbe işareti), PC-… | PC-10 RWR antenleri, uçak görev bilgisayarı (insansızda YKİ) (pylon umbilikali üzerinden), tüm LRM'ler (kontr… |
| PA_Bilesenler | PC-02 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-03 | Fiziksel Bileşen | MPM (SSPA + TWT + EPC) | MPM (SSPA + konvansiyonel TWT + EPC; 115/200 VAC 3 faz girişli) |
| PA_Bilesenler | PC-03 | Tip | LRU — Model 2'de CI | LRM (pod içinde) — Model 2'de CI |
| PA_Bilesenler | PC-04 | Fiziksel Bileşen | RF Anahtar (SP4T) ve Kablolama | RF Anahtar (SPDT) ve kısa kablolama |
| PA_Bilesenler | PC-04 | Tip | LRU + kablo | LRM (pod içinde) |
| PA_Bilesenler | PC-04 | Arayüzler | MPM, dört TX anten (FR/FL/AR/AL), RWR-GY (anahtar komutu) | MPM, iki TX anten (ön/arka), RWR-GY (anahtar komutu) |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 1 adet (burun radomu, 0°, −5° depresyon TBR); CAES/Frontgrade 127RH1 EW hornu, WRD650–koaks ad… |
| PA_Bilesenler | PC-05 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 1 adet (kuyruk radomu, 180°, −5° depresyon TBR); CAES/Frontgrade 127RH1 EW hornu, WRD650–koa… |
| PA_Bilesenler | PC-06 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-07 | Fiziksel Bileşen | Güç Dağıtım Birimi (PDU, SSPC kanallı, izlemeli) | Pod güç modülü (115/200 VAC 3 faz 400 Hz → 28 VDC, %92; SSPC kanallı, izlemeli) |
| PA_Bilesenler | PC-07 | Tip | LRU | LRM (pod içinde) |
| PA_Bilesenler | PC-07 | Arayüzler | Platform 28 VDC barası, tüm PC'ler (güç), PC-01 RWR-GY (veri: kanal durumu/komut), platform 'EH güç kes' ayrı… | Pylon 115/200 VAC 3 faz 400 Hz (MIL-STD-1760 sınıfı umbilikal, TBR), tüm PC'ler (28 VDC), PC-03 MPM (115 VAC… |
| PA_Bilesenler | PC-08 | Fiziksel Bileşen | Montaj / Soğutma Arayüzü | Pod yapısı: gövde, burun/kuyruk radomları, askı kulakları, ram hava girişi ve fanlar |
| PA_Bilesenler | PC-08 | Tip | Yapısal | Aracı seviyesinde tek LRU (yapı) |
| PA_Bilesenler | PC-08 | Arayüzler | Uçak ECS (avionik soğutma havası; sıvı PAO seçeneği K-J-03), tüm LRU'lar | Platform pylonu (askı, sway-brace, umbilikal), ram hava, tüm LRM'ler (montaj, soğutma havası) |
| PA_Bilesenler | PC-09 | Fiziksel Bileşen | Jammer RX antenleri (2 adet ön/arka, TBR) | Jammer RX antenleri (2 adet ön/arka, pod içinde, TBR) |
| PA_Bilesenler | PC-09 | Tip | Gövde antenleri (jet gövdesine gömülü, K-J-04) | LRM (pod içinde) |
| PA_Bilesenler | PC-10 | Fiziksel Bileşen | RWR antenleri (4 adet, 360°, TBR) | RWR antenleri (2 adet ön/arka, her biri ±60°, TBR) |
| PA_Bilesenler | PC-10 | Tip | Gövde antenleri (jet gövdesine gömülü, K-J-04) | LRM (pod içinde) |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥150 W CW (TBR); yansıyan güç MPM'e döner | ≥635 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Aktör | Platform DC Güç Barası | Platform AC Güç Barası |
| MPM_Aktorler | ACT-03 | Fiziksel arayüz | MIL-STD-704F 28 VDC (4. nesil jet uçağı: 28 VDC ve 115/200 VAC 3 faz 400 Hz mevcut; 270 VDC yok) | MIL-STD-704F 115/200 VAC 3 faz 400 Hz (4. nesil jet uçağı uyumlu), pylon umbilikali üzerinden |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤620 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤2595 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Aktör | Soğutma Ortamı (jet ECS avionik soğutma havası; sıvı PAO seçeneği) | Soğutma Ortamı (pod ram hava + fan) |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ~300 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 1958 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_Aktorler | ACT-04 | Not | Jet ECS hava sıcaklığı ve debisi platforma bağlı (K-J-03) | Pod ram hava + fan; yerde ve düşük hızda fan (K-JP4-03) |
| MPM_Aktorler | ACT-08 | Not | Jet titreşim spektrumu (514.8 Kat. 12) ve 9 g ivme | Pod yapısı; harici yük taşıma titreşimi (K-JP4-02) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 160 W | RF ≥ 712 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 150 W (flanş); yansıyan güç geri döner | RF ≥ 635 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-14 | Akış | Isı akışı ≈ 466 W (yayın) | Isı akışı ≈ 1958 W (yayın) |
| MPM_PA_Bilesenler | MPC-02 | Fiziksel Bileşen | Mini-TWT | Konvansiyonel TWT (≈ 712 W, TBR) |
| MPM_PA_Bilesenler | MPC-02 | Tip | Satın alınan bileşen (kritik) | Satın alınan bileşen (kritik, uzun tedarik) |
| MPM_PA_Bilesenler | MPC-02 | Teknoloji (aday, TBR) | Gridli, PPM odaklı, harmonik bastırmalı helix, 4 kademeli kolektör | Gridli, PPM veya solenoid odaklı (TBR), harmonik bastırmalı helix, çok kademeli kolektör; ayrı EPC (K-JP4-07) |
| MPM_PA_Bilesenler | MPC-04 | Teknoloji (aday, TBR) | MIL-STD-704F EMI filtresi, inrush sınırlayıcı, hold-up kondansatörü, LV DC/DC | MIL-STD-704F AC EMI filtresi, 3 faz aktif PFC doğrultucu (≈ 650 V DC bara, TBR), inrush sınırlayıcı, hold-up… |
| MPM_PA_Bilesenler | MPC-04 | Arayüzler | 28 VDC (dış), MPC-05, MPC-01, MPC-06 | 115/200 VAC 3 faz 400 Hz (dış), MPC-05, MPC-01, MPC-06 |
| ALT_Bilesenler | SC-LV-01 | Alt bileşen | EMI filtresi (diferansiyel + ortak mod) | EMI filtresi (3 faz AC, diferansiyel + ortak mod) |
| ALT_Bilesenler | SC-LV-02 | İşlev | Ani akım, ters polarite, aşırı gerilim | Ani akım, faz kaybı ve ters faz sırası, aşırı gerilim |
| ALT_Bilesenler | SC-LV-03 | Alt bileşen | Hold-up kondansatör bankı | Hold-up kondansatör bankı (PFC çıkış barasında, ≈ 650 V) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · CAES/Frontgrade 127RH1 EW hornu (±45° eğik montaj) · Geniş hüzmeli ışıma, doğrusal polarizasyon ·… |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · WRD650 dalga kılavuzu – koaks adaptörü · MPM koaks hattından anten dalga kılavuzuna geçiş · ≥ 800… |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · Döner montaj flanşı (45° adımlı, −5° depresyon) · Eğik montaj ve depresyon açısı · ±45°; −5° (TBR) |
| ALT_Bilesenler | SC-ANT-04 | eklendi |  | PC-05/06 · Radom (burun / kuyruk) · Çevre koruması, aerodinamik · ≤ 0,5 dB @ 18 GHz (TBR) |
| ALT_Bilesenler | SC-LV-07 | eklendi |  | MPC-04 · 3 faz aktif PFC doğrultucu · 115/200 VAC → ≈ 650 V DC bara, güç faktörü düzeltme · Verim ≥ %96, PF ≥… |
