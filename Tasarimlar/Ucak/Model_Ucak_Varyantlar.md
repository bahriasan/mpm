# Arcadia modeli — Jet uçağı: gövde içi varyant farkları (J1–J3)

Ortak model: [Model_Ucak.md](Model_Ucak.md) (EH sistemi) ve [Model_Ucak_MPM.md](Model_Ucak_MPM.md) (MPM). Bu dosya yalnız tabana (`J0_Taban_Jet.xlsx`) göre değişenleri gösterir; `tools/model_cizim.py Ucak` ile üretilir.

## 7. Varyant farkları

### 7.1 Değerler (yapı aynı, değerler varyanta göre)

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

### 7.2 J1 — `J1_QuadRidge_EgikTekPort_Jet.xlsx`

*J1 — Jet (gövde içi): AS-48461-07 tek port (diğer port sonlandırılmış), ±45° eğik montaj; hazır parçalar*

#### 7.2.1 TX anten konfigürasyonu (J1)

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

#### 7.2.2 MPM fiziksel bileşenleri (J1)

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

#### 7.2.3 MPM konfigürasyon ağacı (J1)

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

#### 7.2.x Model fark tablosu (J1 − J0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ±45° eğik doğrusal polarizasyon ile ışınması |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 2 adet: FR (30°), FL (330°); AS-48461-07 quad-ridge horn, tek port (diğer port 50 Ω yükte), ±45° eğik |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 2 adet: AR (150°), AL (210°); AS-48461-07 quad-ridge horn, tek port (diğer port 50 Ω yükte), ±45° eğik |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥285 W CW (TBR); yansıyan güç MPM'e döner | ≥320 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤1140 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤1275 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ≈ 852 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 952 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 320 W | RF ≥ 359 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 285 W (flanş); yansıyan güç geri döner | RF ≥ 320 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-19 | Akış | Isı atımı ≈ 852 W (yayın) | Isı atımı ≈ 952 W (yayın) |
| MPM_PA_Bilesenler | MPC-02 | Fiziksel Bileşen | Konvansiyonel TWT (≈ 320 W, tek tüp, TBR) | Konvansiyonel TWT (≈ 359 W, tek tüp, TBR) |
| MPM_PA_Bilesenler | MPC-02 | Teknoloji (aday, TBR) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J0-05) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J1-05) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, port A (±45° eğik montaj) · Işıma, eğik doğrusal polarizasyon · ≥ 11,5 dBi; 200 W CW/port |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · 50 Ω sonlandırma yükü (port B) · Kullanılmayan portun sonlandırılması · ≥ 5 W CW |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · Döner montaj flanşı (45° adımlı) · Eğik montaj açısı · ±45° |

### 7.3 J2 — `J2_QuadRidge_Dairesel_Hibrit_Jet.xlsx`

*J2 — Jet (gövde içi): AS-48461-07 iki port + özel geliştirilecek yüksek güçlü 90° hibrit, dairesel polarizasyon*

#### 7.3.1 TX anten konfigürasyonu (J2)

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

#### 7.3.2 MPM fiziksel bileşenleri (J2)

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

#### 7.3.3 MPM konfigürasyon ağacı (J2)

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

#### 7.3.x Model fark tablosu (J2 − J0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve dairesel polarizasyon (90° hibrit) ile ışınması |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 2 adet: FR (30°), FL (330°); AS-48461-07 quad-ridge horn, iki port + 90° hibrit |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 2 adet: AR (150°), AL (210°); AS-48461-07 quad-ridge horn, iki port + 90° hibrit |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥285 W CW (TBR); yansıyan güç MPM'e döner | ≥365 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤1140 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤1450 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ≈ 852 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 1081 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 320 W | RF ≥ 410 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 285 W (flanş); yansıyan güç geri döner | RF ≥ 365 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-19 | Akış | Isı atımı ≈ 852 W (yayın) | Isı atımı ≈ 1081 W (yayın) |
| MPM_PA_Bilesenler | MPC-02 | Fiziksel Bileşen | Konvansiyonel TWT (≈ 320 W, tek tüp, TBR) | Konvansiyonel TWT (≈ 410 W, tek tüp, TBR) |
| MPM_PA_Bilesenler | MPC-02 | Teknoloji (aday, TBR) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J0-05) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J2-05) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, H ve V portları · Işıma (iki ortogonal port) · 200 W CW/port; port izleme ±1,5 dB / ±17° |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · Yüksek güçlü 90° hibrit (özel geliştirme) · İki portu 90° fazla besleyerek dairesel polarizasyon · ≥ 325 W CW; ≤ 0,6 dB; ±0,5 dB / ±5° |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · 50 Ω yük (hibritin izole portu) · Ters el yansımasının sönümlenmesi · ≥ 325 W CW; ≤ 0,6 dB; ±0,5 dB / ±5° |

### 7.4 J3 — `J3_QuadRidge_HV_Anahtar_Jet.xlsx`

