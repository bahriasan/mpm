"""Üç gerçek anten seçeneğini tabandan üretir (hepsi AS-48461-07): V1 tek port ±45° eğik, V2 özel hibritle dairesel,
V3 hazır anahtarla H/V. 127RH1 yalnız Anten_Trade.xlsx'te bilgi sütunu (jet adayı). Anten yönleri 30/150/210/330°. Tasarım TWT'li.

Kullanım (depo kökünde):  py tools/varyantlar.py            # hepsi
                          py tools/varyantlar.py V2         # seçilen
Taban (MPM_Gereksinim_Agaci.xlsx, teorik 9 dBi anten) değiştirilmez; çıktılar Tasarimlar/ altına yazılır.
Kapsama konsepti: 4 sabit sektör (kullanıcı kararı 2026-11-29); kapsama açığı her varyantta açık karar.
"""
import math
import sys
from copy import copy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anten_model import GV, PV, model, pv  # noqa: E402
from varyant_ortak import Varyant, mpm_twt, tr, yukari  # noqa: E402

M = model()
UK = "Kullanıcı kararı (2026-11-29): gerçek anten varyantı, 4 sabit sektör"

ANT = {
    "V1": dict(
        dosya="V1_QuadRidge_EgikTekPort.xlsx",
        baslik="AS-48461-07 tek port (diğer port sonlandırılmış), ±45° eğik montaj; hazır parçalar",
        kisa="AS-48461-07", akg=2.0, ekkg=0.1, path=200, anma=250, mkg=4.7, hacim=3.1,
        mpc=dict(twt=(1.27, 0.58), lv=(0.47, 0.31), epc=(1.00, 0.69), chs=(1.05, 0.84)),
        la_pol=("Doğrusal polarizasyon (±45° eğik montaj) ve ERP zinciri",
                "LC-04 doğrusal polarizasyonla ışımalı; anten kendi ekseni etrafında ±45° döndürülerek monte edilmeli "
                "(eğik polarizasyon); ERP zincirinde ±45° eğik montajın H/V radara 3 dB polarizasyon kaybı bulunmalıdır.",
                "±45° eğik; 3 dB"),
        pa_pol=("TX anten tek port beslemesi ve montaj açısı",
                "Her TX anten tek porttan beslenmeli; kullanılmayan port ≥ 5 W CW 50 Ω yükle sonlandırılmalı; anten ±45° eğik "
                "monte edilmeli (montaj flanşı 45° adımlarla dönebilmeli); port ≥ 200 W CW taşımalıdır.",
                "Tek port; ±45° eğik; ≥ 200 W"),
        pa_ek=[],
        pa036=("Her TX anten (FR/AR/AL/FL) boresight'ı gövde eksenine göre 30°/150°/210°/330° olacak şekilde yerleşmeli; "
               "çift polarizasyonlu quad-ridge horn (L3Harris AS-48461-07 sınıfı) tek porttan kullanılmalı: 6–18 GHz bant "
               "minimumunda ana hüzme kazancı ≥ 11,5 dBi (TBR), 3 dB hüzme 6 GHz'te ≈ 25°, 18 GHz'te ≈ 10° (TBR); port ≥ 200 W CW "
               "taşımalı; VSWR ≤ 2,5:1; çapraz polarizasyon ≤ −20 dB.", "≥ 11,5 dBi; HPBW ≈ 25°→10°; tek port 200 W"),
        kk=[("K-V1-03", "Tek port güç ve konnektör",
             "AS-48461-07 port başına 200 W CW; kullanım ≈ 160 W (1,25× marj). SMA konnektörün 18 GHz'te ve 55.000 ft'te "
             "160 W CW taşıdığı üreticiden teyit edilmeli.", "(a) Üretici teyidi. (b) N/TNC konnektörlü sürüm iste.",
             "EHS-PA-036, yeni EHS-PA (tek port)"),
            ("K-V1-04", "Eğik polarizasyonun yatış duyarlılığı",
             "±45° eğik montajda H/V radara kanatlar düzken 3 dB; 30° yatışta bir polarizasyona 0,3 dB, diğerine 11,7 dB; dik "
             "eğik (∓45°) radara ≥ 20 dB.", "(a) Kabul. (b) V3 (H/V anahtar). (c) V2 (dairesel).",
             "Yeni EHS-SA/LA/PA polarizasyon zinciri")],
        param=[("Anten", "L3Harris AS-48461-07, tek port (diğer port 50 Ω yükte)", "2–18 GHz; 5–18 dBi; 60°–10°; 200 W CW/port; 2,0 kg"),
               ("Polarizasyon", "Doğrusal, ±45° eğik montaj", "H/V radara 3 dB; 30° yatışta 0,3 / 11,7 dB"),
               ("Ek parça", "Yok (port sonlandırma yükü)", "Tamamen hazır parçalarla"),
               ("Anten yönleri", "30° / 150° / 210° / 330°", "Burun/kuyruk aralığı 60°, yanlar 120°"),
               ("Not: alternatif anten", "CAES/Frontgrade 127RH1 (7–18 GHz, 5–8 dBi, E 30° / H 60°, 15 oz)",
                "Geniş hüzme ama düşük kazanç: MALE'de ≈ 745 W gerektirir; jet entegrasyonunda daha geniş hüzme için aday "
                "(Anten_Trade.xlsx bilgi sütunu)")]),
    "V2": dict(
        dosya="V2_QuadRidge_Dairesel_Hibrit.xlsx",
        baslik="AS-48461-07 iki port + özel geliştirilecek yüksek güçlü 90° hibrit, dairesel polarizasyon",
        kisa="AS-48461-07", akg=2.0, ekkg=1.1, path=250, anma=310, mkg=5.1, hacim=3.3,
        mpc=dict(twt=(1.40, 0.65), lv=(0.50, 0.33), epc=(1.10, 0.75), chs=(1.15, 0.90)),
        la_pol=("Dairesel polarizasyon ve ERP zinciri",
                "LC-04 dairesel polarizasyonla (RHCP, TBR) ışımalı; eksen oranı ana hüzmede ≤ 3 dB olmalı; ERP zincirinde "
                "doğrusal radara karşı 3 dB polarizasyon kaybı ve 0,6 dB hibrit kaybı bulunmalıdır.", "AR ≤ 3 dB; 3 + 0,6 dB"),
        pa_pol=("TX anten polarizasyonu (dairesel)",
                "Her TX anten, iki ortogonal portu 90° hibritle beslenerek dairesel polarizasyonla (RHCP, TBR) ışımalı; "
                "anten + hibrit eksen oranı boresight'ta ≤ 3 dB olmalıdır (port izleme ±1,5 dB / ±17° ile ≈ 3 dB).",
                "RHCP; AR ≤ 3 dB"),
        pa_ek=[("Yüksek güçlü 90° hibrit",
                "Her TX antenin besleme hibriti 6–18 GHz'te ≥ 250 W CW toplam (port başına ≥ 125 W) taşımalı; ekleme kaybı "
                "≤ 0,6 dB, genlik dengesizliği ≤ ±0,5 dB, faz dengesizliği ≤ ±5° olmalı; 55.000 ft'te korona/multipaction "
                "olmamalıdır.", "≥ 250 W; ≤ 0,6 dB; ±0,5 dB / ±5°", "PC-05/06 TX Anten",
                "Dairesel polarizasyon için iki portun 90° faz farkıyla beslenmesi")],
        pa036=("Her TX anten (FR/FL/AR/AL) boresight'ı gövde eksenine göre 30°/150°/210°/330° olacak şekilde yerleşmeli; çift "
               "polarizasyonlu quad-ridge horn (L3Harris AS-48461-07 sınıfı) olmalı: 6–18 GHz bant minimumunda ana hüzme "
               "kazancı ≥ 11,5 dBi (TBR), 3 dB hüzme 6 GHz'te ≈ 25°, 18 GHz'te ≈ 10° (TBR); port başına ≥ 200 W CW taşımalı; "
               "VSWR ≤ 2,5:1; çapraz polarizasyon ≤ −20 dB; portlar arası genlik izleme ±1,5 dB, faz izleme ±17°.",
               "≥ 11,5 dBi; HPBW ≈ 25°→10°; 200 W/port"),
        kk=[("K-V2-03", "Yüksek güçlü geniş bant 90° hibrit (özel geliştirme)",
             "AS-48461-07 (200 W/port) hibritsiz; hibritli sürümler (-03/-05) 10 W. Katalogdaki en yüksek 6–18 GHz hibrit Narda "
             "4096: 125 W (kasa ≤ 85 °C); gereken ≥ 250 W. SMA konnektör port başına ≈ 93 W'ı 18 GHz ve irtifada taşımalı.",
             "(a) Özel hibrit geliştirme (hava dielektrikli / dalga kılavuzu). (b) V1 veya V3'e geç.",
             "Yeni EHS-PA (hibrit), EHS-PA-036, PA_Butceler §1")],
        param=[("Anten", "L3Harris AS-48461-07, iki port", "2–18 GHz; 5–18 dBi; 60°–10°; 200 W CW/port; 2,0 kg"),
               ("Polarizasyon", "Dairesel (90° hibrit, RHCP TBR)", "Doğrusal radara 3 dB + hibrit 0,6 dB; yatıştan bağımsız"),
               ("Ek parça", "≥ 250 W 6–18 GHz 90° hibrit (özel)", "Katalogda en yüksek 125 W (Narda 4096)"),
               ("Anten yönleri", "30° / 150° / 210° / 330°", "Burun/kuyruk aralığı 60°, yanlar 120°")]),
    "V3": dict(
        dosya="V3_QuadRidge_HV_Anahtar.xlsx",
        baslik="AS-48461-07 iki port + hazır yüksek güçlü SPDT anahtar, polarizasyon (H/V) tehdide göre seçilir",
        kisa="AS-48461-07", akg=2.0, ekkg=0.8, path=160, anma=200, mkg=4.2, hacim=2.8,
        mpc=dict(twt=(1.05, 0.50), lv=(0.42, 0.29), epc=(0.85, 0.58), chs=(0.92, 0.76)),
        la_pol=("Seçilebilir doğrusal polarizasyon (H/V) ve ERP zinciri",
                "LC-04 doğrusal polarizasyonla ışımalı; her tehdit için polarizasyon (H veya V) görev verisine göre seçilmeli; "
                "ERP zincirinde 30° yatış için 1,25 dB polarizasyon kaybı ve 0,5 dB polarizasyon anahtarı kaybı bulunmalıdır.",
                "H/V seçilebilir; 1,25 + 0,5 dB"),
        pa_pol=("TX anten polarizasyon anahtarı",
                "Her TX antenin H ve V portları arasında seçim yapan SPDT anahtar 6–18 GHz'te ≥ 160 W CW taşımalı; ekleme "
                "kaybı ≤ 0,5 dB, izolasyon ≥ 40 dB, anahtarlama süresi ≤ 20 ms (TBR) olmalı; seçilmeyen port 50 Ω yüke "
                "sonlanmalıdır.", "≥ 160 W; ≤ 0,5 dB; ≤ 20 ms"),
        pa_ek=[("RWR-GY polarizasyon seçimi",
                "RWR-GY, görev verisindeki tehdit polarizasyonuna göre her yayın öncesinde polarizasyon anahtarını komut etmeli; "
                "farklı polarizasyonlu tehditler arasında zaman paylaşımında anahtar süresini (≤ 20 ms) hesaba katmalıdır.",
                "≤ 20 ms", "PC-01 RWR LRU", "Polarizasyonun tehdide göre seçilmesi")],
        pa036=("Her TX anten (FR/FL/AR/AL) boresight'ı gövde eksenine göre 30°/150°/210°/330° olacak şekilde yerleşmeli; çift "
               "polarizasyonlu quad-ridge horn (L3Harris AS-48461-07 sınıfı) H ve V portlarıyla kullanılmalı: 6–18 GHz bant "
               "minimumunda ana hüzme kazancı ≥ 11,5 dBi (TBR), 3 dB hüzme 6 GHz'te ≈ 25°, 18 GHz'te ≈ 10° (TBR); port başına "
               "≥ 200 W CW taşımalı; VSWR ≤ 2,5:1; çapraz polarizasyon ≤ −20 dB; portlar arası izolasyon ≥ 25 dB.",
               "≥ 11,5 dBi; HPBW ≈ 25°→10°; 200 W/port"),
        notlar=[("EHS-SA-004", "Farklı polarizasyonlu eş zamanlı tehditler arasında geçiş polarizasyon anahtarıyla ms düzeyinde; "
                               "µs zaman paylaşımı yalnız aynı polarizasyonlu tehditlerde.", "K-V3-04")],
        kk=[("K-V3-03", "Yüksek güçlü 6–18 GHz SPDT anahtar",
             "Kullanım 120 W. Hazır ürünler: RLC Electronics SPDT 18 GHz'te 125 W (sınırda; sıcaklık, irtifa ve VSWR koşulları "
             "teyit edilmeli), CPI Beverly 8–18 GHz 150 W CW (6–8 GHz yok). Narda özel yüksek güçlü anahtarlar ≤ 50 W CW.",
             "(a) RLC ürününün koşullarını teyit et. (b) 6–18 GHz ≥ 160 W sürüm iste. (c) Anahtarı SP4T öncesine al (2 × SP4T).",
             "Yeni EHS-PA (anahtar), EHS-PA-036"),
            ("K-V3-04", "Eş zamanlı farklı polarizasyonlu tehditler",
             "Elektromekanik anahtar ms düzeyinde; EHS-SA-004 (≥ 4 eş zamanlı tehdit) farklı polarizasyonlu tehditlerde µs "
             "zaman paylaşımıyla sağlanamaz.", "(a) Kabul: tehdit önceliğine göre seçim. (b) PIN anahtar (yüksek güçte uygun "
             "değil). (c) V2 (dairesel).", "EHS-SA-004, yeni EHS-PA (RWR-GY)")],
        param=[("Anten", "L3Harris AS-48461-07, H ve V portları", "2–18 GHz; 5–18 dBi; 60°–10°; 200 W CW/port; 2,0 kg"),
               ("Polarizasyon", "H veya V, tehdide göre anahtarla", "Eşleşik + 30° yatış 1,25 dB; anahtar 0,5 dB"),
               ("Ek parça", "4 × yüksek güçlü SPDT (hazır, sınırda)", "RLC 125 W @ 18 GHz; CPI 150 W 8–18 GHz"),
               ("Anten yönleri", "30° / 150° / 210° / 330°", "Burun/kuyruk aralığı 60°, yanlar 120°")]),
}


