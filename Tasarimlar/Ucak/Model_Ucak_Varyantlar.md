# Arcadia modeli — Jet uçağı: gövde içi varyant farkları (J1–J3)

Ortak model (OA, LA, PA, MPM, konfigürasyon ağacı) ve ortaklık matrisi: [Model_Ucak.md](Model_Ucak.md). Bu dosya yalnız tabana (`J0_Taban_Jet.xlsx`) göre değişenleri gösterir; `tools/model_cizim.py Ucak` ile üretilir.

## 6. Varyant farkları

### 6.1 Değerler (yapı aynı, değerler varyanta göre)

| Gereksinim | J0 | J1 | J2 | J3 |
|---|---|---|---|---|
| MPM çıkışı (EHS-PA-002) | ≥ 285 W | ≥ 320 W | ≥ 365 W | ≥ 355 W |
| MPM giriş gücü limiti (EHS-PA-013) | ≤ 1140 / ≤ 120 W | ≤ 1275 / ≤ 120 W | ≤ 1450 / ≤ 120 W | ≤ 1410 / ≤ 120 W |
| MPM ısısı (EHS-PA-021) | ≈ 852 W | ≈ 952 W | ≈ 1081 W | ≈ 1053 W |
| MPM kütlesi (EHS-PA-018) | ≤ 6,1 kg | ≤ 6,5 kg | ≤ 7,0 kg | ≤ 6,9 kg |
| Ani akım (MPM-SA-087) | ≤ 82 A; ≤ 10 ms | ≤ 92 A; ≤ 10 ms | ≤ 104 A; ≤ 10 ms | ≤ 101 A; ≤ 10 ms |
| Lineer kazanç (EHS-PA-106) | ≥ 58,8 dB; ≥ 20 dB ayar; ≥ 50 dB | ≥ 59,3 dB; ≥ 20 dB ayar; ≥ 50 dB | ≥ 59,9 dB; ≥ 20 dB ayar; ≥ 50 dB | ≥ 59,7 dB; ≥ 20 dB ayar; ≥ 50 dB |
| RF yolu (anahtar + kablo) (EHS-PA-033) | ≤ 1,5 dB; ≥ 360 W | ≤ 1,5 dB; ≥ 400 W | ≤ 1,5 dB; ≥ 460 W | ≤ 1,5 dB; ≥ 450 W |
| TX anten (EHS-PA-037) | 4 × 1,0 kg; 50.000 h | 4 × 2,02 kg; 50.000 h | 4 × 2,27 kg; 50.000 h | 4 × 2,20 kg; 50.000 h |

### 6.2 J1 — `J1_QuadRidge_EgikTekPort_Jet.xlsx`

*J1 — Jet (gövde içi): AS-48461-07 tek port (diğer port sonlandırılmış), ±45° eğik montaj; hazır parçalar*

#### 6.2.1 TX anten konfigürasyonu (J1)

Yalnız TX anten bileşeni ve konfigürasyon parçaları tabandan farklı; geri kalan PA ortak modeldeki gibi.

```mermaid
flowchart TB
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SP4T) ve<br/>Kablolama"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 2 adet: FR (30°),<br/>FL (330°), AS-48461-07 quad-ridge<br/>horn, tek port (diğer port 50 Ω<br/>yükte), ±45° eğik"]
  n_PC_04 -->|RF| n_PC_05
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 2 adet: AR<br/>(150°), AL (210°), AS-48461-07<br/>quad-ridge horn, tek port (diğer<br/>port 50 Ω yükte), ±45° eğik"]
  n_PC_04 -->|RF| n_PC_06
  subgraph sg_cfg["J1: her TX antenin konfigürasyon parçaları"]
    direction TB
    n_SC_ANT_01["<b>SC-ANT-01</b><br/>AS-48461-07 quad-ridge horn,<br/>port A (±45° eğik montaj)<br/><i>≥ 11,5 dBi, 200 W CW/port</i>"]
    n_SC_ANT_02["<b>SC-ANT-02</b><br/>50 Ω sonlandırma yükü (port B)<br/><i>≥ 5 W CW</i>"]
    n_SC_ANT_03["<b>SC-ANT-03</b><br/>Döner montaj flanşı (45°<br/>adımlı)<br/><i>±45°</i>"]
  end
  n_PC_05 --> sg_cfg
  n_PC_06 --> sg_cfg
```