*J3 — Jet (gövde içi): AS-48461-07 iki port + hazır yüksek güçlü SPDT anahtar, polarizasyon (H/V) tehdide göre seçilir*

#### 7.4.1 TX anten konfigürasyonu (J3)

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

#### 7.4.2 MPM fiziksel bileşenleri (J3)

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

#### 7.4.3 MPM konfigürasyon ağacı (J3)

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

#### 7.4.x Model fark tablosu (J3 − J0)

| Sayfa | Eleman | Alan | Taban | Varyant |
|---|---|---|---|---|
| LA_Fonksiyonlar | LF-02 | Açıklama | Teknik seçimi, ≥4 tehdit için zaman/frekans/sektör kaynağı atama | Teknik seçimi, ≥4 tehdit için zaman/frekans/sektör kaynağı atama; tehdit polarizasyonuna göre TX polarizasyonu (H/V) seçimi |
| LA_Fonksiyonlar | LF-05 | Açıklama | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve ışınması | RF'nin dört TX antenden (FR/FL/AR/AL) birine yönlendirilmesi ve H/V seçilebilir doğrusal polarizasyon ile ışınması |
| PA_Bilesenler | PC-05 | Fiziksel Bileşen | TX Anten — Ön, 2 adet: FR (+45°), FL (−45°) | TX Anten — Ön, 2 adet: FR (30°), FL (330°); AS-48461-07 quad-ridge horn, iki port + SPDT polarizasyon anahtarı |
| PA_Bilesenler | PC-05 | Arayüzler | RF Anahtar | RF Anahtar; PC-01 RWR-GY (polarizasyon anahtarı komutu) |
| PA_Bilesenler | PC-06 | Fiziksel Bileşen | TX Anten — Arka, 2 adet: AR (+135°), AL (−135°) | TX Anten — Arka, 2 adet: AR (150°), AL (210°); AS-48461-07 quad-ridge horn, iki port + SPDT polarizasyon anahtarı |
| PA_Bilesenler | PC-06 | Arayüzler | RF Anahtar | RF Anahtar; PC-01 RWR-GY (polarizasyon anahtarı komutu) |
| PA_Arayuzler | PI-25 | eklendi |  | PC-01 · PC-05, PC-06 · Veri / ayrık · Polarizasyon seçimi (H/V) · → |
| MPM_Aktorler | ACT-02 | Akan bilgi/enerji | ≥285 W CW (TBR); yansıyan güç MPM'e döner | ≥355 W CW (TBR); yansıyan güç MPM'e döner |
| MPM_Aktorler | ACT-03 | Akan bilgi/enerji | ≤1140 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler | ≤1410 W TX, ≤80 W bekleme (TBR); anahtarlama geçişleri, kesintiler |
| MPM_Aktorler | ACT-04 | Akan bilgi/enerji | ≈ 852 W ısı atımı TX'te (bkz. Guc_Butcesi) | ≈ 1053 W ısı atımı TX'te (bkz. Guc_Butcesi) |
| MPM_LA_Arayuzler | MLI-04 | Akış | RF ≥ 320 W | RF ≥ 398 W |
| MPM_LA_Arayuzler | MLI-05 | Akış | RF ≥ 285 W (flanş); yansıyan güç geri döner | RF ≥ 355 W (flanş); yansıyan güç geri döner |
| MPM_LA_Arayuzler | MLI-19 | Akış | Isı atımı ≈ 852 W (yayın) | Isı atımı ≈ 1053 W (yayın) |
| MPM_PA_Bilesenler | MPC-02 | Fiziksel Bileşen | Konvansiyonel TWT (≈ 320 W, tek tüp, TBR) | Konvansiyonel TWT (≈ 398 W, tek tüp, TBR) |
| MPM_PA_Bilesenler | MPC-02 | Teknoloji (aday, TBR) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J0-05) | Gridli, PPM odaklı helix, çok kademeli kolektör; 6–18 GHz CW tek tüp (K-J3-05) |
| ALT_Bilesenler | SC-ANT-01 | eklendi |  | PC-05/06 · AS-48461-07 quad-ridge horn, H ve V portları · Işıma (seçilen port) · 200 W CW/port; portlar arası ≥ 25 dB |
| ALT_Bilesenler | SC-ANT-02 | eklendi |  | PC-05/06 · Yüksek güçlü SPDT polarizasyon anahtarı · H veya V portunu seçme · ≥ 315 W CW; ≤ 0,5 dB; ≤ 20 ms |
| ALT_Bilesenler | SC-ANT-03 | eklendi |  | PC-05/06 · 50 Ω yük (seçilmeyen port) · Seçilmeyen portun sonlandırılması · ≥ 5 W CW |
| ALT_Bilesenler | SC-ANT-04 | eklendi |  | PC-05/06 · Anahtar sürücüsü ve komut hattı · RWR-GY polarizasyon komutunun uygulanması · ≤ 20 ms |
