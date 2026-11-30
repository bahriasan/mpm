# Arcadia modeli — MALE İHA: varyant farkları

Ortak model (OA, LA, PA, MPM, konfigürasyon ağacı) ve ortaklık matrisi: [Model_IHA.md](Model_IHA.md). Bu dosya yalnız tabana (`V0_Taban_IHA.xlsx`) göre değişenleri gösterir; `tools/model_cizim.py IHA` ile üretilir.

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

Yalnız TX anten bileşeni ve konfigürasyon parçaları tabandan farklı; geri kalan PA ortak modeldeki gibi.

```mermaid
flowchart TB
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

Yalnız TX anten bileşeni ve konfigürasyon parçaları tabandan farklı; geri kalan PA ortak modeldeki gibi.

```mermaid
flowchart TB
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

Yalnız TX anten bileşeni ve konfigürasyon parçaları tabandan farklı; geri kalan PA ortak modeldeki gibi.

```mermaid
flowchart TB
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
flowchart TB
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
flowchart TB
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
