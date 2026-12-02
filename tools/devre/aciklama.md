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