#### 6.2.2 MPM fiziksel bileşen arayüzleri (J1)

MPM fiziksel yapısı tabandan farklı (yükselteç sınıfı / güç girişi).

```mermaid
flowchart TB
  n_MPC_01["<b>MPC-01</b><br/>SSPA Sürücü Modülü"]
  n_MPC_02["<b>MPC-02</b><br/>Konvansiyonel TWT (≈ 359<br/>W, tek tüp, TBR)"]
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

#### 6.2.3 MPM konfigürasyon ağacı (J1)

```mermaid
flowchart LR
  kok(["<b>MPM (PC-03)</b>"])
  subgraph n_MPC_02_sg["MPC-02 Konvansiyonel TWT (≈ 359 W, tek tüp, TB…"]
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

#### 6.2.x Model fark tablosu (J1 − J0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ±45° eğik doğrusal polarizasyon ile ışınması |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 2 adet: FR (30°), FL (330°); AS-48461-07 quad-ridge horn, tek port (diğer port 50 Ω yükte), ±4… |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 2 adet: AR (150°), AL (210°); AS-48461-07 quad-ridge horn, tek port (diğer port 50 Ω yükte),… |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥285 W CW (TBR); yansıyan güç MPM'e döner | ≥320 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤1140 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤1275 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ≈ 852 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 952 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 320 W | RF ≥ 359 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 285 W (flanş); yansıyan güç geri döner | RF ≥ 320 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-14 | Akış | Isı akışı ≈ 852 W (yayın) | Isı akışı ≈ 952 W (yayın) |
| MPM_PA_Bilesenler | MPC-02 | Fiziksel Bileşen | Konvansiyonel TWT (≈ 320 W, tek tüp, TBR) | Konvansiyonel TWT (≈ 359 W, tek tüp, TBR) |
| MPM_PA_Bilesenler | MPC-02 | Teknoloji (aday, TBR) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J0-05) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J1-05) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, port A (±45° eğik montaj) · Işıma, eğik doğrusal polarizasyon · ≥ 11,… |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · 50 Ω sonlandırma yükü (port B) · Kullanılmayan portun sonlandırılması · ≥ 5 W CW |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · Döner montaj flanşı (45° adımlı) · Eğik montaj açısı · ±45° |

### 6.3 J2 — `J2_QuadRidge_Dairesel_Hibrit_Jet.xlsx`

*J2 — Jet (gövde içi): AS-48461-07 iki port + özel geliştirilecek yüksek güçlü 90° hibrit, dairesel polarizasyon*

#### 6.3.1 TX anten konfigürasyonu (J2)

Yalnız TX anten bileşeni ve konfigürasyon parçaları tabandan farklı; geri kalan PA ortak modeldeki gibi.

```mermaid
flowchart TB
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SP4T) ve<br/>Kablolama"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 2 adet: FR (30°),<br/>FL (330°), AS-48461-07 quad-ridge<br/>horn, iki port + 90° hibrit"]
  n_PC_04 -->|RF| n_PC_05
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 2 adet: AR<br/>(150°), AL (210°), AS-48461-07<br/>quad-ridge horn, iki port + 90°<br/>hibrit"]
  n_PC_04 -->|RF| n_PC_06
  subgraph sg_cfg["J2: her TX antenin konfigürasyon parçaları"]
    direction TB
    n_SC_ANT_01["<b>SC-ANT-01</b><br/>AS-48461-07 quad-ridge horn, H<br/>ve V portları<br/><i>200 W CW/port, port izleme<br/>±1,5 dB / ±17°</i>"]
    n_SC_ANT_02["<b>SC-ANT-02</b><br/>Yüksek güçlü 90° hibrit (özel<br/>geliştirme)<br/><i>≥ 325 W CW, ≤ 0,6 dB, ±0,5 dB<br/>/ ±5°</i>"]
    n_SC_ANT_03["<b>SC-ANT-03</b><br/>50 Ω yük (hibritin izole<br/>portu)<br/><i>≥ 325 W CW, ≤ 0,6 dB, ±0,5 dB<br/>/ ±5°</i>"]
  end
  n_PC_05 --> sg_cfg
  n_PC_06 --> sg_cfg
```