KONI = 9  # pod: ön/arka koni yarı açısı (°), 18 GHz'te ≥ 23 dBW sınırı ≈ ±9,8° → ±9° (TBR)
UKP = ("Kullanıcı kararı (2026-11-29): pod varyantı; asıl görev karıştırma, RWR ikincil; algılama ve karıştırma yalnız "
       "ön ve arka; ön ve arkada 1'er TX anten")
ANT["P"] = dict(
    dosya="P_Pod_OnArka.xlsx", pod=True, n_ant=2,
    baslik="Pod: burun ve kuyrukta 1'er AS-48461-07 (tek port, ±45° eğik), SPDT, 270 VDC pylon beslemesi, ram hava + fan soğutma",
    konsept=f"ön/arka koni (±{KONI}°, TBR), yan sektörlerde karıştırma yok",
    ozet_ek="Pod tek LRU (iç LRM'ler). Kapsama K-P-01, kütle/sürüklenme K-P-02, soğutma K-P-03, pylon gücü K-P-04, "
            "radom/yerleşim K-P-05.",
    kisa="AS-48461-07", akg=2.0, ekkg=0.05, path=170, anma=210, mkg=4.3, hacim=2.9,
    mpc=dict(twt=(1.10, 0.51), lv=(0.43, 0.30), epc=(0.87, 0.60), chs=(0.93, 0.77)),
    la_pol=ANT["V1"]["la_pol"], pa_pol=ANT["V1"]["pa_pol"], pa_ek=[],
    pa036=(f"Ön ve arka TX antenleri pod burun ve kuyruk radomlarına, boresight azimutta 0° ve 180°, elevasyonda −5° (TBR; "
           f"görev geometrisine göre montajda ayarlanabilir) olacak şekilde yerleşmeli; çift polarizasyonlu quad-ridge horn "
           f"(L3Harris AS-48461-07 sınıfı) tek porttan, ±45° eğik kullanılmalı: 6–18 GHz bant minimumunda ana hüzme kazancı "
           f"≥ 11,5 dBi (TBR), 3 dB hüzme 6 GHz'te ≈ 25°, 18 GHz'te ≈ 10° (TBR); port ≥ 200 W CW taşımalı; VSWR ≤ 2,5:1; "
           f"çapraz polarizasyon ≤ −20 dB.", "≥ 11,5 dBi; 0°/180°, −5° (TBR); tek port 200 W"),
    notlar=[("EHS-SA-004", "Pod: eş zamanlı tehditler ön ve arka koniler arasında SPDT ile µs düzeyinde zaman paylaşımıyla "
                           "karıştırılır; koni dışındaki tehditler karıştırılamaz.", "K-P-01")],
    kapsama_par=("Kapsama (≥ 23 dBW)", f"ön/arka koni ±{KONI}° (6 GHz'te ≈ ±15°)", "yan sektörler kapsanmaz (kullanıcı kararı)"),
    kk=[("K-P-01", "Pod kapsaması: yalnız ön ve arka koni",
         f"≥ 23 dBW yalnız boresight ±{KONI}° (18 GHz'te ≈ ±9,8°, 6 GHz'te ≈ ±15,8°) koniler içinde; yan sektörlerde (azimutun "
         f"≈ %90'ı) karıştırma yok. RWR yalnız ön/arka ±60° (TBR) sektörlerde algılar, yön sektör düzeyinde (ön/arka). Kullanıcı "
         f"kararı: jamming öncelikli, RWR ikincil.",
         "(a) Kabul: rota/eskort geometrisi tehdidi ön/arka koniye alır. (b) Pod yanlarına 2 anten ekle (SP4T'ye dön). "
         "(c) Ön/arka anteni mekanik yönlendir (±45° gimbal).",
         "EHS-SA-003, EHS-SA-031, EHS-SA-072, EHS-LA-003, EHS-LA-030, EHS-LA-072, EHS-PA-045, EHS-PA-119, EHS-PA-120"),
        ("K-P-02", "Pod kütle, sürüklenme ve askı limitleri",
         "Pod kütlesi ≈ 34,9 kg > 30 kg (EHS-SA-023, TBR; ≈ 4,9 kg aşım). Aşımın kaynağı pod'a özgü yapı/radom/soğutma "
         "≈ 11 kg ve güç modülü 3,5 kg (dağıtıkta platform sağlıyor). Platform belli değil: pylon taşıma kapasitesi, "
         "sürüklenme (menzil/havada kalma kaybı) ve flutter platformla teyit edilmeli (kullanıcı kararı 2026-11-29: limit "
         "tüm varyantlarda 30 kg, aşım açık karar).",
         "(a) Platform pylon verisiyle limiti yeniden müzakere et. (b) Yapıyı kompozitle hafiflet. (c) RWR'yi platformda "
         "bırak. (d) Güç modülünü platform 28 VDC beslemesiyle kaldır (K-P-04).",
         "EHS-SA-023, yeni EHS-SA (harici yük), PA_Butceler §4"),
        ("K-P-03", "Pod soğutması (ram hava + fan)",
         "Işımada pod ısısı ≈ 700 W (MPM ≈ 420 W dahil). MALE düşük hızında (≈ 70–120 kt) ram hava sınırlı; yerde ve "
         "taksi sırasında yalnız fan. Sıcak gün yer koşulunda ışıma süresi sınırlanabilir.",
         "(a) Fan + ram hava, yerde ışıma yasağı. (b) Sıvı soğutma döngüsü + pod yüzey ısı değiştiricisi. "
         "(c) Faz değiştiren malzeme ile ışıma süresi tamponu.", "EHS-SA-026, EHS-LA-026, EHS-PA-021, EHS-PA-040"),
        ("K-P-04", "Pylon güç barası",
         "Pod ışımada ≈ 870 W çeker. MIL-STD-1760 askı noktası tipik olarak 270 VDC / 115 VAC / 28 VDC sağlar; 28 VDC'de "
         "≈ 31 A pylon konnektörü ve kablosu için ağır. MALE platformlarında 270 VDC her zaman yok.",
         "(a) 270 VDC (tercih). (b) 115 VAC 400 Hz 3 faz + pod içi AC/DC. (c) Ayrı 28 VDC kablo demeti (≈ 31 A).",
         "EHS-SA-021, EHS-SA-022, EHS-LA-022, EHS-PA-038"),
        ("K-P-05", "Radom ve anten yerleşimi",
         "AS-48461-07 burun/kuyruk radomuna sığmalı; radom kaybı 18 GHz'te ≤ 0,5 dB (TBR) bütçede yok, 1 dB tasarım marjından "
         "karşılanıyor. Pylon, kanat ve pervane gölgelemesi (özellikle arka koni) ve ön/arka TX–RX izolasyonu (≥ 85 dB) pod "
         "içinde sağlanmalı.", "(a) Radom kaybını ölç, marjdan düş. (b) Radom kaybı > 0,5 dB ise MPM gücünü artır.",
         "EHS-PA-036, EHS-SA-060, EHS-PA-108, PA_Butceler §1")],
    param=[("Mimari", "Pod: tek LRU (aracı seviyesinde), içinde LRM'ler", "RWR, Jammer, MPM, SPDT, güç modülü, soğutma"),
           ("Anten", "L3Harris AS-48461-07, tek port (diğer port 50 Ω yükte), ±45° eğik", "2–18 GHz; 5–18 dBi; 60°–10°; 200 W CW/port; 2,0 kg"),
           ("Anten yönleri", "0° (burun radomu) ve 180° (kuyruk radomu)", "Elevasyonda −5° depresyon (TBR)"),
           ("RF yolu", "SPDT + kısa kablo", "≈ 0,8 dB (dağıtıkta SP4T + uzun kablo 1,5 dB)"),
           ("RWR", "2 anten (ön/arka), sektör düzeyinde yön", "İkincil görev (kullanıcı kararı)"),
           ("Besleme / soğutma", "270 VDC pylon (TBR) → 28 VDC iç bara (%92); ram hava + fan", "MPM 28 VDC olarak kalır")])


