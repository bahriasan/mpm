"""Üç gerçek anten seçeneğini tabandan üretir (hepsi AS-48461-07): V1 tek port ±45° eğik, V2 özel hibritle dairesel,
V3 hazır anahtarla H/V. 127RH1 yalnız Anten_Trade.xlsx'te bilgi sütunu (jet adayı). Anten yönleri 30/150/210/330°. Tasarım TWT'li.

Kullanım (depo kökünde):  py tools/varyantlar.py            # hepsi
                          py tools/varyantlar.py V2         # seçilen
Taban (Tasarimlar/IHA/V0_Taban_IHA.xlsx, teorik 9 dBi anten) değiştirilmez; çıktılar Tasarimlar/IHA (MALE İHA) ve Tasarimlar/Ucak (jet) altına yazılır.
Kapsama konsepti: 4 sabit sektör (kullanıcı kararı 2026-11-29); kapsama açığı her varyantta açık karar.
"""
import math
import sys
from copy import copy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anten_model import FREQS, GV, JET, PV, gain_bw, model, pv, sistem_dc  # noqa: E402
from varyant_ortak import Varyant, mpm_twt, tr, yukari  # noqa: E402

M = model()
UK = "Kullanıcı kararı (2026-11-29): gerçek anten varyantı, 4 sabit sektör"