#### 6.3.2 MPM fiziksel bileşen arayüzleri (J2)

MPM fiziksel yapısı tabandan farklı (yükselteç sınıfı / güç girişi).

```mermaid
flowchart TB
  n_MPC_01["<b>MPC-01</b><br/>SSPA Sürücü Modülü"]
  n_MPC_02["<b>MPC-02</b><br/>Konvansiyonel TWT (≈ 410<br/>W, tek tüp, TBR)"]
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

#### 6.3.3 MPM konfigürasyon ağacı (J2)

```mermaid
flowchart LR
  kok(["<b>MPM (PC-03)</b>"])
  subgraph n_MPC_02_sg["MPC-02 Konvansiyonel TWT (≈ 410 W, tek tüp, TB…"]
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

#### 6.3.x Model fark tablosu (J2 − J0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve dairesel polarizasyon (90° hibrit) ile ışınma… |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 2 adet: FR (30°), FL (330°); AS-48461-07 quad-ridge horn, iki port + 90° hibrit |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 2 adet: AR (150°), AL (210°); AS-48461-07 quad-ridge horn, iki port + 90° hibrit |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥285 W CW (TBR); yansıyan güç MPM'e döner | ≥365 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤1140 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤1450 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ≈ 852 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 1081 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 320 W | RF ≥ 410 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 285 W (flanş); yansıyan güç geri döner | RF ≥ 365 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-14 | Akış | Isı akışı ≈ 852 W (yayın) | Isı akışı ≈ 1081 W (yayın) |
| MPM_PA_Bilesenler | MPC-02 | Fiziksel Bileşen | Konvansiyonel TWT (≈ 320 W, tek tüp, TBR) | Konvansiyonel TWT (≈ 410 W, tek tüp, TBR) |
| MPM_PA_Bilesenler | MPC-02 | Teknoloji (aday, TBR) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J0-05) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J2-05) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, H ve V portları · Işıma (iki ortogonal port) · 200 W CW/port; port iz… |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · Yüksek güçlü 90° hibrit (özel geliştirme) · İki portu 90° fazla besleyerek dairesel polarizasyon ·… |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · 50 Ω yük (hibritin izole portu) · Ters el yansımasının sönümlenmesi · ≥ 325 W CW; ≤ 0,6 dB; ±0,5 d… |

### 6.4 J3 — `J3_QuadRidge_HV_Anahtar_Jet.xlsx`

*J3 — Jet (gövde içi): AS-48461-07 iki port + hazır yüksek güçlü SPDT anahtar, polarizasyon (H/V) tehdide göre seçilir*

#### 6.4.1 TX anten konfigürasyonu (J3)

Yalnız TX anten bileşeni ve konfigürasyon parçaları tabandan farklı; geri kalan PA ortak modeldeki gibi.

```mermaid
flowchart TB
  n_PC_04["<b>PC-04</b><br/>RF Anahtar (SP4T) ve<br/>Kablolama"]
  n_PC_05["<b>PC-05</b><br/>TX Anten — Ön, 2 adet: FR (30°),<br/>FL (330°), AS-48461-07 quad-ridge<br/>horn, iki port + SPDT polarizasyon<br/>anahtarı"]
  n_PC_04 -->|RF| n_PC_05
  n_PC_06["<b>PC-06</b><br/>TX Anten — Arka, 2 adet: AR<br/>(150°), AL (210°), AS-48461-07<br/>quad-ridge horn, iki port + SPDT<br/>polarizasyon anahtarı"]
  n_PC_04 -->|RF| n_PC_06
  subgraph sg_cfg["J3: her TX antenin konfigürasyon parçaları"]
    direction TB
    n_SC_ANT_01["<b>SC-ANT-01</b><br/>AS-48461-07 quad-ridge horn, H<br/>ve V portları<br/><i>200 W CW/port, portlar arası ≥<br/>25 dB</i>"]
    n_SC_ANT_02["<b>SC-ANT-02</b><br/>Yüksek güçlü SPDT polarizasyon<br/>anahtarı<br/><i>≥ 315 W CW, ≤ 0,5 dB, ≤ 20 ms</i>"]
    n_SC_ANT_03["<b>SC-ANT-03</b><br/>50 Ω yük (seçilmeyen port)<br/><i>≥ 5 W CW</i>"]
    n_SC_ANT_04["<b>SC-ANT-04</b><br/>Anahtar sürücüsü ve komut<br/>hattı<br/><i>≤ 20 ms</i>"]
  end
  n_PC_05 --> sg_cfg
  n_PC_06 --> sg_cfg
  n_PC_01["<b>PC-01</b><br/>RWR LRU (RWR/ESM + sistem<br/>görev yöneticisi)"]
  n_PC_01 -.->|"polarizasyon komutu"| n_SC_ANT_04
```