def _yerlesim_4(v):
    v.set("EHS-SA-003", deger="Az 360° (4 anten: 30/150/210/330°), El ±30°",
          metin="EH sistemi, gövde eksenine göre 30°, 150°, 210° ve 330° yönlerine bakan dört TX anten (FR, AR, AL, FL) ile "
                "azimutta 360° ve elevasyonda ±30° içinde ışıma yapabilmelidir; komşu antenler arası açı burun ve kuyrukta 60°, "
                "yanlarda 120°'dir.")
    v.note("EHS-SA-003", "Kullanıcı kararı 2026-11-29: ±45°/±135° yerine 30/150/210/330° (ön/arka ağırlıklı).")
    v.set("EHS-LA-003", deger="Az 360° (30/150/210/330°), El ±30°",
          metin="RF Dağıtım ve Işıma (LC-04), RF'yi dört TX antenden (FR 30°, AR 150°, AL 210°, FL 330°) seçilen birine "
                "yönlendirmeli; Az 360°, El ±30° kapsama sağlamalıdır.")
    v.set("EHS-SA-031", metin="EH sistemi, çalışma bandının tamamında, azimut düzleminde komşu antenler arasındaki sektör "
                              "sınırlarına kadar (burun/kuyruk: boresight ±30°, yanlar: boresight ±60°) ve elevasyon düzleminde "
                              "±30°'ye kadar en az 23 dBW ERP sağlamalıdır.")
    b_ = "PA_Butceler"
    v.hucre(b_, "G15", f"{v.etiket}: yönler 30/150/210/330° (burun/kuyruk aralığı 60°, yanlar 120°)")
    v.hucre(b_, "A20", "Yan sektör sınırında (boresight ±60°) ERP")
    v.hucre(b_, "B20", "=B5+B6-MIN(12*(60/B16)^2,30)-B7-B8-B13")


def _kapsama_4(v, m, cov, K1, pdbw, L):
    for rid in ("EHS-SA-003", "EHS-LA-003"):
        v.note(rid, f"Gerçek antenin hüzmesi dar (Az HPBW {tr(m['azmin'], 0)}–{tr(m['azmax'], 0)}°): 4 sabit sektörle azimutun "
                    f"yalnız ≈ {cov}'i 23 dBW alıyor; El ±30° sağlanmıyor.", acik=K1)
    for rid in ("EHS-SA-031", "EHS-LA-030"):
        v.note(rid, f"En kötü kadran sınırı ERP ≈ {tr(m['quadmin'])} dBW, El ±30° ≈ {tr(m['elmin_erp'])} dBW (gereksinim 23 dBW).",
               acik=K1)
    edge = 23 - (pdbw - L)
    v.set("EHS-PA-045", metin=f"Her TX anten, 6–18 GHz bant minimumunda, azimutta sektör sınırında (yanlar: boresight "
                              f"±60°, burun/kuyruk: ±30°) ve elevasyonda ±30° noktalarında ≥ {tr(edge)} dBi kazanç "
                              f"sağlamalıdır.", deger=f"≥ {tr(edge)} dBi")
    v.note("EHS-PA-045", f"Gerekli: 23 − ({tr(pdbw, 2)} dBW − {tr(L, 2)} dB) ≈ {tr(edge, 2)} dBi. Seçilen antenin kenar kazancı "
                         f"bunun çok altında (dar hüzme).", acik=K1)