ANT = {
    "V1": dict(
        dosya="IHA/V1_QuadRidge_EgikTekPort.xlsx",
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
        dosya="IHA/V2_QuadRidge_Dairesel_Hibrit.xlsx",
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
        dosya="IHA/V3_QuadRidge_HV_Anahtar.xlsx",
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


# Arcadia PA/LA model sayfaları için kısa tanımlar
for _k, _ad, _pol in (
        ("V1", "AS-48461-07 quad-ridge horn, tek port (diğer port 50 Ω yükte), ±45° eğik", "±45° eğik doğrusal polarizasyon"),
        ("V2", "AS-48461-07 quad-ridge horn, iki port + 90° hibrit", "dairesel polarizasyon (90° hibrit)"),
        ("V3", "AS-48461-07 quad-ridge horn, iki port + SPDT polarizasyon anahtarı", "H/V seçilebilir doğrusal polarizasyon")):
    ANT[_k].update(pa_ad=_ad, pol_kisa=_pol)

# TX anten konfigürasyon parçaları (ALT_Bilesenler'e PC-05/06 alt bileşeni olarak eklenir): (ad, işlev, kritik parametre)
_AS = "AS-48461-07 quad-ridge horn"
ANT["V1"]["cfg"] = [(f"{_AS}, port A (±45° eğik montaj)", "Işıma, eğik doğrusal polarizasyon", "≥ 11,5 dBi; 200 W CW/port"),
                    ("50 Ω sonlandırma yükü (port B)", "Kullanılmayan portun sonlandırılması", "≥ 5 W CW"),
                    ("Döner montaj flanşı (45° adımlı)", "Eğik montaj açısı", "±45°")]
ANT["V2"]["cfg"] = [(f"{_AS}, H ve V portları", "Işıma (iki ortogonal port)", "200 W CW/port; port izleme ±1,5 dB / ±17°"),
                    ("Yüksek güçlü 90° hibrit (özel geliştirme)", "İki portu 90° fazla besleyerek dairesel polarizasyon",
                     "≥ 250 W CW; ≤ 0,6 dB; ±0,5 dB / ±5°"),
                    ("50 Ω yük (hibritin izole portu)", "Ters el yansımasının sönümlenmesi", "Yansıyan güç (TBR)")]
ANT["V3"]["cfg"] = [(f"{_AS}, H ve V portları", "Işıma (seçilen port)", "200 W CW/port; portlar arası ≥ 25 dB"),
                    ("Yüksek güçlü SPDT polarizasyon anahtarı", "H veya V portunu seçme", "≥ 160 W CW; ≤ 0,5 dB; ≤ 20 ms"),
                    ("50 Ω yük (seçilmeyen port)", "Seçilmeyen portun sonlandırılması", "≥ 5 W CW"),
                    ("Anahtar sürücüsü ve komut hattı", "RWR-GY polarizasyon komutunun uygulanması", "≤ 20 ms")]


def cfg_ekle(v, A):
    """TX anten konfigürasyon parçalarını ALT_Bilesenler'e ekler (PC-05/06 alt bileşenleri)."""
    for i, (ad, islev, kritik) in enumerate(A.get("cfg", []), 1):
        v.model_ekle("ALT_Bilesenler", [f"SC-ANT-{i:02d}", "PC-05/06", ad, islev, kritik])


def model_anten(v, A, P, heat):
    """Gerçek antenli varyantlarda PA/LA model sayfaları (4 sabit anten, 30/150/210/330°)."""
    v.model("PA_Bilesenler", "PC-05", B=f"TX Anten — Ön, 2 adet: FR (30°), FL (330°); {A['pa_ad']}")
    v.model("PA_Bilesenler", "PC-06", B=f"TX Anten — Arka, 2 adet: AR (150°), AL (210°); {A['pa_ad']}")
    cfg_ekle(v, A)
    v.model_rep("LA_Fonksiyonlar", "birine yönlendirilmesi ve ışınması", f"birine yönlendirilmesi ve {A['pol_kisa']} ile ışınması")
    if "anahtar" in A["pa_ad"]:  # V3/J3: RWR-GY polarizasyon seçer
        for pc in ("PC-05", "PC-06"):
            v.model("PA_Bilesenler", pc, E="RF Anahtar; PC-01 RWR-GY (polarizasyon anahtarı komutu)")
        v.model_rep("LA_Fonksiyonlar", "Teknik seçimi, ≥4 tehdit için zaman/frekans/sektör kaynağı atama",
                    "Teknik seçimi, ≥4 tehdit için zaman/frekans/sektör kaynağı atama; tehdit polarizasyonuna göre TX "
                    "polarizasyonu (H/V) seçimi")


KONI = 9  # pod: ön/arka koni yarı açısı (°), 18 GHz'te ≥ 23 dBW sınırı ≈ ±9,8° → ±9° (TBR)


def koni_bilgi(kod, koni=None):
    """Pod konisi: her frekansta ≥ 23 dBW yarı açısı ve ±koni noktasındaki kazanç/ERP (en kötü frekans)."""
    m = M[kod]
    pdbw, L = 10 * math.log10(m["psel"]), m["L"]
    th, ed = [], []
    for f in FREQS:
        p = gain_bw(kod, f)
        if not p:
            continue
        g, az, el = p
        hp = min(az, el)
        erp = pdbw + g - L
        th.append((hp * math.sqrt(max(erp - 23, 0) / 12), f))
        if koni is not None:
            ed.append((g - 12 * (koni / hp) ** 2, f, erp - 12 * (koni / hp) ** 2))
    return dict(th_min=min(th), th_lo=th[0], th_hi=th[-1], edge=min(ed) if ed else None)
UKP = ("Kullanıcı kararı (2026-11-29): pod varyantı; asıl görev karıştırma, RWR ikincil; algılama ve karıştırma yalnız "
       "ön ve arka; ön ve arkada 1'er TX anten")
ANT["P"] = dict(
    dosya="IHA/P_Pod_OnArka.xlsx", pod=True, n_ant=2, koni=KONI, pylon="270",
    baslik="Pod: burun ve kuyrukta 1'er AS-48461-07 (tek port, ±45° eğik), SPDT, 270 VDC pylon beslemesi, ram hava + fan soğutma",
    konsept=f"ön/arka koni (±{KONI}°, TBR), yan sektörlerde karıştırma yok",
    ozet_ek="Pod tek LRU (iç LRM'ler). Kapsama K-P-01, kütle/sürüklenme K-P-02, soğutma K-P-03, pylon gücü K-P-04, "
            "radom/yerleşim K-P-05.",
    kisa="AS-48461-07", akg=2.0, ekkg=0.05, path=170, anma=210, mkg=4.3, hacim=2.9,
    pa_ad="AS-48461-07 quad-ridge horn, tek port (diğer port 50 Ω yükte), ±45° eğik", pol_kisa="±45° eğik doğrusal polarizasyon",
    cfg=[("AS-48461-07 quad-ridge horn, port A (±45° eğik montaj)", "Işıma, eğik doğrusal polarizasyon", "≥ 11,5 dBi; 200 W CW/port"),
         ("50 Ω sonlandırma yükü (port B)", "Kullanılmayan portun sonlandırılması", "≥ 5 W CW"),
         ("Döner montaj flanşı (45° adımlı, −5° depresyon)", "Eğik montaj ve depresyon açısı", "±45°; −5° (TBR)"),
         ("Radom (burun / kuyruk)", "Çevre koruması, aerodinamik", "≤ 0,5 dB @ 18 GHz (TBR)")],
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
    # 2b) anten yönleri 30/150/210/330° (kullanıcı kararı 2026-11-29) ve PA/LA model sayfaları
    if not pod:
        _yerlesim_4(v)
        model_anten(v, A, P, heat)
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
    sysdc = sistem_dc(kod, dclim)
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
    if A.get("acfe"):  # AC girişli MPM: PFC doğrultucu kaybı giriş gücüne ve ısıya eklenir
        pfc = t["dc"] * (1 / A["acfe"] - 1)
        t = dict(t, dc=t["dc"] + pfc, heat_tot=t["heat_tot"] + pfc, pfc=pfc)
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
    # lineer döngü bütçesi (Kosit_Butcesi §2): izolasyon 85 − pay 10 − MPM lineer kazancı
    kalan = 85 - 10 - lin
    v.rep("EHS-PA-107", f"≈ ≤ {85 - 10 - 56} dB", f"≈ ≤ {tr(kalan, 0)} dB", alan=("deger",))
    v.note("EHS-PA-107", f"Alma yolu + Teknik Üreteci için kalan: 85 − 10 − {tr(lin)} ≈ {tr(kalan)} dB (Kosit_Butcesi B24).")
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
               acik=A.get("k_twt", f"K-{kod}-04"))
        v.note("MPM-PA-007", f"TWT doyum sürüşü ≈ {tr(10 * math.log10(t['pt'] * 1000) - 40)} dBm: SSPA çıkışı yeniden "
                             "boyutlandırılmalı.")
    d = bdeg(P)
    for rid in ("MPM-PA-045", "ALT-TWT-014", "ALT-CHS-001"):
        v.rep(rid, f"≤ {B['rth']} °C/W", f"≤ {d['rth']} °C/W")
    v.sayfa_rep("MPM_Aktorler", f"≤{B['dclim']} W TX", f"≤{dclim} W TX")
    v.model("MPM_Aktorler", "ACT-02", E=f"≥{P} W CW (TBR); yansıyan güç MPM'e döner")
    v.model("MPM_LA_Arayuzler", "MLI-04", D=f"RF ≥ {ptr} W")
    v.model("MPM_LA_Arayuzler", "MLI-05", D=f"RF ≥ {P} W (flanş); yansıyan güç geri döner")
    v.model("MPM_Aktorler", "ACT-04", E=f"≈ {heat} W ısı atımı TX'te (bkz. Guc_Butcesi)")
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
def pod_donusumu(v, kod, A, m, P, o):
    """Pod mimarisi (MALE P ve jet JP1/JP4): ön/arka koni, sınırlı RWR, SPDT, pod güç modülü, pod yapısı."""
    KONI = A["koni"]
    kp = f"K-{kod}-"
    jet = A.get("jet", False)
    ac = A.get("pylon") == "AC"
    mpm_ac_ = bool(A.get("acfe"))
    uk = UKJP if jet else UKP
    kb = koni_bilgi(kod, KONI)
    L = m["L"]
    pdbw = 10 * math.log10(P)
    edge = 23 - (pdbw - L)
    ll = pv("lline", kod)
    conv = pv("conv", kod)
    # --- kapsama: ön/arka koni
    v.set("EHS-SA-003", deger=f"Ön/arka koni ±{KONI}° (TBR); yanlar yok",
          metin=f"EH podu, burun (0°) ve kuyruk (180°) radomlarındaki iki TX anten ile ön ve arka konilerde, boresight "
                f"etrafında azimut ve elevasyonda en az ±{KONI}° (TBR; {tr(kb['th_lo'][1], 0)} GHz'te ≈ ±{tr(kb['th_lo'][0], 0)}°) içinde ışıma yapabilmelidir; yan "
                f"sektörlerde karıştırma gereksinimi yoktur.")
    v.note("EHS-SA-003", uk)
    v.set("EHS-LA-003", deger=f"Ön/arka koni ±{KONI}°",
          metin="RF Dağıtım ve Işıma (LC-04), RF'yi iki TX antenden (ön 0°, arka 180°) seçilen birine yönlendirmeli; ön ve "
                "arka konilerde kapsama sağlamalıdır.")
    v.set("EHS-SA-031", deger=f"≥ 23 dBW (±{KONI}° koni)",
          metin=f"EH sistemi, çalışma bandının tamamında, ön ve arka konilerin içinde (boresight ±{KONI}°, azimut ve "
                f"elevasyon, TBR) en az 23 dBW ERP sağlamalıdır.")
    v.rep("EHS-LA-030", "asal düzlem kenarlarında", f"ön/arka koni kenarlarında (±{KONI}°)")
    v.set("EHS-PA-045", metin=f"Her TX anten, 6–18 GHz bant minimumunda, boresight ±{KONI}° (azimut ve elevasyon) noktalarında "
                              f"≥ {tr(edge)} dBi kazanç sağlamalıdır.", deger=f"≥ {tr(edge)} dBi (±{KONI}°)")
    v.note("EHS-PA-045", f"Gerekli: 23 − ({tr(pdbw, 2)} dBW − {tr(L, 2)} dB) ≈ {tr(edge, 2)} dBi. {A['kisa']} "
                         f"{tr(kb['edge'][1], 0)} GHz'te ±{KONI}°'de ≈ {tr(kb['edge'][0])} dBi (en kötü frekans).")
    for rid in ("EHS-SA-003", "EHS-SA-031"):
        v.note(rid, f"Azimutun ≈ %{100 * m['covin_min']:.0f}–{100 * m['covin_max']:.0f}'i ≥ 23 dBW (ön + arka koni); yan "
                    f"tehditler karıştırılamaz.", acik=kp + "01")
    # --- RWR: ön/arka sektör, ikincil
    v.set("EHS-SA-072", deger="Ön/arka ±60° (TBR); yön sektör düzeyinde",
          metin="EH sistemi, 6–18 GHz'te (TBR: 2–18 GHz) tehdit radarlarını ön ve arka sektörlerde (boresight ±60°, TBR) "
                "algılamalı, görev verisindeki tehdit kütüphanesine göre kimliklendirmeli ve tehdidin sektörünü (ön/arka) "
                "bildirmelidir.")
    v.note("EHS-SA-072", uk)
    v.note("EHS-SA-072", "Pod varyantında RWR ikincil görev: amacı karıştırmanın ön/arka anten seçimini beslemek.", acik=kp + "01")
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
    if jet:
        v.rep("EHS-SA-060", "gövde, kanat, kuyruk ve dış yük gölgelemesi", "pod radomları, pylon, kanat, gövde ve dış yük gölgelemesi")
    else:
        v.rep("EHS-SA-060", "gövde, kanat ve pervane gölgelemesi", "pod radomları, pylon, kanat, gövde ve pervane gölgelemesi")
    v.note("EHS-SA-060", "Pod: TX, RX ve RWR antenleri aynı pod içinde; ön/arka izolasyon pod içinde sağlanmalı.", acik=kp + "05")
    # --- güç: pylon → pod güç modülü → 28 VDC iç bara (MALE: 270 VDC; jet: 4. nesil jet uçağı uyumlu 115/200 VAC 3 faz)
    besl = "115/200 VAC 3 faz 400 Hz" if ac else "270 VDC"
    yayin = pv("dcoth", kod) + (0 if mpm_ac_ else o["dclim"])
    kayip = math.ceil(yayin / conv - yayin)
    sysdc = sistem_dc(kod, o["dclim"])
    if ac:
        v.set("EHS-SA-021", deger="115/200 VAC 3 faz 400 Hz, MIL-STD-704F",
              metin="EH podu, pylon üzerinden (MIL-STD-1760 sınıfı umbilikal, TBR) MIL-STD-704F uyumlu 115/200 VAC 3 faz 400 Hz "
                    "bara ile beslenebilmelidir; arayüz 4. nesil jet uçağı elektrik sistemiyle uyumlu olmalıdır (270 VDC kullanılmaz)"
                    + ("; MPM bu baradan doğrudan, diğer LRM'ler pod güç modülünden 28 VDC ile beslenir." if mpm_ac_ else "."))
        v.note("EHS-SA-021", uk)
        v.note("EHS-SA-021", f"Işımada ≈ {sysdc:.0f} W → ≈ {tr(sysdc / (math.sqrt(3) * 200 * PF_AC))} A/faz "
                             f"(MIL-STD-1760 sınıf I primer AC ≈ 10 A/faz, TBR).", acik=kp + "04")
    else:
        v.set("EHS-SA-021", deger="270 VDC (TBR), MIL-STD-704F",
              metin="EH podu, pylon üzerinden MIL-STD-704F uyumlu 270 VDC (TBR; alternatif 115 VAC 400 Hz) bara ile "
                    "beslenebilmelidir.")
        v.note("EHS-SA-021", uk)
        v.note("EHS-SA-021", "28 VDC ile ≈ 31 A pylon akımı gerekir.", acik=kp + "04")
    v.rep("EHS-SA-022", "28 VDC baradan", f"pylon güç barasından ({besl}{'' if ac else ', TBR'})", alan=("metin",))
    v.set("EHS-LA-022", deger=f"{'115 VAC 3 faz' if ac else '270 VDC'} → 28 VDC; ≥ %{round(conv * 100)}",
          metin=f"Güç Yönetimi (LC-07), {besl} pylon gücünü 28 VDC iç baraya ≥ %{round(conv * 100)} verimle dönüştürmeli ve "
                f"korumalı olarak tüm LC'lere dağıtmalıdır" + ("; LC-03'e 115/200 VAC 3 fazı doğrudan dağıtmalıdır." if mpm_ac_ else "."))
    v.set("EHS-PA-038", deger=f"≥ %{round(conv * 100)}; ≤ {kayip} / ≤ 20 W",
          metin=f"Pod güç modülü (PC-07), {besl} pylon gücünü 28 VDC iç baraya ≥ %{round(conv * 100)} verimle dönüştürmeli ve "
                f"korumalı dağıtmalı" + (", MPM için 115/200 VAC 3 faz kontaktör/SSPC kanalı içermeli" if mpm_ac_ else "")
                + f"; iç kaybı Işıma'da ≤ {kayip} W, Hazır bekleme'de ≤ 20 W olmalıdır.")
    v.set("EHS-PA-039", deger="3,5 kg; 20.000 h", metin="Pod güç modülü ≤ 3,5 kg olmalı ve MTBF ≥ 20.000 saat olmalıdır.")
    # --- soğutma: ram hava + fan
    isi_pod = o["heat"] + pv("dcoth", kod) + kayip
    v.set("EHS-SA-026", deger="Ram hava + fan; ECS yok",
          metin="EH podu, ram hava girişi ve dahili fanlarla (yerde ve düşük hızda fanla) EHS-SA-006 ve EHS-SA-024 "
                "koşullarında, platform ECS'ine ihtiyaç duymadan çalışabilmelidir.")
    v.note("EHS-SA-026", uk)
    v.note("EHS-SA-026", f"Işımada pod ısısı ≈ {round(isi_pod, -1):.0f} W.", acik=kp + "03")
    v.set("EHS-LA-026", metin="Termal Yönetim (LC-08), tüm LC'lerin ısısını pod soğutma havasına (ram hava + fan) aktarmalıdır.")
    v.rep("EHS-PA-021", "ECS havasına", "pod soğutma havasına (ram hava + fan)")
    v.set("EHS-PA-040", deger="Ram hava + fan; ≤ 40/10 W; ≤ 11 kg",
          metin="Pod yapısı ve soğutma sistemi (PC-08: gövde, radomlar, askı kulakları, ram hava girişi, fanlar, kanallar) "
                "soğutma havasını tüm LRM'lere dağıtmalı; fanlar Işıma'da ≤ 40 W, Hazır bekleme'de ≤ 10 W tüketmeli; "
                "PC-08 ≤ 11 kg olmalıdır.")
    # --- mekanik ve harici yük
    if jet:
        v.rep("EHS-SA-027", "(jet uçak titreşim kategorisi, Kategori 12, TBR)",
              "(jet uçağı harici yük taşıma / captive carry titreşimi, TBR)")
    else:
        v.rep("EHS-SA-027", "(pervaneli uçak titreşim kategorisi)", "(pervaneli uçak titreşim kategorisi ve harici yük taşıma, TBR)")
    v.rep("EHS-SA-023", "EH sisteminin RWR dahil toplam kütlesi 30 kg'ı (TBR)",
          "EH podunun RWR, yapı, radomlar ve soğutma dahil toplam kütlesi 30 kg'ı (TBR)", alan=("metin",))
    v.set("EHS-SA-023", deger="≤ 30 kg (pod, RWR dahil)")
    sa = v.add("EHS-SA", "Harici yük (pod) entegrasyonu",
               "EH podu, platform pylonuna standart askı kulaklarıyla (14 inç aralık, TBR) bağlanmalı; uçuş zarfında aerodinamik "
               "yük, flutter ve acil atım (jettison) uyumluluğu MIL-STD-8591'e göre gösterilmeli; elektrik arayüzü "
               "MIL-STD-1760 sınıfı (TBR) olmalıdır.",
               "Pod varyantı: EH sistemi harici yük olarak taşınır; platforma tek LRU olarak entegre edilir.",
               "OE-01", "EH sistemi", "A+T", "MIL-STD-8591; MIL-STD-1760 (TBR)", notu=uk, kg="Pod varyantı")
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
                         "soğutma havasıyla soğutulur; MPM " + ("pylon 115/200 VAC 3 fazdan doğrudan" if mpm_ac_ else
                                                                "28 VDC iç baradan") + " beslenir.", acik=kp + "03")
    # --- bütçe sayfaları
    b = "PA_Butceler"
    v.hucre(b, "A6", "Anten kazancı, ana huzme, bant min. (PC-05/06, 2 anten)")
    v.hucre(b, "A7", "RF anahtar (SPDT) + kablo kaybı, 18 GHz (PC-04)")
    v.hucre(b, "B7", ll, True)
    v.hucre(b, "G7", f"{v.etiket}: SPDT ≈ 0,4 dB + ≈ 0,5 m kablo ≈ 0,4 dB (EHS-PA-033, TBR); radom kaybı marjdan ({kp}05)")
    v.hucre(b, "A14", "2) Kapsama: 2 anten (ön/arka), bilgi amaçlı ERP")
    v.hucre(b, "B15", 2, True)
    v.hucre(b, "G15", f"{v.etiket}: burun 0°, kuyruk 180°; yan sektörler kapsanmaz (kullanıcı kararı)")
    v.hucre(b, "A20", f"Koni sınırında (boresight ±{KONI}°, azimut) ERP")
    v.hucre(b, "B20", f"=B5+B6-MIN(12*({KONI}/B16)^2,30)-B7-B8-B13")
    v.hucre(b, "G20", f"{v.etiket}: en düşük kazançlı frekansta; en kötü {tr(kb['edge'][1], 0)} GHz'te ≈ "
                      f"{tr(kb['edge'][2])} dBW")
    v.hucre(b, "A21", f"Koni sınırında (boresight ±{KONI}°, elevasyon) ERP")
    v.hucre(b, "B21", f"=B5+B6-MIN(12*({KONI}/B17)^2,30)-B7-B8-B13")
    v.hucre(b, "G21", "EHS-SA-031 / EHS-PA-045 (pod koni)")
    for ref, val in (("B24", 70), ("C24", 60), ("D24", 60), ("B27", 5), ("C27", 5), ("D27", 5)):
        v.hucre(b, ref, val, True)
    v.hucre(b, "G24", f"{v.etiket}: 2 kanallı RWR (ön/arka), TBR")
    v.hucre(b, "A27", "PC-04 RF Anahtar (SPDT)")
    v.hucre(b, "A28", "PC-07 güç modülü kaybı + PC-08 fanlar")
    for c, fan in (("B", 40), ("C", 10), ("D", 5)):
        mod = f"({c}24+{c}25+{c}27)" if mpm_ac_ else f"SUM({c}24:{c}27)"
        v.hucre(b, f"{c}28", f"=ROUND(({mod}+{fan})/{conv}-{mod},0)")
    v.hucre(b, "G28", f"{v.etiket}: {'115 VAC 3 faz' if ac else '270 VDC'}→28 VDC %{round(conv * 100)} verim; fanlar 40/10/5 W"
                      + ("; MPM AC'den doğrudan (modül dışı)" if mpm_ac_ else "") + " (EHS-PA-038, EHS-PA-040)")
    v.hucre(b, "C35", 4.5, True)
    v.hucre(b, "G35", f"{v.etiket}: 2 kanallı RWR LRM, TBR")
    v.hucre(b, "A38", "PC-04 RF Anahtar (SPDT) + kablolama")
    v.hucre(b, "C38", 1.5, True)
    v.hucre(b, "A39", "PC-05/06 TX Anten (ön/arka)")
    v.hucre(b, "B39", 2, True)
    v.hucre(b, "A40", f"PC-07 Pod güç modülü ({'115 VAC 3 faz' if ac else '270 VDC'}→28 VDC)")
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
    # --- Arcadia model sayfaları: pod mimarisi (PA), ön/arka kapsama (LA, OA notları)
    pa = "PA_Bilesenler"
    lrm = "LRM (pod içinde)"
    v.model(pa, "PC-01", B="RWR LRM (RWR/ESM + sistem görev yöneticisi; 2 kanal ön/arka)", D=lrm,
            E=f"PC-10 RWR antenleri, {'uçak görev bilgisayarı (insansızda YKİ)' if jet else 'İHA görev bilgisayarı / YKİ'} "
              "(pylon umbilikali üzerinden), tüm LRM'ler (kontrol), "
              "MPM (darbe işareti), PC-07 güç modülü (veri)")
    v.model(pa, "PC-02", D=lrm)
    v.model(pa, "PC-03", D="LRM (pod içinde) — Model 2'de CI")
    v.model(pa, "PC-04", B="RF Anahtar (SPDT) ve kısa kablolama", D=lrm, E="MPM, iki TX anten (ön/arka), RWR-GY (anahtar komutu)")
    v.model(pa, "PC-05", B=f"TX Anten — Ön, 1 adet (burun radomu, 0°, −5° depresyon TBR); {A['pa_ad']}", D=lrm)
    v.model(pa, "PC-06", B=f"TX Anten — Arka, 1 adet (kuyruk radomu, 180°, −5° depresyon TBR); {A['pa_ad']}", D=lrm)
    cfg_ekle(v, A)
    v.model(pa, "PC-07", B=f"Pod güç modülü ({besl} → 28 VDC, %{round(conv * 100)}; SSPC kanallı, izlemeli)", D=lrm,
            E=f"Pylon {besl} (MIL-STD-1760 sınıfı umbilikal, TBR), tüm PC'ler (28 VDC)"
              + (", PC-03 MPM (115 VAC 3 faz kontaktör/SSPC)" if mpm_ac_ else "")
              + ", PC-01 RWR-GY (veri), platform 'EH güç kes' ayrığı")
    v.model(pa, "PC-08", B="Pod yapısı: gövde, burun/kuyruk radomları, askı kulakları, ram hava girişi ve fanlar",
            D="Aracı seviyesinde tek LRU (yapı)",
            E="Platform pylonu (askı, sway-brace, umbilikal), ram hava, tüm LRM'ler (montaj, soğutma havası)")
    v.model(pa, "PC-09", B="Jammer RX antenleri (2 adet ön/arka, pod içinde, TBR)", D=lrm)
    v.model(pa, "PC-10", B="RWR antenleri (2 adet ön/arka, her biri ±60°, TBR)", D=lrm)
    la = "LA_Bilesenler"
    v.model(la, "LC-04", D="PC-04 RF Anahtar (SPDT)/kablolama; PC-05 Ön anten (burun); PC-06 Arka anten (kuyruk)")
    v.model(la, "LC-07", D=f"PC-07 Pod güç modülü ({besl} → 28 VDC)")
    v.model(la, "LC-08", D="PC-08 Pod yapısı ve soğutma (ram hava + fan); her LRM'nin ısı yolu")
    lf = "LA_Fonksiyonlar"
    v.model(lf, "LF-05", C=f"RF'nin iki TX antenden (ön/arka) birine yönlendirilmesi ve {A['pol_kisa']} ile ışınması")
    v.model(lf, "LF-09", C=f"{besl} pylon gücünün 28 VDC iç baraya dönüştürülmesi"
                           + ("; LC-03'e 115/200 VAC 3 faz dağıtımı" if mpm_ac_ else "")
                           + "; kanal bazında koruma, dağıtım, sıralama, izleme ve uzaktan kontrol")
    v.model(lf, "LF-10", C="Dağıtılan ısının pod soğutmasına (ram hava + fan) aktarılması")
    v.model(lf, "LF-14", C="6–18 GHz tehdit radarlarının ön ve arka sektörlerde (±60°, TBR) algılanması, kimliklendirilmesi ve "
                           "sektör (ön/arka) belirleme; jammer/MPM arızasında uyarının sürmesi")
    v.model("OA_Varliklar", "OE-01", D="Pod varyantı: EH sistemi harici yük (pod) olarak taşınır; karıştırma ve algılama "
                                       f"yalnız ön ve arka (kullanıcı kararı {'2026-11-30' if jet else '2026-11-29'})")
    v.model("OA_Faaliyetler", "OA-01", E="Yok (RWR LRM, pod içinde); pod varyantında yalnız ön/arka sektör, yön sektör düzeyinde")
    if not mpm_ac_:
        v.model("MPM_Aktorler", "ACT-03", D=f"Pod iç 28 VDC barası (pod güç modülünden; pylon {besl}{'' if ac else ', TBR'})")
    v.model("MPM_Aktorler", "ACT-04", B="Soğutma Ortamı (pod ram hava + fan)",
            F=f"Pod ram hava + fan; yerde ve düşük hızda fan ({kp}03)")
    v.model("MPM_Aktorler", "ACT-08", F=f"Pod yapısı; harici yük taşıma titreşimi ({kp}02)")
    v.rehber(f"{v.etiket}: pod mimarisi — EH sistemi platforma tek LRU (pod) olarak takılır; RWR, Jammer, MPM, SPDT, güç modülü "
             f"ve soğutma pod içinde LRM'dir. Algılama ve karıştırma yalnız ön ve arka.")


# ======================================================================== jet: gövde içi dağıtık, anten konfigürasyonu taban/V1–V3
UKJ = "Kullanıcı kararı (2026-11-30): jet varyantı, gövde içi dağıtık; anten konfigürasyonu taban/V1/V2/V3 ile aynı"
JET_DOSYA = {"J0": "Ucak/J0_Taban_Jet.xlsx", "J1": "Ucak/J1_QuadRidge_EgikTekPort_Jet.xlsx",
             "J2": "Ucak/J2_QuadRidge_Dairesel_Hibrit_Jet.xlsx", "J3": "Ucak/J3_QuadRidge_HV_Anahtar_Jet.xlsx"}
YATIS = 60  # jet yatış zarfı (°, TBR)


def _jet_ant(j, b):
    import copy as _c
    A = _c.deepcopy(ANT[b])
    for k in ("kk", "notlar"):
        A[k] = [tuple(x.replace(f"K-{b}-", f"K-{j}-") if isinstance(x, str) else x for x in t) for t in A.get(k, [])]
    A.update(dosya=JET_DOSYA[j], jet=True, baslik=f"Jet (gövde içi): {A['baslik']}")
    return A


for _j, _b in (("J1", "V1"), ("J2", "V2"), ("J3", "V3")):
    ANT[_j] = _jet_ant(_j, _b)
ANT["J1"]["kk"] = [k for k in ANT["J1"]["kk"] if k[0] != "K-J1-04"] + [
    ("K-J1-04", "Eğik polarizasyon jet yatışında",
     f"±45° eğik montaj düz uçuşta H/V radara 3 dB; ±{YATIS}° yatış zarfında 45° yatışta anten H veya V olur ve dik "
     f"polarizasyonlu radara uyumsuzluk ≥ 20 dB (pratikte sıfır). Manevra yapan jette sabit eğik polarizasyon yetersiz.",
     "(a) Kabul: angajmanda yatış sınırla. (b) J3 (H/V anahtar). (c) J2 (dairesel, yatıştan bağımsız).",
     "Yeni EHS-SA/LA/PA polarizasyon zinciri, EHS-SA-002")]
A3 = ANT["J3"]
A3["cfg"] = [c if "SPDT" not in c[0] else (c[0], c[1], "≥ 230 W CW; ≤ 0,5 dB; ≤ 20 ms") for c in A3["cfg"]]
A3.update(path=230, anma=290, mkg=5.0, hacim=3.3,
          mpc=dict(twt=(1.36, 0.63), lv=(0.49, 0.32), epc=(1.07, 0.73), chs=(1.12, 0.88)))
A3["la_pol"] = ("Seçilebilir doğrusal polarizasyon (H/V) ve ERP zinciri",
                f"LC-04 doğrusal polarizasyonla ışımalı; her tehdit için polarizasyon (H veya V) görev verisi ve anlık yatış "
                f"açısına göre seçilmeli; ERP zincirinde ±{YATIS}° yatış zarfı için en kötü 3 dB polarizasyon kaybı ve 0,5 dB "
                f"polarizasyon anahtarı kaybı bulunmalıdır.", "H/V seçilebilir; 3 + 0,5 dB")
A3["pa_pol"] = ("TX anten polarizasyon anahtarı",
                "Her TX antenin H ve V portları arasında seçim yapan SPDT anahtar 6–18 GHz'te ≥ 230 W CW taşımalı; ekleme "
                "kaybı ≤ 0,5 dB, izolasyon ≥ 40 dB, anahtarlama süresi ≤ 20 ms (TBR) olmalı; seçilmeyen port 50 Ω yüke "
                "sonlanmalıdır.", "≥ 230 W; ≤ 0,5 dB; ≤ 20 ms")
A3["kk"] = [k for k in A3["kk"] if k[0] != "K-J3-03"] + [
    ("K-J3-03", "Yüksek güçlü 6–18 GHz SPDT anahtar (jet, 180 W)",
     f"±{YATIS}° yatışta polarizasyon kaybı 1,25 → 3 dB olduğundan MPM 120 → 180 W; anahtar ≥ 230 W CW taşımalı. Hazır "
     f"ürünler yetmiyor: RLC SPDT 18 GHz'te 125 W, CPI Beverly 150 W (yalnız 8–18 GHz).",
     "(a) Özel yüksek güçlü anahtar geliştir. (b) Anahtarı SP4T öncesine al. (c) J2 (dairesel).",
     "Yeni EHS-PA (anahtar), EHS-PA-036")]
A3["param"] = [p if p[0] not in ("Polarizasyon", "Ek parça") else
               {"Polarizasyon": ("Polarizasyon", "H veya V, tehdide ve yatışa göre anahtarla", f"±{YATIS}° yatışta en kötü 3 dB; anahtar 0,5 dB"),
                "Ek parça": ("Ek parça", "4 × yüksek güçlü SPDT ≥ 230 W (özel)", "Hazır: RLC 125 W @ 18 GHz; CPI 150 W 8–18 GHz")}[p[0]]
               for p in A3["param"]]
for _j in ("J1", "J2", "J3"):
    ANT[_j]["param"] = [("Platform", "Jet, gövde içi dağıtık (TBR: savaş uçağı sınıfı)", "Anten konfigürasyonu MALE "
                         f"{JET[_j]} ile aynı")] + ANT[_j]["param"]


JET_DOSYA["J4"] = "Ucak/J4_127RH1_GenisHuzme_Jet.xlsx"
ANT["J4"] = dict(
    dosya=JET_DOSYA["J4"], jet=True, acfe=pv("acfe", "J4"),
    baslik="Jet (gövde içi): CAES/Frontgrade 127RH1 geniş hüzmeli doğrusal EW hornu, ±45° eğik, 4 anten 30/150/210/330°",
    kisa="127RH1", akg=0.43, ekkg=0.4, path=950, anma=1200, mkg=13.1, hacim=9.0, k_bant="K-J4-05",
    pa_ad="CAES/Frontgrade 127RH1 EW hornu, WRD650–koaks adaptörlü (≥ 950 W), ±45° eğik",
    cfg=[("CAES/Frontgrade 127RH1 EW hornu (±45° eğik montaj)", "Geniş hüzmeli ışıma, doğrusal polarizasyon",
          "5–8 dBi; E 30° / H 60°; güç TBR"),
         ("WRD650 dalga kılavuzu – koaks adaptörü", "MPM koaks hattından anten dalga kılavuzuna geçiş", "≥ 950 W CW; 0,2 dB"),
         ("Döner montaj flanşı (45° adımlı)", "Eğik montaj açısı", "±45°")],
    pol_kisa="±45° eğik doğrusal polarizasyon",
    mpc=dict(twt=(4.6, 2.6), lv=(1.5, 0.9), epc=(3.4, 2.6), chs=(2.8, 2.2)),
    la_pol=("Doğrusal polarizasyon (±45° eğik montaj) ve ERP zinciri",
            "LC-04 doğrusal polarizasyonla ışımalı; anten kendi ekseni etrafında ±45° döndürülerek monte edilmeli; ERP "
            "zincirinde H/V radara 3 dB polarizasyon kaybı ve 0,2 dB dalga kılavuzu adaptör kaybı bulunmalıdır.",
            "±45° eğik; 3 + 0,2 dB"),
    pa_pol=("TX anten besleme ve montaj açısı",
            "Her TX anten WRD650 dalga kılavuzu arayüzünden, ≥ 950 W CW taşıyan dalga kılavuzu–koaks adaptörüyle beslenmeli; "
            "anten ±45° eğik monte edilmelidir.", "WRD650; ≥ 950 W; ±45° eğik"),
    pa_ek=[],
    pa036=("Her TX anten (FR/AR/AL/FL) boresight'ı gövde eksenine göre 30°/150°/210°/330° olacak şekilde yerleşmeli; doğrusal "
           "polarizasyonlu geniş hüzmeli EW hornu (CAES/Frontgrade 127RH1 sınıfı) olmalı: 7–18 GHz'te kazanç ≥ 5 dBi (7 GHz) "
           "… 8 dBi (18 GHz), 3 dB hüzme E 30° / H 60° (±45° eğik montajda asal düzlemlerde ≈ 38°), VSWR ≤ 2,5:1; ≥ 950 W "
           "CW (TBR, üretici verisi yayımlanmamış) taşımalıdır.", "≥ 5 dBi; E 30° / H 60°; ≥ 950 W (TBR)"),
    kk=[("K-J4-04", "Çok yüksek MPM gücü (745 W)",
         "Düşük kazanç (5 dBi) yüzünden 28 dBW için MPM 745 W, TWT ≈ 836 W: mini-TWT sınıfının (≈ ≤ 250 W) çok üstünde, "
         "konvansiyonel TWT + ayrı EPC. MPM girişi ≈ 3,0 kW, ısı ≈ 2,3 kW, kütle ≈ 13 kg (TBR). 28 VDC'de ≈ 109 A "
         "gerekeceğinden MPM 115/200 VAC 3 faz 400 Hz'ten beslenir (kullanıcı kararı 2026-11-30, 4. nesil jet uçağı uyumlu; ≈ 9,2 A/faz, "
         "PFC doğrultucu); 4. nesil jet uçağı ana jeneratörü ≈ 40–60 kVA. Açık kalan: ısı, kütle, platform AC yük payı.",
         "(a) Sıvı (PAO) soğutma. (b) İki MPM'e böl. (c) ERP'yi sektör kenarı ağırlıklı yeniden dağıt. (d) Yüksek kazançlı "
         "anten (J1–J3). (e) Platform AC yük bütçesini teyit et.",
         "EHS-PA-002/013/018/021, MPM-SA-002/027/028/087, EHS-SA-022"),
        ("K-J4-05", "6–7 GHz bant boşluğu",
         "127RH1 bandı 7–18 GHz; EHS-SA-001 (6–18 GHz) 6–7 GHz'te sağlanmıyor.",
         "(a) 6–7 GHz için ek anten. (b) Üreticiden 6–18 GHz sürüm iste. (c) EHS-SA-001'i 7–18 GHz'e daralt.",
         "EHS-SA-001, EHS-PA-036"),
        ("K-J4-06", "Anten güç taşıma ve WRD650 adaptörü",
         "127RH1'in güç taşıma değeri yayımlanmamış (veri sayfası üyelik istiyor); kullanım ≈ 745 W CW, 55.000 ft'te "
         "dalga kılavuzu ve adaptörde korona/multipaction riski.",
         "(a) Üretici teyidi. (b) Basınçlandırılmış dalga kılavuzu. (c) Yüksek güç sürümü iste.", "EHS-PA-036, EHS-PA-033"),
        ("K-J4-07", "Eğik polarizasyon jet yatışında",
         f"±45° eğik montaj düz uçuşta H/V radara 3 dB; 45° yatışta dik polarizasyonlu radara ≥ 20 dB (pratikte sıfır).",
         "(a) Kabul. (b) Anteni H/V seçilebilir çift polarizasyonlu sürümle değiştir.", "Yeni EHS-SA/LA/PA polarizasyon zinciri")],
    param=[("Platform", "Jet, gövde içi dağıtık (TBR: savaş uçağı sınıfı)", "MALE'de bilgi sütunu R; jet için saklanmıştı"),
           ("Anten", "CAES/Frontgrade 127RH1, doğrusal, ±45° eğik", "7–18 GHz; 5–8 dBi; E 30° / H 60°; WRD650; 0,43 kg"),
           ("Polarizasyon", "Doğrusal, ±45° eğik montaj", "H/V radara 3 dB; 45° yatışta dik polarizasyona sıfır"),
           ("Ek parça", "4 × WRD650–koaks adaptör ≥ 950 W", "0,2 dB, TBR"),
           ("Anten yönleri", "30° / 150° / 210° / 330°", "Burun/kuyruk aralığı 60°, yanlar 120°")])


PF_AC = 0.95  # J4 MPM giriş güç faktörü (TBR)
UKA = ("Kullanıcı kararı (2026-11-30): MPM 115/200 VAC 3 faz 400 Hz'ten beslenir; platform belli değil, 4. nesil jet uçağı uyumlu "
       "(4. nesil jet uçağı: 115/200 VAC 3 faz 400 Hz ana bara ve 28 VDC; 270 VDC yok)")


def j4_ek(v, m, o):
    """J4 (gövde içi): sistem seviyesinde iki bara (MPM 115/200 VAC 3 faz, diğerleri 28 VDC), kapsama notu."""
    v.set("EHS-SA-021", deger="28 VDC + 115/200 VAC 3 faz 400 Hz, MIL-STD-704F",
          metin="EH sistemi, MIL-STD-704F uyumlu 28 VDC ve 115/200 VAC 3 faz 400 Hz baralarıyla beslenebilmelidir: MPM 115/200 "
                "VAC 3 fazdan, diğer LRU'lar 28 VDC'den. Arayüz 4. nesil jet uçağı elektrik sistemiyle uyumlu olmalıdır (270 VDC "
                "kullanılmaz).")
    v.note("EHS-SA-021", UKA)
    v.rep("EHS-SA-022", "28 VDC baradan", "platform baralarından (28 VDC + 115/200 VAC 3 faz)", alan=("metin",))
    v.set("EHS-LA-022", deger="28 VDC + 115/200 VAC 3 faz",
          metin="Güç Yönetimi (LC-07), MIL-STD-704F 28 VDC gücü tüm LC'lere, 115/200 VAC 3 faz 400 Hz gücü LC-03'e korumalı "
                "olarak dağıtmalıdır.")
    v.rep("EHS-PA-038", "MIL-STD-704F 28 VDC gücü korumalı olarak dağıtmalı;",
          f"MIL-STD-704F 28 VDC gücü korumalı olarak dağıtmalı, MPM için 115/200 VAC 3 faz kontaktör/SSPC kanalı (≥ 15 A/faz, "
          f"TBR) içermeli;", alan=("metin",))
    v.model("PA_Bilesenler", "PC-07", E="Platform 28 VDC ve 115/200 VAC 3 faz 400 Hz baraları; tüm PC'ler (28 VDC), PC-03 MPM "
                                        "(115 VAC 3 faz kontaktör/SSPC kanalı), PC-01 RWR-GY (veri), platform 'EH güç kes' ayrığı")
    v.model("LA_Fonksiyonlar", "LF-09", C="28 VDC (tüm LC'ler) ve 115/200 VAC 3 faz (LC-03) primer gücün kanal bazında "
                                          "koruması, dağıtımı, sıralaması, izlenmesi ve uzaktan kontrolü")
    v.note("EHS-SA-003", f"Geniş hüzmeyle bant içinde azimutun ≈ %{100 * m['covin_min']:.0f}–{100 * m['covin_max']:.0f}'i "
                         f"≥ 23 dBW, El ±30° kenarında ≈ {tr(m['elmin_erp'])} dBW (AS-48461 ile %22–35 ve ≈ 0 dBW).")


def mpm_ac(v, kod, A, m, o):
    """MPM 115/200 VAC 3 faz 400 Hz girişli (4. nesil jet uçağı uyumlu): MPM-SA…ALT, MPM PA modeli, güç bütçesi (J4, JP4)."""
    lim = o["dclim"]
    ifaz = lim / (math.sqrt(3) * 200 * PF_AC)
    ipk = 2 * ifaz * math.sqrt(2)
    pfc = math.ceil(lim * (1 - A["acfe"]) / 5) * 5
    eta = round(A["acfe"] * 100)
    i28 = lim / 28
    kt = A.get("k_twt", f"K-{kod}-04")
    v.rep("EHS-PA-013", "28 VDC MIL-STD-704F ile çalışmalı",
          f"MIL-STD-704F 115/200 VAC 3 faz 400 Hz ile çalışmalı (güç faktörü ≥ {tr(PF_AC, 2)}, TBR)", alan=("metin",))
    v.rep("EHS-PA-013", "tüketmelidir.", "tüketmelidir (gerçek güç).", alan=("metin",))
    # --- MPM-SA
    v.set("MPM-SA-027", deger="115/200 VAC 3 faz 400 Hz",
          metin=f"MPM, MIL-STD-704F 115/200 VAC 3 faz 400 Hz primer güçle (normal, anormal ve acil durum limitleri) "
                f"çalışacak; güç faktörü ≥ {tr(PF_AC, 2)} (TBR) olacaktır.")
    v.note("MPM-SA-027", f"28 VDC'de ≈ {tr(i28, 0)} A gerekirdi; 115/200 VAC 3 fazda ≈ {tr(ifaz)} A/faz.", acik=kt)
    v.rep("MPM-SA-028", "MPM DC giriş gücü", "MPM giriş gücü (115 VAC, gerçek güç)", alan=("metin",))
    v.rep("MPM-SA-086", "28 VDC girişinin ani kesilmesinde", "115/200 VAC girişinin (bir veya daha çok fazın) ani kesilmesinde")
    v.set("MPM-SA-087", deger=f"≤ {tr(ipk, 0)} A tepe/faz; ≤ 10 ms",
          metin=f"MPM'in açılış ani akımı faz başına tepe değeri ≤ {tr(ipk, 0)} A (≈ 2× nominal tepe, TBR) ve nominal akıma "
                f"oturma süresi ≤ 10 ms (TBR) olacaktır.")
    # --- MPM-LA / PA
    v.set("MPM-LA-029", deger="115/200 VAC 3 faz",
          metin="MLC-04, MIL-STD-704F 115/200 VAC 3 faz 400 Hz normal, anormal ve acil limitlerinde çalışmalı, güç faktörünü "
                "düzeltmeli ve ani akımı sınırlamalıdır.")
    v.set("MPM-LA-082", deger=f"≤ {tr(ipk, 0)} A/faz; ≤ 10 ms",
          metin=f"MLC-04 açılış ani akımını faz başına ≤ {tr(ipk, 0)} A tepe ve ≤ 10 ms oturma süresiyle sınırlamalıdır.")
    v.set("MPM-PA-031", deger="704F AC; ≤ 2× nominal",
          metin="MPC-04, MIL-STD-704F 115/200 VAC 3 faz 400 Hz normal/anormal/acil limitlerinde çalışmalı; ani akımı ≤ 2× "
                "nominal tepe akımla sınırlamalıdır.")
    v.rep("MPM-PA-033", "MPC-04 hold-up kondansatörü", "MPC-04 hold-up kondansatörü (PFC çıkış barasında)")
    v.rep("MPM-PA-056", "MPC-04 (28 VDC)", "MPC-04 (115/200 VAC 3 faz)")
    v.set("MPM-PA-082", deger=f"≤ {tr(ipk, 0)} A/faz; ≤ 10 ms",
          metin=f"MPC-04 ani akım elemanı açılışta faz başına ≤ {tr(ipk, 0)} A tepe ve ≤ 10 ms oturma süresi sağlamalıdır.")
    # --- ALT (MPC-04 giriş bölümü)
    v.set("ALT-LV-001", deger="704F AC",
          metin="Giriş bölümü MIL-STD-704F 115/200 VAC 3 faz 400 Hz normal, anormal ve acil durum geçişlerinde hasarsız "
                "çalışmalı; faz kaybına ve ters faz sırasına hasarsız dayanmalıdır.")
    v.set("ALT-LV-002", deger=f"≤ {tr(ipk, 0)} A/faz",
          metin=f"Açılışta ani akım faz başına ≤ 2 × nominal tepe (≈ {tr(ipk, 0)} A; {lim} W / (√3 · 200 V · {tr(PF_AC, 2)}) "
                f"≈ {tr(ifaz)} A rms) ile sınırlanmalıdır.")
    v.set("ALT-LV-004", deger="≥ 1,25 J; ≥ 12 µF @ 650 V",
          metin="Hold-up bankı PFC çıkış barasında (≈ 650 V, TBR) 650 V'tan 450 V'a kadar ≥ 1,25 J kullanılabilir enerji "
                "(≈ ≥ 12 µF) sağlamalı; kesintide yalnız kontrol beslemeleri tutulmalı, HV ve SSPA beslemesi kesilmelidir.")
    v.set("ALT-LV-005", deger=f"≥ %{eta}; ≤ {pfc} W",
          metin=f"EMI filtresi, ani akım elemanı ve 3 faz PFC doğrultucunun toplam kaybı {lim} W yayın giriş gücünde ≤ {pfc} W "
                f"olmalıdır (verim ≥ %{eta}, TBR).")
    v.rep("ALT-LV-015", "28 VDC giriş pinleri", "115/200 VAC giriş pinleri")
    v.rep("ALT-LV-016", "28 VDC girişi", "115/200 VAC girişi")
    v.set("ALT-LV-020", deger="< 100 V rms; faz kaybı; ≤ 100 µs",
          metin="MPC-04 EPC Giriş/LV: herhangi bir faz gerilimi < 100 V rms (TBR) olduğunda veya faz kaybında ≤ 100 µs içinde "
                "'giriş kaybı' kesmesi üretmeli; HV inverter durdurma ve SSPA beslemesi kesme komutlarını vermelidir.")
    v.set("ALT-LV-021", deger=f"≤ {tr(ipk, 0)} A/faz; ≤ 10 ms",
          metin=f"MPC-04 EPC Giriş/LV: Soft-start, 704F normal ve anormal gerilim aralığında faz başına tepe akımı ≤ "
                f"{tr(ipk, 0)} A ve nominale oturma süresini ≤ 10 ms tutmalıdır.")
    v.add("ALT", "3 faz PFC doğrultucu ve güç kalitesi",
          f"MPC-04 EPC Giriş/LV: 115/200 VAC 3 faz 400 Hz girişi aktif güç faktörü düzeltmeli doğrultucuyla (≈ 650 V DC bara, "
          f"TBR) EPC'ye vermeli; tam yükte güç faktörü ≥ {tr(PF_AC, 2)}, faz akımı dengesizliği ≤ %5 (TBR) olmalı; akım "
          f"harmonikleri platform ICD'sine (TBR; referans RTCA DO-160 Bölüm 16) uymalıdır.",
          "AC girişli MPM (kullanıcı kararı, 4. nesil jet uçağı uyumlu)", "MPM-PA-031", "MPC-04 EPC Giriş/LV", "T",
          f"PF ≥ {tr(PF_AC, 2)}; ≤ %5", notu=UKA, prefix="ALT-LV", kg=f"Jet {kod}: AC giriş")
    # --- Arcadia model: konvansiyonel TWT ve AC girişli EPC (MPM PA ve alt bileşenler), sistem PA/LA güç arayüzü
    hepsi = ["EHS-SA", "EHS-LA", "EHS-PA", "MPM-SA", "MPM-LA", "MPM-PA", "ALT"]
    v.toplu(hepsi, "tahsis", "Mini-TWT", "Konvansiyonel TWT")
    v.toplu(["ALT"], "metin", "MPC-02 Mini-TWT:", "MPC-02 Konvansiyonel TWT:")
    v.rep("MPM-SA-040", "Mini-TWT katot ömrü", "TWT katot ömrü", alan=("metin",))
    mp = "MPM_PA_Bilesenler"
    v.model(mp, "MPC-02", B=f"Konvansiyonel TWT (≈ {round(m['pamp'])} W, TBR)", D="Satın alınan bileşen (kritik, uzun tedarik)",
            E=f"Gridli, PPM veya solenoid odaklı (TBR), harmonik bastırmalı helix, çok kademeli kolektör; ayrı EPC ({kt})")
    v.model(mp, "MPC-04", E="MIL-STD-704F AC EMI filtresi, 3 faz aktif PFC doğrultucu (≈ 650 V DC bara, TBR), inrush "
                            "sınırlayıcı, hold-up kondansatörü (DC barada), LV DC/DC",
            F="115/200 VAC 3 faz 400 Hz (dış), MPC-05, MPC-01, MPC-06")
    v.sayfa_rep("MPM_PA_Bilesenler", "Mini-TWT", "Konvansiyonel TWT")
    al = "ALT_Bilesenler"
    v.model(al, "SC-LV-01", C="EMI filtresi (3 faz AC, diferansiyel + ortak mod)")
    v.model(al, "SC-LV-02", D="Ani akım, faz kaybı ve ters faz sırası, aşırı gerilim")
    v.model(al, "SC-LV-03", C="Hold-up kondansatör bankı (PFC çıkış barasında, ≈ 650 V)")
    v.model_ekle(al, ["SC-LV-07", "MPC-04", "3 faz aktif PFC doğrultucu", "115/200 VAC → ≈ 650 V DC bara, güç faktörü düzeltme",
                      f"Verim ≥ %{eta}, PF ≥ {tr(PF_AC, 2)}, akım harmonikleri, faz dengesizliği"])
    for r in v.rows:
        if r[0] == "ALT-LV-022":
            r[6] = "MPC-04 EPC Giriş/LV: SC-LV-07"
    v.model("PA_Bilesenler", "PC-03", B="MPM (SSPA + konvansiyonel TWT + EPC; 115/200 VAC 3 faz girişli)")
    v.model("MPM_Aktorler", "ACT-03", B="Platform AC Güç Barası",
            D="MIL-STD-704F 115/200 VAC 3 faz 400 Hz (4. nesil jet uçağı uyumlu)" + (", pylon umbilikali üzerinden" if A.get("pod") else ""))
    # --- güç bütçesi sayfası: 3 faz akım
    g = "Guc_Butcesi"
    v.hucre(g, "A13", "Primer bara: 115/200 VAC 3 faz 400 Hz — eşdeğer √3 · V_LL · PF")
    v.hucre(g, "B13", f"=SQRT(3)*200*{PF_AC}")
    v.hucre(g, "C13", "V")
    v.hucre(g, "D13", f"{v.etiket}: MIL-STD-704F AC; PF {tr(PF_AC, 2)} (TBR); 4. nesil jet uçağı uyumlu")
    v.hucre(g, "A24", "Faz akımı (yayın, rms)")
    v.hucre(g, "A19", "TWT+EPC giriş gücü (gereksinim Pout'ta, 0,5 dB çıkış kaybı ve PFC kaybı dahil)")
    v.hucre(g, "B19", f"=B7*10^(0.5/10)/(B8*B9)/{A['acfe']}")


def jet_donusumu(v, kod, kutup=True, pod=False, ac=False):
    """Jet ortamı (tüm jet varyantlarında ortak): irtifa, sıcaklık, titreşim, ivme, görev süresi, platform adı."""
    # platform adı
    v.toplu(["EHS-SA", "EHS-LA", "EHS-PA"], "metin", "İHA'nın", "uçağın")
    v.toplu(["EHS-SA", "EHS-LA", "EHS-PA"], "metin", "İHA ", "uçak ")
    v.rep("EHS-SA-006", "MALE operasyon zarfında", "jet operasyon zarfında")
    v.rep("EHS-SA-060", "gövde, kanat ve pervane gölgelemesi", "gövde, kanat, kuyruk ve dış yük gölgelemesi")
    # irtifa ve sıcaklık
    v.rep("EHS-SA-024", "[30.000 ft TBR]", "[50.000 ft TBR]")
    v.set("EHS-SA-024", deger="0–50.000 ft (TBR)")
    v.note("EHS-SA-024", UKJ)
    v.rep("EHS-SA-025", "[−54 °C ile +55 °C, TBR] ortam", "[−54 °C ile +71 °C, TBR] ortam")
    v.note("EHS-SA-025", "Jet: yüksek hızda kinetik ısınma ve sıcak gün yer bekleme koşulu nedeniyle +71 °C (TBR).", acik="K-J-03")
    for rid in ("EHS-LA-025", "EHS-PA-016", "EHS-PA-041"):
        v.rep(rid, "0–30.000 ft", "0–50.000 ft")
    for rid in ("EHS-LA-025", "EHS-PA-041"):
        v.rep(rid, "−54…+55 °C", "−54…+71 °C")
    # görev süresi
    v.rep("EHS-SA-007", "en az 24 saatlik", "en az 8 saatlik (TBR)", alan=("metin",))
    v.set("EHS-SA-007", deger="≥ 8 saat (TBR)")
    v.note("EHS-SA-007", "Jet görevi (havada ikmal dahil) MALE'den kısa; 24 → 8 saat (TBR).")
    v.rep("EHS-LA-008", "en az 24 saatlik", "en az 8 saatlik", alan=("metin",))
    v.set("EHS-LA-008", deger="≥ 8 saat")
    for rid in ("EHS-PA-016", "EHS-PA-041"):
        v.rep(rid, "24 saatlik görev", "8 saatlik görev")
    # soğutma
    if not pod:
        v.rep("EHS-SA-026", "uçak ortam kontrol sisteminden (ECS)", "uçak ortam kontrol sisteminden (ECS, avionik soğutma havası)")
        v.note("EHS-SA-026", "Jet ECS hava giriş sıcaklığı ve debisi platforma bağlı; sıvı (PAO) soğutma seçeneği.", acik="K-J-03")
    # titreşim ve ivme
    v.rep("EHS-SA-027", "(pervaneli uçak titreşim kategorisi)", "(jet uçak titreşim kategorisi, Kategori 12, TBR)")
    v.note("EHS-SA-027", "Top yerleşimine göre MIL-STD-810H 519.8 (top atışı titreşimi) eklenebilir.", acik="K-J-02")
    v.rep("EHS-PA-056", "(her eksen 3 g, TBR)", "(her eksen 9 g, TBR)")
    v.rep("EHS-PA-056", "(her eksen 4,5 g, TBR)", "(her eksen 13,5 g, TBR)")
    v.rep("MPM-SA-050", "(3 g, TBR)", "(9 g, TBR)")
    v.rep("MPM-SA-050", "(4,5 g, TBR)", "(13,5 g, TBR)")
    v.note("MPM-SA-050", "9 g'de TWT ışın odaklaması ve helix akımı ALT-TWT-020 ile doğrulanmalı.", acik="K-J-02")
    v.rep("ALT-TWT-020", "3 g operasyonel ivmede", "9 g operasyonel ivmede", alan=("metin",))
    v.rep("ALT-TWT-020", "3 g;", "9 g;", alan=("deger",))
    for rid in ("ALT-CHS-015", "ALT-EPC-019"):
        v.rep(rid, "4,5 g", "13,5 g")
    v.set("MPM-SA-032", baslik="Jet irtifa")
    for rid in ("MPM-SA-033", "MPM-SA-034", "MPM-SA-035"):
        v.set(rid, baslik="Jet ortam")
    v.rep("MPM-SA-034", "MALE pervaneli platform titreşim profilinde (MIL-STD-810H Yöntem 514.8, Kategori 13 — pervaneli "
                        "uçak, uyarlanmış)", "jet platform titreşim profilinde (MIL-STD-810H Yöntem 514.8, Kategori 12 — jet "
                                             "uçak, uyarlanmış)")
    for rid in ("MPM-LA-035", "MPM-PA-037", "ALT-TWT-015"):
        v.rep(rid, "Kat. 13", "Kat. 12")
    v.rep("ALT-CHS-004", "ve pervane geçiş frekansı harmoniklerinden uzak tutulmalıdır",
          "ve jet titreşim profilinin (Kat. 12) tepe bölgelerinden uzak tutulmalıdır")
    v.note("MPM-SA-032", "Jet tavanı ≈ 50.000 ft (TBR); 55.000 ft sınırı korunur.")
    # polarizasyon zinciri (gerçek antenli varyantlar)
    if kutup:
        n = v.toplu(["EHS-SA"], "metin", "±30° yatış zarfında", f"±{YATIS}° yatış zarfında (TBR)")
        v.toplu(["EHS-SA"], "deger", "yatış ±30°", f"yatış ±{YATIS}° (TBR)")
        assert n == 1, n
    # platforma bağlı diğer gereksinimler: değer korunur, jet etkisi not edilir
    v.note("EHS-SA-013", "İnsanlı jette YKİ veri bağı yerine kokpit kontrol arayüzü; insansız jette (UCAV) aynen kalır.",
           acik="K-J-01")
    if not (pod or ac):
        v.note("EHS-SA-021", "Jette 28 VDC ve 115 VAC 400 Hz baraları var; 28 VDC korunur.")
    v.note("EHS-SA-028", "Jet çevre profilinde (titreşim, sıcaklık) MTBF tahmini yeniden yapılmalı.", acik="K-J-01")
    v.note("EHS-SA-057", "Jet kurban alıcı listesi (ateş kontrol radarı, IFF, TACAN, veri bağı) platformla güncellenmeli.",
           acik="K-J-04")
    if not pod:
        v.note("EHS-SA-060", "Jette antenler arası mesafe MALE'den kısa; Kosit_Butcesi izolasyonları yeniden hesaplanmalı.",
               acik="K-J-04")
    v.sayfa_rep("MPM_Aktorler", "MALE İHA güç bütçesi kısıtlı", "Jet güç bütçesi (28 VDC; 115 VAC mevcut)")
    v.sayfa_rep("MPM_Aktorler", "Pervaneli MALE titreşim spektrumu", "Jet titreşim spektrumu (514.8 Kat. 12) ve 9 g ivme")
    # Arcadia model sayfaları: OA (platform, aktörler, senaryolar), LA/PA arayüzleri
    for sh in ("OA_Varliklar", "OA_Kabiliyetler", "OA_Faaliyetler", "OA_Senaryolar"):
        v.sayfa_rep(sh, "İHA'mız", "uçağımız (jet)")
        v.sayfa_rep(sh, "İHA'lar", "uçaklar")
        v.sayfa_rep(sh, "İHA", "uçak")
    v.model("OA_Varliklar", "OE-01", C="Görevi icra eden, korunan platform (jet; insanlı veya insansız, TBR K-J-01)")
    v.model("OA_Varliklar", "OE-02", B="Pilot / görev bilgisayarı (insansız jette YKİ / operatör)")
    v.model_rep("OA_Kabiliyetler", "Operatör kontrolünde", "Pilot / operatör kontrolünde")
    v.model("OA_Senaryolar", "OS-05", B="YKİ ile veri bağı kaybı (yalnız insansız jet; insanlıda pilot kontrolü sürer)")
    v.model("OA_Senaryolar", "OS-06", B="Yüksek irtifa / yüksek hızda karıştırma (jet zarfı: 50.000 ft, +71 °C, TBR)")
    v.model_ekle("OA_Senaryolar", ["OS-11", f"Manevra sırasında karıştırma (±{YATIS}° yatış, 9 g; jet)", "OA-04, OA-10",
                                   "Polarizasyon kaybı yatışa bağlı (eğik doğrusal antende sıfıra düşebilir); 9 g'de TWT "
                                   "odaklaması ve helix akımı (K-J-02)"])
    v.sayfa_rep("OA_Modlar", "YKİ komutu", "pilot / YKİ komutu")
    v.model_rep("PA_Bilesenler", "İHA görev bilgisayarı / YKİ", "uçak görev bilgisayarı (insansızda YKİ)")
    if not pod:
        v.model("PA_Bilesenler", "PC-08", E="Uçak ECS (avionik soğutma havası; sıvı PAO seçeneği K-J-03), tüm LRU'lar")
        v.model("PA_Bilesenler", "PC-09", D="Gövde antenleri (jet gövdesine gömülü, K-J-04)")
        v.model("PA_Bilesenler", "PC-10", D="Gövde antenleri (jet gövdesine gömülü, K-J-04)")
        v.model("MPM_Aktorler", "ACT-04", B="Soğutma Ortamı (jet ECS avionik soğutma havası; sıvı PAO seçeneği)",
                F="Jet ECS hava sıcaklığı ve debisi platforma bağlı (K-J-03)")
    v.model("MPM_Aktorler", "ACT-03", D="MIL-STD-704F 28 VDC (4. nesil jet uçağı: 28 VDC ve 115/200 VAC 3 faz 400 Hz mevcut; 270 VDC yok)")
    # kapsam sütunu: MALE'ye özgü → jet'e özgü
    hepsi = ["EHS-SA", "EHS-LA", "EHS-PA", "MPM-SA", "MPM-LA", "MPM-PA", "ALT"]
    v.toplu(hepsi, "kapsam", "MALE'ye özgü", "Jet'e özgü")
    v.toplu(hepsi, "kgerekce", "MALE'ye özgü", "jet'e özgü")
    for rid, kg in (("EHS-SA-006", "OS-06 jet operasyon zarfı"), ("EHS-SA-007", "Jet görev süresi (8 h, TBR)"),
                    ("EHS-SA-024", "Jet operasyon irtifası"), ("EHS-SA-025", "Jet sıcaklık zarfı"),
                    ("EHS-SA-026", "Jet pod soğutması (ram hava + fan)" if pod else "Jet ECS soğutması"),
                    ("EHS-SA-027", "Jet harici yük titreşimi, jet ivmeleri (9 g)" if pod else
                     "Jet uçak titreşimi (Kat. 12), jet ivmeleri (9 g)"),
                    ("EHS-SA-013", "İnsansız platform: YKİ veri bağı kaybı (insanlı jette kokpit)")):
        v.set(rid, kgerekce=kg)
    v.toplu(hepsi, "kgerekce", "MALE", "jet")
    # gerekçe sütunu: MALE/İHA gerekçeleri jete
    for eski, yeni in (("MALE dayanımı (24 saat ve üzeri)", "Jet görev süresi (havada ikmalle, TBR)"),
                       ("MALE dayanımı", "Jet görev süresi"), ("İHA elektrik sistemi", "Uçak elektrik sistemi"),
                       ("İHA güç bütçesi", "Uçak güç bütçesi"), ("MALE operasyon zarfı", "Jet operasyon zarfı"),
                       ("MALE çevre koşulları (yerde sıcak, irtifada soğuk)",
                        "Jet çevre koşulları (yerde sıcak, kinetik ısınma, irtifada soğuk)"),
                       ("Kompozit gövdeli İHA'da", "Kompozit veya metal gövdeli uçakta"),
                       ("İHA paketinin", "uçak paketinin"), ("MALE ortamı", "Jet ortamı"),
                       ("MALE platform DC barası (270 VDC alternatifi TBR).",
                        "Jet platform 28 VDC barası (4. nesil jet uçağı: 115/200 VAC 3 faz da mevcut; 270 VDC yok)."),
                       ("MALE tavan irtifası", "Jet tavan irtifası (≈ 50.000 ft)"),
                       ("MALE faydalı yük kütle bütçesi.", "Jet faydalı yük / istasyon kütle bütçesi."),
                       ("MALE", "jet"), ("İHA'", "uçağ'"), ("İHA", "uçak")):
        v.toplu(hepsi, "gerekce", eski, yeni)
    # açık kararlar
    v.kk("K-J-01", "Jet platformu ve ortam değerleri",
         "Platform belli değil (savaş uçağı sınıfı varsayıldı). İrtifa 50.000 ft, ortam +71 °C, 514.8 Kat. 12, 513.8 9 g / "
         "13,5 g, görev 8 saat: hepsi TBR.", "(a) Platform seçilince ortam ICD'siyle kesinleştir. (b) Zarf değerlerini koru.",
         "EHS-SA-006/007/024/025/027, EHS-PA-016/041/056, MPM-SA-032…035/050")
    v.kk("K-J-02", "Yüksek ivme ve titreşimde TWT",
         "9 g operasyonel ivmede mini-TWT ışın odaklaması ve helix akımı; jet titreşiminde faz modülasyonu ≤ 2° rms. Top "
         "atışı titreşimi (519.8) yerleşime bağlı.", "(a) Üretici 9 g verisi iste. (b) TWT'yi titreşim izolatörüyle monte et. "
         "(c) Kritik eksende ivmeyi sınırlayan yerleşim.", "MPM-SA-034, MPM-SA-050, ALT-TWT-015, ALT-TWT-020")
    if pod:
        v.kk("K-J-03", "Jet pod soğutması ve sıcak ortam",
             "Jet hızında ram hava debisi bol, ama yüksek Mach'ta toplam sıcaklık artar (M 0,9 deniz seviyesinde ≈ +35 °C); "
             "ortam +71 °C ile MPM taban plakasını (+71 °C) zorlar. Yerde ve taksi sırasında yalnız fan.",
             "(a) Ram hava + fan, yerde ışıma süresi sınırı. (b) Pod içi sıvı döngü + yüzey ısı değiştiricisi. "
             "(c) Yüksek Mach'ta güç sınırlaması (foldback).", "EHS-SA-025, EHS-SA-026, MPM-SA-033, MPM-PA-045")
        v.kk("K-J-04", "Kurban alıcılar ve pod–platform izolasyonu (jet)",
             "Jet kurban alıcıları (ateş kontrol radarı, IFF, TACAN, veri bağı) ve pod antenleri ile platform antenleri "
             "arasındaki izolasyon platform ve istasyon seçimine bağlı.",
             "(a) İstasyon seçimiyle Kosit_Butcesi'ni yeniden hesapla. (b) Korunan frekans listesi ve susturma.",
             "EHS-SA-057, EHS-SA-060")
    else:
        v.kk("K-J-03", "Jet soğutması ve sıcak ortam",
             "Jet ECS avionik havası debisi ve giriş sıcaklığı platforma bağlı; ortam +71 °C ve kinetik ısınma MPM taban "
             "plakasını (+71 °C) zorlar. MPM ısısı EHS-PA-021'de.", "(a) ECS ICD'siyle hava koşulunu kesinleştir. (b) Sıvı "
             "(PAO) soğuk plaka. (c) Sıcak koşulda ışıma süresini sınırla.", "EHS-SA-025, EHS-SA-026, MPM-SA-033, MPM-PA-045")
        v.kk("K-J-04", "Anten entegrasyonu (jet gövdesi)",
             "TX antenleri gövde yüzeyinde radomlu yuvalara gömülü olmalı; sürüklenme, RCS ve yapısal kesit etkisi. Gerçek "
             "antenlerde (AS-48461-07, 2 kg) boyut sorunu; geniş hüzme için 127RH1 bilgi amaçlı aday (Anten_Trade).",
             "(a) Gömülü radomlu yuva. (b) Konformal anten. (c) Kanat ucu / dikey kuyruk yerleşimi.",
             "EHS-SA-060, EHS-PA-036, EHS-PA-098")
    v.rehber(f"{v.etiket}: jet platformu ({'harici yük pod' if pod else 'gövde içi dağıtık'}). Ortam değerleri savaş uçağı "
             f"sınıfı için TBR (K-J-01…04).")


# ======================================================================== jet pod'ları: JP1 (J1 anteni), JP4 (J4 anteni, 127RH1)
UKJP = ("Kullanıcı kararı (2026-11-30): jete takılan pod; ön ve arkada 1'er TX anten, RWR MALE pod'daki gibi sınırlı (ön/arka "
        "sektör); JP1 = J1 anteni, JP4 = J4 anteni; pylon 4. nesil jet uçağı uyumlu 115/200 VAC 3 faz")
JET_DOSYA.update(JP1="Ucak/JP1_Pod_QuadRidge_Jet.xlsx", JP4="Ucak/JP4_Pod_127RH1_Jet.xlsx")


def _jet_pod(jp, anten):
    import copy as _c
    A = _c.deepcopy(ANT["P"])
    m = M[jp]
    kb = koni_bilgi(jp)
    koni = math.floor(kb["th_min"][0])
    kp = f"K-{jp}-"
    sysdc = sistem_dc(jp, m["dc"])
    ifaz = sysdc / (math.sqrt(3) * 200 * PF_AC)
    conv = pv("conv", jp)
    isi = m["heat"] + pv("dcoth", jp) + (pv("dcoth", jp) + (0 if pv("acfe", jp) < 1 else m["dc"])) * (1 / conv - 1)
    A.update(dosya=JET_DOSYA[jp], jet=True, pylon="AC", koni=koni, mlim_sys=GV["mlim"],
             baslik=f"Jet pod: burun ve kuyrukta 1'er {anten} (±45° eğik), SPDT, 115/200 VAC 3 faz pylon (4. nesil jet uçağı uyumlu), "
                    f"ram hava + fan",
             konsept=f"ön/arka koni (±{koni}°, TBR), yan sektörlerde karıştırma yok",
             ozet_ek=f"Jete takılan pod: tek LRU (iç LRM'ler). Kapsama {kp}01, kütle {kp}02, soğutma {kp}03, pylon gücü {kp}04, "
                     f"radom {kp}05.",
             kapsama_par=("Kapsama (≥ 23 dBW)", f"ön/arka koni ±{koni}° ({tr(kb['th_lo'][1], 0)} GHz'te ≈ "
                                                 f"±{tr(kb['th_lo'][0], 0)}°)", "yan sektörler kapsanmaz (kullanıcı kararı)"),
             notlar=[("EHS-SA-004", "Pod: eş zamanlı tehditler ön ve arka koniler arasında SPDT ile µs düzeyinde zaman "
                                    "paylaşımıyla karıştırılır; koni dışındaki tehditler karıştırılamaz.", kp + "01")])
    A["kk"] = [
        (kp + "01", "Jet pod kapsaması: yalnız ön ve arka koni",
         f"≥ 23 dBW yalnız boresight ±{koni}° ({tr(kb['th_min'][1], 0)} GHz'te ≈ ±{tr(kb['th_min'][0])}°, "
         f"{tr(kb['th_lo'][1], 0)} GHz'te ≈ ±{tr(kb['th_lo'][0])}°) koniler içinde (azimutun ≈ "
         f"%{100 * m['covin_min']:.0f}–{100 * m['covin_max']:.0f}'i); yan sektörlerde karıştırma yok. RWR yalnız ön/arka ±60° "
         f"(TBR), yön sektör düzeyinde. Manevra yapan jette tehdit koni dışına hızla çıkabilir. Kullanıcı kararı: jamming "
         f"öncelikli, RWR ikincil.",
         "(a) Kabul: angajman geometrisi tehdidi ön/arka koniye alır. (b) Pod yanlarına anten ekle. (c) Ön/arka anteni "
         "mekanik yönlendir.", "EHS-SA-003, EHS-SA-031, EHS-SA-072, EHS-LA-003, EHS-LA-030, EHS-LA-072, EHS-PA-045, EHS-PA-119, "
                              "EHS-PA-120"),
        (kp + "02", "Jet pod kütlesi ve askı",
         f"Pod kütlesi ≈ {tr(m['sysm'])} kg > 30 kg (EHS-SA-023, TBR; ≈ {tr(m['sysm'] - 30)} kg aşım). Kaynak: pod yapısı/radom/"
         f"soğutma ≈ 11 kg, güç modülü 3,5 kg, MPM ≈ {tr(PV['mmpm'][jp] + GV['mres'])} kg. Jet pylon kapasitesi MALE'den yüksek; "
         f"limit platformla teyit edilmeli (kullanıcı kararı: limit tüm varyantlarda 30 kg, aşım açık karar).",
         "(a) Platform pylon verisiyle limiti yeniden müzakere et. (b) Yapıyı kompozitle hafiflet. (c) RWR'yi platformda bırak.",
         "EHS-SA-023, yeni EHS-SA (harici yük), PA_Butceler §4"),
        (kp + "03", "Jet pod soğutması (ram hava + fan)",
         f"Işımada pod ısısı ≈ {round(isi, -1):.0f} W (MPM ≈ {round(m['heat'])} W dahil). Jet hızında ram hava bol, ama yüksek "
         f"Mach'ta toplam sıcaklık artar (M 0,9 deniz seviyesinde ≈ +35 °C); yerde ve taksi sırasında yalnız fan.",
         "(a) Ram hava + fan, yerde ışıma süresi sınırı. (b) Pod içi sıvı döngü + yüzey ısı değiştiricisi. (c) Yüksek Mach'ta "
         "güç sınırlaması (foldback).", "EHS-SA-026, EHS-LA-026, EHS-PA-021, EHS-PA-040"),
        (kp + "04", "Pylon güç arayüzü (4. nesil jet uçağı uyumlu)",
         f"Pod 115/200 VAC 3 faz 400 Hz pylon beslemesi (4. nesil jet uçağı: 115/200 VAC ve 28 VDC; 270 VDC yok). Işımada ≈ {sysdc:.0f} W → "
         f"≈ {tr(ifaz)} A/faz (PF {tr(PF_AC, 2)}); MIL-STD-1760 sınıf I primer AC ≈ 10 A/faz (TBR)."
         + (" MPM AC'den doğrudan (PFC'li), diğer LRM'ler pod güç modülünden 28 VDC." if pv("acfe", jp) < 1 else
            " Pod güç modülü 115 VAC 3 faz → 28 VDC; MPM 28 VDC iç baradan."),
         "(a) Kabul (4. nesil jet uçağı uyumlu). (b) Platformun 1760 sınıfını ve istasyon AC yük payını teyit et.",
         "EHS-SA-021, EHS-SA-022, EHS-LA-022, EHS-PA-038"),
        (kp + "05", "Radom ve anten yerleşimi",
         f"{anten} burun/kuyruk radomuna sığmalı; radom kaybı 18 GHz'te ≤ 0,5 dB (TBR) bütçede yok, 1 dB tasarım marjından "
         f"karşılanıyor. Pod içinde ön/arka TX–RX izolasyonu (≥ 85 dB) sağlanmalı; yüksek hızda radom yağmur erozyonu.",
         "(a) Radom kaybını ölç, marjdan düş. (b) Radom kaybı > 0,5 dB ise MPM gücünü artır.",
         "EHS-PA-036, EHS-SA-060, EHS-PA-108, PA_Butceler §1"),
        (kp + "06", "Eğik polarizasyon jet yatışında",
         f"±45° eğik montaj düz uçuşta H/V radara 3 dB; 45° yatışta dik polarizasyonlu radara ≥ 20 dB (pratikte sıfır).",
         "(a) Kabul. (b) H/V seçilebilir çift polarizasyonlu sürüm (anahtar ≥ 1,25 × MPM gücü).",
         "Yeni EHS-SA/LA/PA polarizasyon zinciri")]
    A["param"] = [("Platform", "Jet, harici yük pod (TBR: savaş uçağı sınıfı, 4. nesil jet uçağı uyumlu)", "Tek LRU, içinde LRM'ler"),
                  ("Anten", f"{anten}, ±45° eğik, 1 ön (burun) + 1 arka (kuyruk)", "J" + jp[2:] + " anteniyle aynı"),
                  ("RF yolu", "SPDT + kısa kablo", "≈ 0,8 dB"),
                  ("RWR", "2 anten (ön/arka), sektör düzeyinde yön", "İkincil görev (MALE pod'daki gibi)"),
                  ("Besleme / soğutma", "115/200 VAC 3 faz pylon (4. nesil jet uçağı uyumlu) → 28 VDC iç bara (%92); ram hava + fan",
                   "MPM AC'den doğrudan" if pv("acfe", jp) < 1 else "MPM 28 VDC iç baradan")]
    return A


ANT["JP1"] = _jet_pod("JP1", "AS-48461-07")
_j4 = ANT["J4"]
ANT["JP4"] = _jet_pod("JP4", "CAES/Frontgrade 127RH1")
ANT["JP4"].update(
    kisa="127RH1", akg=_j4["akg"], ekkg=0.2, path=800, anma=1000, mkg=11.6, hacim=8.0, acfe=_j4["acfe"],
    mpc=dict(twt=(4.0, 2.3), lv=(1.3, 0.8), epc=(3.0, 2.3), chs=(2.5, 1.9)), la_pol=_j4["la_pol"],
    pa_pol=(_j4["pa_pol"][0], _j4["pa_pol"][1].replace("≥ 950 W", "≥ 800 W"), _j4["pa_pol"][2].replace("≥ 950 W", "≥ 800 W")),
    pa_ad="CAES/Frontgrade 127RH1 EW hornu, WRD650–koaks adaptörlü (≥ 800 W), ±45° eğik", pol_kisa=_j4["pol_kisa"],
    k_twt="K-JP4-07", k_bant="K-JP4-08",
    cfg=[("CAES/Frontgrade 127RH1 EW hornu (±45° eğik montaj)", "Geniş hüzmeli ışıma, doğrusal polarizasyon",
          "5–8 dBi; E 30° / H 60°; güç TBR"),
         ("WRD650 dalga kılavuzu – koaks adaptörü", "MPM koaks hattından anten dalga kılavuzuna geçiş", "≥ 800 W CW; 0,2 dB"),
         ("Döner montaj flanşı (45° adımlı, −5° depresyon)", "Eğik montaj ve depresyon açısı", "±45°; −5° (TBR)"),
         ("Radom (burun / kuyruk)", "Çevre koruması, aerodinamik", "≤ 0,5 dB @ 18 GHz (TBR)")],
    pa036=("Ön ve arka TX antenleri pod burun ve kuyruk radomlarına, boresight azimutta 0° ve 180°, elevasyonda −5° (TBR) "
           "olacak şekilde yerleşmeli; doğrusal polarizasyonlu geniş hüzmeli EW hornu (CAES/Frontgrade 127RH1 sınıfı) ±45° eğik "
           "kullanılmalı: 7–18 GHz'te kazanç ≥ 5 dBi (7 GHz) … 8 dBi (18 GHz), 3 dB hüzme E 30° / H 60°; VSWR ≤ 2,5:1; ≥ 800 W "
           "CW (TBR, üretici verisi yayımlanmamış) taşımalıdır.", "≥ 5 dBi; 0°/180°, −5° (TBR); ≥ 800 W (TBR)"))
ANT["JP4"]["kk"] += [
    ("K-JP4-07", "Yüksek MPM gücü (635 W, konvansiyonel TWT)",
     f"5 dBi kazanç için MPM {M['JP4']['psel']} W, TWT ≈ {round(M['JP4']['pamp'])} W: mini-TWT sınıfının üstünde; MPM girişi "
     f"≈ {round(M['JP4']['dc'], -1):.0f} W (115/200 VAC 3 faz, PFC), ısı ≈ {round(M['JP4']['heat'], -1):.0f} W, kütle ≈ 11,6 kg "
     f"(TBR); sistem ≈ {sistem_dc('JP4', M['JP4']['dc']):.0f} W > 1050 W.",
     "(a) Sıvı soğutma. (b) Yüksek kazançlı anten (JP1). (c) Sistem güç limitini jet için yeniden müzakere et.",
     "EHS-PA-002/013/018/021, MPM-SA-002/027/028, EHS-SA-022"),
    ("K-JP4-08", "6–7 GHz bant boşluğu", "127RH1 bandı 7–18 GHz; EHS-SA-001 (6–18 GHz) 6–7 GHz'te sağlanmıyor.",
     "(a) 6–7 GHz için ek anten. (b) Üreticiden 6–18 GHz sürüm iste. (c) EHS-SA-001'i 7–18 GHz'e daralt.", "EHS-SA-001, EHS-PA-036"),
    ("K-JP4-09", "Anten güç taşıma ve WRD650 adaptörü",
     "127RH1'in güç taşıma değeri yayımlanmamış; kullanım ≈ 635 W CW, 50.000 ft'te dalga kılavuzu ve adaptörde "
     "korona/multipaction riski.", "(a) Üretici teyidi. (b) Basınçlandırılmış dalga kılavuzu. (c) Yüksek güç sürümü iste.",
     "EHS-PA-036, EHS-PA-033")]
ANT["JP4"]["param"][1] = ("Anten", "CAES/Frontgrade 127RH1, ±45° eğik, 1 ön + 1 arka; WRD650 adaptör",
                          "7–18 GHz; 5–8 dBi; E 30° / H 60°; J4 anteniyle aynı")


def uret_j0():
    v = Varyant("J0", "Jet (gövde içi): taban teorik 9 dBi anten, 4 sabit anten ±45°/±135°",
                "Taban tasarımın jet ortamına uyarlanması; anten, MPM (150 W) ve bütçeler tabanla aynı, yalnız ortam "
                "gereksinimleri değişir (K-J-01…04).")
    v.kaynak = "Varyant J0 (2026-11-30): jet ortamı"
    jet_donusumu(v, "J0", kutup=False)
    par = [("Platform", "Jet, gövde içi dağıtık (TBR: savaş uçağı sınıfı)", "Taban anten konfigürasyonu"),
           ("Anten", "Teorik 9 dBi, 90° × 45°, 4 adet ±45°/±135°", "Polarizasyon kaybı yok (taban varsayımı)"),
           ("MPM çıkışı", "150 W", "taban ile aynı"),
           ("Ortam", "0–50.000 ft; −54…+71 °C; 514.8 Kat. 12; 513.8 9 g / 13,5 g", "TBR (K-J-01)"),
           ("Görev süresi", "≥ 8 saat (TBR)", "MALE: 24 saat")]
    return v.kaydet(JET_DOSYA["J0"], par)


# ======================================================================== çalıştır
def uret(kod):
    A, m = ANT[kod], M[kod]
    P = m["psel"]
    ozet = (f"{A['baslik']}. Kapsama konsepti: {A.get('konsept', '4 sabit sektör (FR/FL/AR/AL)')}. Gereken MPM çıkışı {P} W "
            f"(taban 150 W). {m['tech']}. {A.get('ozet_ek', f'Kapsama açığı K-{kod}-01, sistem bütçeleri K-{kod}-02.')}")
    v = Varyant(kod, A["baslik"], ozet)
    o = twt_olcekle(v, kod, A, P)
    gercek_anten(v, kod, A, m, P, o["dclim"], o["mlim"], o["heat"], o["lin"])
    if A.get("jet"):
        v.kaynak = f"Varyant {kod} (2026-11-30): jet, {'pod, ' if A.get('pod') else ''}gerçek anten"
        jet_donusumu(v, kod, pod=A.get("pod", False), ac=bool(A.get("acfe")))
    if A.get("pod"):
        pod_donusumu(v, kod, A, m, P, o)
    if A.get("acfe"):
        mpm_ac(v, kod, A, m, o)
    if kod == "J4":
        j4_ek(v, m, o)
    if A["kisa"] == "127RH1":
        v.note("EHS-SA-001", "127RH1 bandı 7–18 GHz: 6–7 GHz sağlanmıyor.", acik=A["k_bant"])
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
    for k in (sys.argv[1:] or ["V1", "V2", "V3", "P", "J0", "J1", "J2", "J3", "J4", "JP1", "JP4"]):
        uret_j0() if k == "J0" else uret(k)