#### 6.4.2 MPM fiziksel bileşen arayüzleri (J3)

MPM fiziksel yapısı tabandan farklı (yükselteç sınıfı / güç girişi).

```mermaid
flowchart TB
  n_MPC_01["<b>MPC-01</b><br/>SSPA Sürücü Modülü"]
  n_MPC_02["<b>MPC-02</b><br/>Konvansiyonel TWT (≈ 398<br/>W, tek tüp, TBR)"]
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

#### 6.4.3 MPM konfigürasyon ağacı (J3)

```mermaid
flowchart LR
  kok(["<b>MPM (PC-03)</b>"])
  subgraph n_MPC_02_sg["MPC-02 Konvansiyonel TWT (≈ 398 W, tek tüp, TB…"]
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

#### 6.4.x Model fark tablosu (J3 − J0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| LA_Fonksiyonlar | LF-02 | Açıklama | Teknik seçimi, ≥4 tehdit için zaman/frekans/sektör kaynağı atama | Teknik seçimi, ≥4 tehdit için zaman/frekans/sektör kaynağı atama; tehdit polarizasyonuna göre TX polarizasyon… |
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve H/V seçilebilir doğrusal polarizasyon ile ışı… |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 2 adet: FR (30°), FL (330°); AS-48461-07 quad-ridge horn, iki port + SPDT polarizasyon anahtarı |
| PA_Bilesenler | PC-05 | Arayüzler | RF Anahtar | RF Anahtar; PC-01 RWR-GY (polarizasyon anahtarı komutu) |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 2 adet: AR (150°), AL (210°); AS-48461-07 quad-ridge horn, iki port + SPDT polarizasyon anah… |
| PA_Bilesenler | PC-06 | Arayüzler | RF Anahtar | RF Anahtar; PC-01 RWR-GY (polarizasyon anahtarı komutu) |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥285 W CW (TBR); yansıyan güç MPM'e döner | ≥355 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤1140 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤1410 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ≈ 852 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 1053 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 320 W | RF ≥ 398 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 285 W (flanş); yansıyan güç geri döner | RF ≥ 355 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-14 | Akış | Isı akışı ≈ 852 W (yayın) | Isı akışı ≈ 1053 W (yayın) |
| MPM_PA_Bilesenler | MPC-02 | Fiziksel Bileşen | Konvansiyonel TWT (≈ 320 W, tek tüp, TBR) | Konvansiyonel TWT (≈ 398 W, tek tüp, TBR) |
| MPM_PA_Bilesenler | MPC-02 | Teknoloji (aday, TBR) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J0-05) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J3-05) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, H ve V portları · Işıma (seçilen port) · 200 W CW/port; portlar arası… |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · Yüksek güçlü SPDT polarizasyon anahtarı · H veya V portunu seçme · ≥ 315 W CW; ≤ 0,5 dB; ≤ 20 ms |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · 50 Ω yük (seçilmeyen port) · Seçilmeyen portun sonlandırılması · ≥ 5 W CW |
| ALT_Bilesenler | SC-ANT-04 | eklendi |  | PC-05/06 · Anahtar sürücüsü ve komut hattı · RWR-GY polarizasyon komutunun uygulanması · ≤ 20 ms |