# ======================================================================== ortak: gerçek anten (EHS seviyesi + bütçeler)
def gercek_anten(v, kod, A, m, P, dclim, mlim, heat, lin):
    pol, ext = PV["pol"][kod], PV["extra"][kod]
    L = m["L"]
    pdbw = 10 * math.log10(P)
    cov = f"%{100 * m['covin_min']:.0f}–{100 * m['covin_max']:.0f}"
    K1, K2 = f"K-{kod}-01", f"K-{kod}-02"
    # 1) polarizasyon zinciri (taban tasarımda yoktu)
    sa = v.add("EHS-SA", "Polarizasyon uyumsuzluğu",
               "EH sistemi, EHS-SA-002 ve EHS-SA-031'deki ERP değerlerini doğrusal polarizasyonlu tehdit radarına karşı, "
               "platformun ±30° yatış zarfında oluşan polarizasyon uyumsuzluk kaybı dahil sağlamalıdır.",
               "Gerçek antenle polarizasyon kaybı ERP zincirine girer; taban tasarımda (teorik anten) yok sayılmıştı.",
               "OC-01, OA-04", "EH sistemi", "A", "Pol. kaybı dahil; yatış ±30°", notu=UK)
    la = v.add("EHS-LA", A["la_pol"][0], A["la_pol"][1], "Polarizasyon gereksiniminin LC-04'e dağıtımı", sa, "LC-04", "A+T",
               A["la_pol"][2])
    v.add("EHS-PA", A["pa_pol"][0], A["pa_pol"][1], "LC-04 polarizasyonunun TX antene tahsisi", la, "PC-05/06 TX Anten",
          "T", A["pa_pol"][2])
    for b, mt, dg, tah, ger in A["pa_ek"]:
        v.add("EHS-PA", b, mt, ger, la, tah, "T", dg)
    for rid, mt, ac in A.get("notlar", []):
        v.note(rid, mt, acik=ac)
    # 2) anten
    v.set("EHS-PA-036", metin=A["pa036"][0], deger=A["pa036"][1])
    v.note("EHS-PA-036", f"Teorik 9 dBi / 90° × 45° anten yerine {A['kisa']}; frekans taraması Anten_Trade.xlsx.")
    n = A.get("n_ant", 4)
    pod = A.get("pod", False)
    atah = A["akg"] + A["ekkg"] / n
    v.set("EHS-PA-037", metin=f"Her TX anten ({n} adet), besleme elemanları dahil ≤ {tr(atah, 2)} kg olmalı ve MTBF ≥ 50.000 saat "
                              f"olmalıdır.", deger=f"{n} × {tr(atah, 2)} kg; 50.000 h")
    v.note("EHS-PA-098", f"{A['kisa']} tabandaki antenden büyük ve ağır; yerleşim ve kuplaj yeniden değerlendirilmeli.")
    # 2b) anten yönleri 30/150/210/330° (kullanıcı kararı 2026-11-29)
    if not pod:
        _yerlesim_4(v)
    # 3) ERP ve kapsama
    v.note("EHS-SA-002", f"Ana hüzmede ERP {tr(m['erpmin'], 2)} dBW (bant içi en düşük kazanç {tr(m['gmin'])} dBi, {P} W, "
                         f"polarizasyon + ek kayıp {tr(pol + ext, 2)} dB dahil).")
    if not pod:
        _kapsama_4(v, m, cov, K1, pdbw, L)
    # 4) MPM tahsisleri ve RF yolu
    v.set("EHS-PA-002", metin=f"MPM, tüm bant ve sıcaklık aralığında çıkış flanşında ≥ {P} W doymuş güç sağlamalı; bant içi "
                              f"değişim ≤ 3 dB p-p olmalıdır.", deger=f"≥ {P} W")
    v.note("EHS-PA-002", f"PA_Butceler §1: en düşük kazanç {tr(m['gmin'])} dBi, toplam kayıp {tr(L, 2)} dB → gereken "
                         f"{tr(m['preq'])} W, seçilen {P} W (5 W'a yuvarlandı).")
    v.rep("EHS-PA-013", f"≤ {B['dclim']} W", f"≤ {dclim} W", alan=("metin",))
    v.set("EHS-PA-013", deger=f"≤ {dclim} / ≤ 120 W")
    v.rep("EHS-PA-018", "≤ 4,5 kg", f"≤ {tr(mlim)} kg")
    v.rep("EHS-PA-021", f"≈ {B['heat']} W", f"≈ {heat} W")
    v.rep("EHS-PA-033", "≥ 200 W", f"≥ {A['path']} W")
    v.rep("EHS-PA-106", "≥ 56 dB", f"≥ {tr(lin)} dB")
    v.note("EHS-PA-106", "Lineer üst sınır çıkış gücüyle ölçeklendi: 56 dB + 10·log(P/150).")
    # 5) sistem bütçeleri
    sysdc = (pv("dcoth", kod) + dclim) / pv("conv", kod)
    sysm = pv("moth", kod) + mlim + n * atah
    mlim_sys = A.get("mlim_sys", GV["mlim"])
    if sysdc > GV["dclim"]:
        v.note("EHS-SA-022", f"Yayın toplamı ≈ {sysdc:.0f} W > {GV['dclim']} W (MPM {dclim} W).", acik=K2)
    else:
        v.note("EHS-SA-022", f"Yayın toplamı ≈ {sysdc:.0f} W (MPM {dclim} W).")
    if sysm > mlim_sys:
        v.note("EHS-SA-023", f"Sistem kütlesi ≈ {tr(sysm)} kg > {mlim_sys} kg (TX antenleri {n} × {tr(atah, 2)} kg, MPM "
                             f"{tr(mlim)} kg).", acik=K2)
    # 6) bütçe sayfaları
    b = "PA_Butceler"
    v.hucre(b, "B4", P, True)
    v.hucre(b, "B6", round(m["gmin"], 1), True)
    v.hucre(b, "G6", f"{v.etiket}: {A['kisa']} bant içi en düşük kazanç ({m['fmin']} GHz); frekans taraması Anten_Trade.xlsx")
    v.satir_kopyala_stil(b, 8, 13, 7)
    v.hucre(b, "A13", "Polarizasyon kaybı + ek kayıp (hibrit / adaptör)")
    v.hucre(b, "B13", round(pol + ext, 2), True)
    v.hucre(b, "C13", "dB")
    v.hucre(b, "G13", f"{v.etiket}: polarizasyon {tr(pol, 2)} dB + ek {tr(ext)} dB")
    v.hucre(b, "B9", "=B5+B6-B7-B8-B13")
    v.hucre(b, "B16", round(m["hp_az_gmin"], 1), True)
    v.hucre(b, "B17", round(m["hp_el_gmin"], 1), True)
    v.hucre(b, "G16", f"{v.etiket}: en düşük kazançlı frekansta; 18 GHz'te ≈ {tr(m['azmin'], 0)}°")
    v.hucre(b, "G17", f"{v.etiket}: en düşük kazançlı frekansta; 18 GHz'te ≈ {tr(m['elmin'], 0)}°")
    v.hucre(b, "B21", "=B5+B6-MIN(12*(30/B17)^2,30)-B7-B8-B13")
    v.hucre(b, "G20", f"{v.etiket}: gerçek kazanç (B6) ile; yan lob bölgesi 30 dB ile sınırlı")
    v.hucre(b, "B26", dclim, True)
    v.hucre(b, "G26", f"{v.etiket}: EHS-PA-013 ({dclim} W, kalibre model)")
    v.hucre(b, "C37", mlim, True)
    v.hucre(b, "C39", round(atah, 3), True)
    v.hucre(b, "G39", f"{v.etiket}: anten {tr(A['akg'])} kg + besleme/adaptör payı {tr(A['ekkg'] / n, 3)} kg")
    g = "Guc_Butcesi"
    v.hucre(g, "B4", round(m["gmin"], 1), True)
    v.hucre(g, "D4", f"{v.etiket}: {A['kisa']} bant içi en düşük kazanç")
    v.hucre(g, "B7", P, True)
    v.hucre(g, "B12", dclim, True)
    v.hucre(g, "D12", f"{v.etiket}: MPM-SA-028 ({dclim} W, kalibre model)")
    v.satir_kopyala_stil(g, 6, 26, 4)
    v.hucre(g, "A26", "Polarizasyon + ek kayıp — girdi")
    v.hucre(g, "B26", round(pol + ext, 2), True)
    v.hucre(g, "C26", "dB")
    v.hucre(g, "D26", f"{v.etiket}: polarizasyon {tr(pol, 2)} dB + ek {tr(ext)} dB")
    v.hucre(g, "B15", "=B3-B4+B5+B6+B26")
    v.hucre("MPM_LA_Butceler", "B4", P, True)
    # 7) açık kararlar
    if not pod:
      v.kk(K1, f"Kapsama ({kod}, 4 sabit sektör)",
         f"{A['kisa']} hüzmesi dar (Az {tr(m['azmin'], 0)}–{tr(m['azmax'], 0)}°, El en dar {tr(m['elmin'], 0)}°). 4 sabit "
         f"sektörle azimutun ≈ {cov}'i ≥ 23 dBW; El ±30° yok. 18 GHz'te sabit antenle tam kapsama {m['nfix']} anten ister.",
         "(a) Mekanik yönlendirme (gimbal). (b) Çok hüzmeli dizi (Rotman lens). (c) Geniş hüzmeli özel anten. "
         "(d) EHS-SA-003/031'i gevşet.", "EHS-SA-003, EHS-SA-031, EHS-LA-003, EHS-LA-030, EHS-PA-045")
    if (sysm > mlim_sys or sysdc > GV["dclim"]) and not pod:
        sys_txt = f"Sistem kütlesi ≈ {tr(sysm)} kg (≤ {mlim_sys} kg)"
        if sysdc > GV["dclim"]:
            sys_txt += f"; yayın DC ≈ {sysdc:.0f} W (≤ {GV['dclim']} W)"
        v.kk(K2, f"Sistem bütçeleri ({kod})", sys_txt + ".",
             "(a) Antenin hafif özel sürümü. (b) Limitleri platformla yeniden müzakere et. (c) Kapsama konseptiyle birlikte çöz.",
             "EHS-SA-022, EHS-SA-023, PA_Butceler §3–4")
    for kod2, konu, ac, sec, etk in A["kk"]:
        v.kk(kod2, konu, ac, sec, etk)
    v.rehber(f"{v.etiket} (2026-11-29): {A['baslik']}. Taban: teorik 9 dBi anten. Değişiklik günlüğü 'Varyant' sayfasında.")


# ======================================================================== kalibre modelle gereksinim değerleri
def bdeg(P):
    """P (flanşta, W) için kalibre MPM modelinin gereksinim değerleri (taban ve varyantlar aynı kuralla)."""
    t = mpm_twt(P, etwt=GV["etwt"], eepc=GV["eepc"])
    dclim = yukari(t["dc"] + 1, 5)
    return dict(t=t, dclim=dclim, eff=math.floor(P / dclim * 100), heat=round(t["heat_tot"]), avg=round(0.8 * t["heat_tot"]),
                twh=round(t["twt_heat"]), twc=math.ceil(t["twt_heat"]), epc=tr(t["epc_loss"]),
                epcth=tr(t["epc_loss"] + 8 / 0.88 - 8), inr=yukari(2 * dclim / 28, 1), inom=tr(dclim / 28),
                rmax=math.floor(5 / (dclim / 28) ** 2 * 1000), ptr=int(t["pt"] + 0.5),
                rth=rth_str(math.floor(26 / t["twt_heat"] * 200) / 200))


def rth_str(x):
    return f"{x:.3f}".rstrip("0").replace(".", ",")


B = bdeg(150)  # taban (150 W) — taban çalışma kitabı bu değerlerle kalibre edildi (2026-11-29)


# ======================================================================== V1 / V2: TWT gücünü ölçekle
def twt_olcekle(v, kod, A, P):
    t = mpm_twt(P, etwt=GV["etwt"], eepc=GV["eepc"])
    dclim = yukari(t["dc"] + 1, 5)
    eff = math.floor(P / dclim * 100)
    heat = round(t["heat_tot"])
    avg = round(0.8 * t["heat_tot"])
    ptr = int(t["pt"] + 0.5)
    out = 46 + 10 * math.log10(P / 150)
    lin = out + 10
    inr = yukari(2 * dclim / 28, 1)
    r = t["pt"] / (150 * 10 ** 0.05)
    vk, ik = 6 * r ** 0.4, 250 * r ** 0.6
    hel = 0.03 * ik
    epc_th = t["epc_loss"] + 8 / 0.88 - 8
    mlim, vlim = A["mkg"], A["hacim"]
    o = dict(dclim=dclim, heat=heat, lin=lin, mlim=mlim)
    v.rep("MPM-SA-002", "en az 150 W CW", f"en az {P} W CW")
    v.set("MPM-SA-002", deger=f"≥{P} W")
    v.note("MPM-SA-002", f"Gerçek anten ({A['kisa']}) ile gereken çıkış {P} W (EHS-PA-002).")
    v.rep("MPM-SA-028", f"≤{B['dclim']} W", f"≤{dclim} W", alan=("metin",))
    v.set("MPM-SA-028", deger=f"{dclim}/120/80 W")
    if eff != B["eff"]:
        v.rep("MPM-SA-030", f"≥%{B['eff']}", f"≥%{eff}", alan=("metin",))
        v.set("MPM-SA-030", deger=f"≥{eff} %")
        v.rep("MPM-LA-030", f"%{B['eff']}", f"%{eff}")
    v.note("MPM-SA-030", f"Hesap verim ≈ %{100 * P / t['dc']:.1f} (sabit yükler düşük güçte oransal olarak büyür).")
    v.note("MPM-SA-028", f"Kalibre DC modeli (TWT %{round(GV['etwt'] * 100)}) ile hesap ≈ {tr(t['dc'], 0)} W.")
    v.rep("MPM-SA-037", "≤4,5 kg", f"≤{tr(mlim)} kg")
    v.rep("MPM-SA-038", "≤3,0 L", f"≤{tr(vlim)} L")
    v.rep("MPM-SA-073", "≥ 56 dB", f"≥ {tr(lin)} dB")
    v.rep("MPM-SA-077", "≥ 46 dBm", f"≥ {tr(out)} dBm")
    v.rep("MPM-SA-077", "(≈ 40 W, TBR)", f"(≈ {tr(10 ** (out / 10) / 1000, 0)} W, TBR)")
    v.rep("MPM-SA-087", f"≤ {B['inr']} A", f"≤ {inr} A")
    v.rep("MPM-LA-002", "≥ 168 W", f"≥ {ptr} W")
    v.rep("MPM-LA-003", "≥ 200 W", f"≥ {A['path']} W")
    v.rep("MPM-LA-030", f"{B['dclim']}/120/80 W", f"{dclim}/120/80 W")
    v.rep("MPM-LA-038", "≤ 4,5 kg", f"≤ {tr(mlim)} kg")
    v.rep("MPM-LA-039", "≤ 3,0 L", f"≤ {tr(vlim)} L")
    v.rep("MPM-LA-043", f"≈ {B['heat']} W", f"≈ {heat} W")
    v.rep("MPM-LA-043", f"≈ {B['avg']} W", f"≈ {avg} W")
    v.rep("MPM-LA-044", "≥ 200 W CW", f"≥ {A['path']} W CW")
    nf = 11.5 - (lin - 56)
    v.note("MPM-LA-066", f"Lineer kazanç {tr(lin)} dB ile −47 dBm/MHz bant içi gürültü için zincir NF ≤ {tr(nf)} dB gerekir.")
    v.rep("MPM-LA-072", "≥ 56 dB", f"≥ {tr(lin)} dB")
    v.rep("MPM-LA-072", "≥ 46 dBm", f"≥ {tr(out)} dBm")
    v.rep("MPM-PA-002", "≥ 168 W", f"≥ {ptr} W")
    v.rep("MPM-PA-003", "≥ 200 W CW", f"≥ {A['path']} W CW")
    v.rep("MPM-PA-004", "≥ 200 W CW", f"≥ {A['path']} W CW")
    v.rep("MPM-PA-016", "MPC-02 168 W'ta", f"MPC-02 {ptr} W'ta")
    v.rep("MPM-PA-032", f"≤ {B['dclim']} W", f"≤ {dclim} W")
    v.rep("MPM-PA-040", "(toplam ≤ 4,5 kg)", f"(toplam ≤ {tr(mlim)} kg)")
    v.rep("MPM-PA-041", "(toplam ≤ 3,0 L)", f"(toplam ≤ {tr(vlim)} L)")
    v.rep("MPM-PA-045", f"≈ {B['heat']} W", f"≈ {heat} W")
    v.rep("MPM-PA-045", f"MPC-02 ≈ {B['twh']} W", f"MPC-02 ≈ {round(t['twt_heat'])} W")
    v.rep("MPM-PA-072", "≥ 56 dB", f"≥ {tr(lin)} dB")
    v.rep("MPM-PA-072", "≥ 46,5 dBm", f"≥ {tr(out + 0.5)} dBm")
    v.rep("ALT-TWT-001", "≥ 168 W", f"≥ {ptr} W")
    v.rep("ALT-TWT-007", "168 W'ta", f"{ptr} W'ta")
    v.rep("ALT-TWT-010", "≥ 168 W", f"≥ {ptr} W")
    v.rep("ALT-TWT-011", "7,5 mA", f"{tr(hel)} mA")
    v.rep("ALT-TWT-014", f"≤ {B['twc']} W", f"≤ {math.ceil(t['twt_heat'])} W")
    v.rep("ALT-TWT-016", "1,20 kg", f"{tr(A['mpc']['twt'][0], 2)} kg")
    v.rep("ALT-TWT-016", "0,55 L", f"{tr(A['mpc']['twt'][1], 2)} L")
    v.rep("ALT-TWT-029", "≥ 46,5 dBm", f"≥ {tr(out + 0.5)} dBm")
    v.rep("ALT-EPC-001", "(−6,0 kV)", f"(−{tr(vk)} kV)")
    v.rep("ALT-EPC-004", f"≤ {B['epc']} W", f"≤ {tr(t['epc_loss'])} W")
    v.rep("ALT-EPC-005", "≥ 9 kV", f"≥ {tr(1.5 * vk)} kV", alan=("deger",))
    v.rep("ALT-EPC-014", "0,95 kg", f"{tr(A['mpc']['epc'][0], 2)} kg")
    v.rep("ALT-EPC-014", "0,65 L", f"{tr(A['mpc']['epc'][1], 2)} L")
    v.rep("ALT-EPC-015", f"≤ {B['epcth']} W", f"≤ {tr(epc_th)} W")
    v.rep("ALT-OUT-001", "≥ 200 W CW", f"≥ {A['path']} W CW")
    v.rep("ALT-OUT-002", "≥ 200 W CW", f"≥ {A['path']} W CW")
    v.rep("ALT-OUT-004", "200 W", f"{A['path']} W")
    v.rep("ALT-OUT-005", "≤ 18,3 W", f"≤ {tr(t['out_heat'])} W")
    v.rep("ALT-OUT-011", "≥ 250 W", f"≥ {A['anma']} W")
    v.rep("ALT-OUT-011", "(168 W kullanım)", f"({ptr} W kullanım)")
    v.rep("ALT-OUT-016", "≥ 250 W", f"≥ {A['anma']} W")
    v.rep("ALT-LV-002", f"{B['inr']} A", f"{inr} A")
    v.rep("ALT-LV-002", f"{B['dclim']} W", f"{dclim} W")
    v.rep("ALT-LV-021", f"≤ {B['inr']} A", f"≤ {inr} A")
    v.rep("ALT-LV-008", "0,45 kg", f"{tr(A['mpc']['lv'][0], 2)} kg")
    v.rep("ALT-LV-008", "0,30 L", f"{tr(A['mpc']['lv'][1], 2)} L")
    v.rep("MPM-LA-082", f"≤ {B['inr']} A", f"≤ {inr} A")
    v.rep("MPM-PA-082", f"≤ {B['inr']} A", f"≤ {inr} A")
    inom = dclim / 28
    rmax = math.floor(5 / inom ** 2 * 1000)
    v.rep("ALT-LV-005", f"{B['dclim']} W yayın akımında (≈ {B['inom']} A)", f"{dclim} W yayın akımında (≈ {tr(inom)} A)",
          alan=("metin",))
    v.rep("ALT-LV-005", f"≤ {B['rmax']} mΩ", f"≤ {rmax} mΩ")
    v.rep("ALT-CHS-001", f"≈ {B['heat']} W", f"≈ {heat} W")
    v.rep("ALT-CHS-009", "1,00 kg", f"{tr(A['mpc']['chs'][0], 2)} kg")
    v.rep("ALT-CHS-009", "0,80 L", f"{tr(A['mpc']['chs'][1], 2)} L")
    if t["pt"] > 250:
        v.note("MPM-PA-002", f"≈ {ptr} W: mini-TWT sınıfının (≈ ≤ 250 W) üstünde; konvansiyonel TWT ve ayrı EPC gerekir.",
               acik=f"K-{kod}-04")
        v.note("MPM-PA-007", f"TWT doyum sürüşü ≈ {tr(10 * math.log10(t['pt'] * 1000) - 40)} dBm: SSPA çıkışı yeniden "
                             "boyutlandırılmalı.")
    d = bdeg(P)
    for rid in ("MPM-PA-045", "ALT-TWT-014", "ALT-CHS-001"):
        v.rep(rid, f"≤ {B['rth']} °C/W", f"≤ {d['rth']} °C/W")
    v.sayfa_rep("MPM_Aktorler", f"≤{B['dclim']} W TX", f"≤{dclim} W TX")
    v.sayfa_rep("MPM_LA_Arayuzler", f"≈ {B['heat']} W (yayın)", f"≈ {heat} W (yayın)")
    pb = "MPM_PA_Butceler"
    for ref, val in (("B5", A["mpc"]["twt"][0]), ("C5", A["mpc"]["twt"][1]), ("B7", A["mpc"]["lv"][0]),
                     ("C7", A["mpc"]["lv"][1]), ("B8", A["mpc"]["epc"][0]), ("C8", A["mpc"]["epc"][1]),
                     ("B10", A["mpc"]["chs"][0]), ("C10", A["mpc"]["chs"][1]), ("B12", mlim), ("C12", vlim)):
        v.hucre(pb, ref, val, True)
    v.hucre(pb, "G5", f"{v.etiket}: TWT {ptr} W sınıfına ölçeklendi (TBR)")
    v.hucre("ALT_TWT_EPC_ICD", "B4", -round(vk, 2), True)
    v.hucre("ALT_TWT_EPC_ICD", "B5", round(ik), True)
    v.hucre("ALT_TWT_EPC_ICD", "G4", f"{v.etiket}: sabit perveans ölçeklemesi (V ∝ P^0,4, I ∝ P^0,6), TBR")
    return o


# ======================================================================== pod: EHS seviyesi mimari değişiklikleri
def pod_donusumu(v, A, m, P, o):
    L = m["L"]
    pdbw = 10 * math.log10(P)
    edge = 23 - (pdbw - L)
    ll = pv("lline", "P")
    conv = pv("conv", "P")
    # --- kapsama: ön/arka koni
    v.set("EHS-SA-003", deger=f"Ön/arka koni ±{KONI}° (TBR); yanlar yok",
          metin=f"EH podu, burun (0°) ve kuyruk (180°) radomlarındaki iki TX anten ile ön ve arka konilerde, boresight "
                f"etrafında azimut ve elevasyonda en az ±{KONI}° (TBR; 6 GHz'te ≈ ±15°) içinde ışıma yapabilmelidir; yan "
                f"sektörlerde karıştırma gereksinimi yoktur.")
    v.note("EHS-SA-003", UKP)
    v.set("EHS-LA-003", deger=f"Ön/arka koni ±{KONI}°",
          metin="RF Dağıtım ve Işıma (LC-04), RF'yi iki TX antenden (ön 0°, arka 180°) seçilen birine yönlendirmeli; ön ve "
                "arka konilerde kapsama sağlamalıdır.")
    v.set("EHS-SA-031", deger=f"≥ 23 dBW (±{KONI}° koni)",
          metin=f"EH sistemi, çalışma bandının tamamında, ön ve arka konilerin içinde (boresight ±{KONI}°, azimut ve "
                f"elevasyon, TBR) en az 23 dBW ERP sağlamalıdır.")
    v.rep("EHS-LA-030", "asal düzlem kenarlarında", f"ön/arka koni kenarlarında (±{KONI}°)")
    v.set("EHS-PA-045", metin=f"Her TX anten, 6–18 GHz bant minimumunda, boresight ±{KONI}° (azimut ve elevasyon) noktalarında "
                              f"≥ {tr(edge)} dBi kazanç sağlamalıdır.", deger=f"≥ {tr(edge)} dBi (±{KONI}°)")
    v.note("EHS-PA-045", f"Gerekli: 23 − ({tr(pdbw, 2)} dBW − {tr(L, 2)} dB) ≈ {tr(edge, 2)} dBi. AS-48461-07 18 GHz'te ±{KONI}°'de "
                         f"≈ {tr(18 - 12 * (KONI / 10) ** 2)} dBi (en kötü frekans).")
    for rid in ("EHS-SA-003", "EHS-SA-031"):
        v.note(rid, f"Azimutun ≈ %{100 * m['covin_min']:.0f}–{100 * m['covin_max']:.0f}'i ≥ 23 dBW (ön + arka koni); yan "
                    f"tehditler karıştırılamaz.", acik="K-P-01")
    # --- RWR: ön/arka sektör, ikincil
    v.set("EHS-SA-072", deger="Ön/arka ±60° (TBR); yön sektör düzeyinde",
          metin="EH sistemi, 6–18 GHz'te (TBR: 2–18 GHz) tehdit radarlarını ön ve arka sektörlerde (boresight ±60°, TBR) "
                "algılamalı, görev verisindeki tehdit kütüphanesine göre kimliklendirmeli ve tehdidin sektörünü (ön/arka) "
                "bildirmelidir.")
    v.note("EHS-SA-072", UKP)
    v.note("EHS-SA-072", "Pod varyantında RWR ikincil görev: amacı karıştırmanın ön/arka anten seçimini beslemek.", acik="K-P-01")
    v.set("EHS-LA-072", deger="Ön/arka ±60°; sektör",
          metin="LC-11 tehditleri ön ve arka sektörlerde (±60°, TBR) algılamalı, kimliklendirmeli, sektörünü (ön/arka) "
                "belirlemeli ve tehdit dosyasını LC-01'e vermelidir.")
    v.set("EHS-PA-119", deger="Ön/arka; sektör düzeyi",
          metin="RWR LRU, PC-10 antenleriyle 6–18 GHz'te ön ve arka sektörlerde (±60°, TBR) tehdit algılama, kimliklendirme "
                "ve sektör (ön/arka) belirleme yapmalıdır.")
    v.set("EHS-PA-120", deger="2 × 0,3 kg",
          metin="RWR antenleri (2 adet, ön ve arka, TBR) her biri boresight ±60° kapsama sağlamalı; her biri ≤ 0,3 kg (TBR) "
                "ve MTBF ≥ 100.000 h olmalıdır.")
    # --- RF yolu: SPDT + kısa kablo
    v.rep("EHS-PA-033", "dört antenin her birine", "iki antenin (ön/arka) her birine", alan=("metin",))
    v.rep("EHS-PA-033", "SP4T", "SPDT", alan=("metin",))
    v.rep("EHS-PA-033", "≤ 1,5 dB", f"≤ {tr(ll)} dB")
    v.set("EHS-PA-034", metin="RF Anahtar (SPDT), iki TX anten (ön/arka) arasındaki geçişi ≤ 50 µs içinde yapmalıdır.")
    v.set("EHS-PA-035", deger="5/5 W; 1,5 kg; 30.000 h",
          metin="RF Anahtar (SPDT) ve kablolama; ≤ 5/5 W tüketmeli, ≤ 1,5 kg olmalı ve MTBF ≥ 30.000 saat olmalıdır.")
    for rid in ("EHS-SA-062", "EHS-PA-100"):
        v.rep(rid, "≤ 1,5 dB", f"≤ {tr(ll)} dB")
    v.rep("EHS-PA-100", "ECS havası", "pod soğutma havası")
    v.rep("EHS-SA-060", "gövde, kanat ve pervane gölgelemesi", "pod radomları, pylon, kanat, gövde ve pervane gölgelemesi")
    v.note("EHS-SA-060", "Pod: TX, RX ve RWR antenleri aynı pod içinde; ön/arka izolasyon pod içinde sağlanmalı.", acik="K-P-05")
    # --- güç: 270 VDC pylon → 28 VDC iç bara
    v.set("EHS-SA-021", deger="270 VDC (TBR), MIL-STD-704F",
          metin="EH podu, pylon üzerinden MIL-STD-704F uyumlu 270 VDC (TBR; alternatif 115 VAC 400 Hz) bara ile "
                "beslenebilmelidir.")
    v.note("EHS-SA-021", UKP)
    v.note("EHS-SA-021", "28 VDC ile ≈ 31 A pylon akımı gerekir.", acik="K-P-04")
    v.rep("EHS-SA-022", "28 VDC baradan", "pylon güç barasından (270 VDC, TBR)", alan=("metin",))
    v.set("EHS-LA-022", deger=f"270 → 28 VDC; ≥ %{round(conv * 100)}",
          metin=f"Güç Yönetimi (LC-07), 270 VDC pylon gücünü 28 VDC iç baraya ≥ %{round(conv * 100)} verimle dönüştürmeli ve "
                f"korumalı olarak tüm LC'lere dağıtmalıdır.")
    yayin = pv("dcoth", "P") + o["dclim"]
    kayip = math.ceil(yayin / conv - yayin)
    v.set("EHS-PA-038", deger=f"≥ %{round(conv * 100)}; ≤ {kayip} / ≤ 20 W",
          metin=f"Pod güç modülü (PC-07), 270 VDC pylon gücünü 28 VDC iç baraya ≥ %{round(conv * 100)} verimle dönüştürmeli ve "
                f"korumalı dağıtmalı; iç kaybı Işıma'da ≤ {kayip} W, Hazır bekleme'de ≤ 20 W olmalıdır.")
    v.set("EHS-PA-039", deger="3,5 kg; 20.000 h", metin="Pod güç modülü ≤ 3,5 kg olmalı ve MTBF ≥ 20.000 saat olmalıdır.")
    # --- soğutma: ram hava + fan
    v.set("EHS-SA-026", deger="Ram hava + fan; ECS yok",
          metin="EH podu, ram hava girişi ve dahili fanlarla (yerde ve düşük hızda fanla) EHS-SA-006 ve EHS-SA-024 "
                "koşullarında, platform ECS'ine ihtiyaç duymadan çalışabilmelidir.")
    v.note("EHS-SA-026", UKP)
    v.note("EHS-SA-026", "Işımada pod ısısı ≈ 700 W.", acik="K-P-03")
    v.set("EHS-LA-026", metin="Termal Yönetim (LC-08), tüm LC'lerin ısısını pod soğutma havasına (ram hava + fan) aktarmalıdır.")
    v.rep("EHS-PA-021", "ECS havasına", "pod soğutma havasına (ram hava + fan)")
    v.set("EHS-PA-040", deger="Ram hava + fan; ≤ 40/10 W; ≤ 11 kg",
          metin="Pod yapısı ve soğutma sistemi (PC-08: gövde, radomlar, askı kulakları, ram hava girişi, fanlar, kanallar) "
                "soğutma havasını tüm LRM'lere dağıtmalı; fanlar Işıma'da ≤ 40 W, Hazır bekleme'de ≤ 10 W tüketmeli; "
                "PC-08 ≤ 11 kg olmalıdır.")
    # --- mekanik ve harici yük
    v.rep("EHS-SA-027", "(pervaneli uçak titreşim kategorisi)", "(pervaneli uçak titreşim kategorisi ve harici yük taşıma, TBR)")
    v.rep("EHS-SA-023", "EH sisteminin RWR dahil toplam kütlesi 30 kg'ı (TBR)",
          "EH podunun RWR, yapı, radomlar ve soğutma dahil toplam kütlesi 30 kg'ı (TBR)", alan=("metin",))
    v.set("EHS-SA-023", deger="≤ 30 kg (pod, RWR dahil)")
    sa = v.add("EHS-SA", "Harici yük (pod) entegrasyonu",
               "EH podu, platform pylonuna standart askı kulaklarıyla (14 inç aralık, TBR) bağlanmalı; uçuş zarfında aerodinamik "
               "yük, flutter ve acil atım (jettison) uyumluluğu MIL-STD-8591'e göre gösterilmeli; elektrik arayüzü "
               "MIL-STD-1760 sınıfı (TBR) olmalıdır.",
               "Pod varyantı: EH sistemi harici yük olarak taşınır; platforma tek LRU olarak entegre edilir.",
               "OE-01", "EH sistemi", "A+T", "MIL-STD-8591; MIL-STD-1760 (TBR)", notu=UKP, kg="Pod varyantı")
    la = v.add("EHS-LA", "Pod yapısı ve askı arayüzü",
               "Tüm LC'ler pod yapısı içinde, harici yük titreşim ve aerodinamik yük ortamında çalışacak şekilde yerleşmeli; "
               "askı ve elektrik arayüzü fiziksel bileşenlere tahsis edilmek üzere korunmalıdır.",
               "Harici yük gereksiniminin geçişi", sa, "Tüm LC (geçiş)", "A", "-", kg="Pod varyantı")
    v.add("EHS-PA", "Pod yapısı, askı ve atım",
          "PC-08 pod yapısı askı kulaklarını, sway-brace yüzeylerini ve MIL-STD-1760 sınıfı (TBR) umbilikal konnektörü "
          "taşımalı; yapı MIL-STD-8591 uçuş ve atım yüklerine dayanmalı; LRM'ler pod içinde ön/arka erişim kapaklarından "
          "sökülebilmelidir.", "Harici yük gereksiniminin pod yapısına tahsisi", la, "PC-08 Pod yapısı/Soğutma", "A+T",
          "MIL-STD-8591; 1760 (TBR)", kg="Pod varyantı")
    v.note("MPM-SA-034", "Pod varyantı: MPM harici yük taşıma titreşimine maruz (MIL-STD-810H 514.8, TBR) ve ECS yerine pod "
                         "soğutma havasıyla soğutulur; MPM 28 VDC iç baradan beslenir.", acik="K-P-03")
    # --- bütçe sayfaları
    b = "PA_Butceler"
    v.hucre(b, "A6", "Anten kazancı, ana huzme, bant min. (PC-05/06, 2 anten)")
    v.hucre(b, "A7", "RF anahtar (SPDT) + kablo kaybı, 18 GHz (PC-04)")
    v.hucre(b, "B7", ll, True)
    v.hucre(b, "G7", f"{v.etiket}: SPDT ≈ 0,4 dB + ≈ 0,5 m kablo ≈ 0,4 dB (EHS-PA-033, TBR); radom kaybı marjdan (K-P-05)")
    v.hucre(b, "A14", "2) Kapsama: 2 anten (ön/arka), bilgi amaçlı ERP")
    v.hucre(b, "B15", 2, True)
    v.hucre(b, "G15", f"{v.etiket}: burun 0°, kuyruk 180°; yan sektörler kapsanmaz (kullanıcı kararı)")
    v.hucre(b, "A20", f"Koni sınırında (boresight ±{KONI}°, azimut) ERP")
    v.hucre(b, "B20", f"=B5+B6-MIN(12*({KONI}/B16)^2,30)-B7-B8-B13")
    v.hucre(b, "G20", f"{v.etiket}: en düşük kazançlı frekansta; en kötü 18 GHz'te ≈ "
                      f"{tr(pdbw + 18 - 12 * (KONI / 10) ** 2 - L)} dBW")
    v.hucre(b, "A21", f"Koni sınırında (boresight ±{KONI}°, elevasyon) ERP")
    v.hucre(b, "B21", f"=B5+B6-MIN(12*({KONI}/B17)^2,30)-B7-B8-B13")
    v.hucre(b, "G21", "EHS-SA-031 / EHS-PA-045 (pod koni)")
    for ref, val in (("B24", 70), ("C24", 60), ("D24", 60), ("B27", 5), ("C27", 5), ("D27", 5)):
        v.hucre(b, ref, val, True)
    v.hucre(b, "G24", f"{v.etiket}: 2 kanallı RWR (ön/arka), TBR")
    v.hucre(b, "A27", "PC-04 RF Anahtar (SPDT)")
    v.hucre(b, "A28", "PC-07 güç modülü kaybı + PC-08 fanlar")
    for c, fan in (("B", 40), ("C", 10), ("D", 5)):
        v.hucre(b, f"{c}28", f"=ROUND((SUM({c}24:{c}27)+{fan})/{conv}-SUM({c}24:{c}27),0)")
    v.hucre(b, "G28", f"{v.etiket}: 270→28 VDC %{round(conv * 100)} verim; fanlar 40/10/5 W (EHS-PA-038, EHS-PA-040)")
    v.hucre(b, "C35", 4.5, True)
    v.hucre(b, "G35", f"{v.etiket}: 2 kanallı RWR LRM, TBR")
    v.hucre(b, "A38", "PC-04 RF Anahtar (SPDT) + kablolama")
    v.hucre(b, "C38", 1.5, True)
    v.hucre(b, "A39", "PC-05/06 TX Anten (ön/arka)")
    v.hucre(b, "B39", 2, True)
    v.hucre(b, "A40", "PC-07 Pod güç modülü (270→28 VDC)")
    v.hucre(b, "C40", 3.5, True)
    v.hucre(b, "A41", "PC-08 Pod yapısı, radomlar, soğutma")
    v.hucre(b, "C41", 11, True)
    v.hucre(b, "G41", f"{v.etiket}: gövde, radomlar, askı, ram hava girişi, fanlar (EHS-PA-040, TBR)")
    v.hucre(b, "A43", "Sistem limiti (EHS-SA-023, pod, RWR dahil)")
    v.hucre(b, "B70", 1.0, True)
    v.hucre(b, "A70", "PC-09 + PC-10 anten kütlesi (kg): 2 Jammer RX + 2 RWR (pod)")
    v.hucre(b, "A72", "Kütle kontrolü (≤ 30 kg, EHS-SA-023)")
    g = "Guc_Butcesi"
    v.hucre(g, "B5", ll, True)
    v.hucre(g, "D5", f"{v.etiket}: SPDT + ≈ 0,5 m kablo (pod)")
    v.rehber(f"{v.etiket}: pod mimarisi — EH sistemi platforma tek LRU (pod) olarak takılır; RWR, Jammer, MPM, SPDT, güç modülü "
             f"ve soğutma pod içinde LRM'dir. Algılama ve karıştırma yalnız ön ve arka.")


# ======================================================================== çalıştır
def uret(kod):
    A, m = ANT[kod], M[kod]
    P = m["psel"]
    ozet = (f"{A['baslik']}. Kapsama konsepti: {A.get('konsept', '4 sabit sektör (FR/FL/AR/AL)')}. Gereken MPM çıkışı {P} W "
            f"(taban 150 W). {m['tech']}. {A.get('ozet_ek', f'Kapsama açığı K-{kod}-01, sistem bütçeleri K-{kod}-02.')}")
    v = Varyant(kod, A["baslik"], ozet)
    o = twt_olcekle(v, kod, A, P)
    gercek_anten(v, kod, A, m, P, o["dclim"], o["mlim"], o["heat"], o["lin"])
    if A.get("pod"):
        pod_donusumu(v, A, m, P, o)
    par = A["param"] + [
        ("Bant içi kazanç", f"{tr(m['gmin'])}–{tr(m['gmax'])} dBi", f"en düşük {m['fmin']} GHz'te"),
        ("Az HPBW", f"{tr(m['azmin'], 0)}–{tr(m['azmax'], 0)}°", "18 GHz'te en dar"),
        ("Toplam kayıp (hat + marj + pol. + ek)", f"{tr(m['L'], 2)} dB", ""),
        ("Gereken / seçilen MPM çıkışı", f"{tr(m['preq'])} W / {P} W", "flanşta, doymuş"),
        ("Yükselteç", m["tech"], ""),
        ("MPM DC (yayın) limiti", f"{o['dclim']} W", f"hesap ≈ {tr(m['dc'])} W"),
        ("MPM ısı (yayın)", f"≈ {o['heat']} W", ""),
        ("MPM kütle limiti", f"{tr(o['mlim'])} kg", ""),
        A.get("kapsama_par", ("Az kapsama (≥ 23 dBW, 4 sabit sektör)",
                              f"%{100 * m['covin_min']:.0f}–{100 * m['covin_max']:.0f}", "bant içi")),
        ("Sistem kütlesi / yayın DC", f"≈ {tr(m['sysm'])} kg / ≈ {m['sysdc']:.0f} W",
         f"limit {A.get('mlim_sys', GV['mlim'])} kg / {GV['dclim']} W"),
        ("Kaynak", "Anten_Trade.xlsx (tools/anten_trade.py)", "aynı model: tools/anten_model.py"),
    ]
    yol = v.kaydet(A["dosya"], par)
    return yol


if __name__ == "__main__":
    for k in (sys.argv[1:] or ["V1", "V2", "V3", "P"]):
        uret(k)
