"""Anten varyantları için ortak sayısal model (Anten_Trade.xlsx ve varyant betikleri aynı modeli kullanır)."""
import math

FREQS = [6, 6.5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
# Steatite QWH-SL-6.5-18-F-HG-R, veri sayfası grafiklerinden okundu (6,0 GHz üretici bandı dışında)
V3G = {6.5: 18.8, 7: 19.1, 8: 19.9, 9: 20.7, 10: 21.2, 11: 21.6, 12: 21.8, 13: 21.7, 14: 21.4, 15: 21.5,
       16: 21.6, 17: 21.4, 18: 21.7}
V3H = {6.5: 20.0, 7: 18.2, 8: 16.3, 9: 15.8, 10: 15.1, 11: 13.4, 12: 12.5, 13: 12.2, 14: 11.7, 15: 11.5,
       16: 11.2, 17: 11.3, 18: 11.1}
V3E = {6.5: 19.7, 7: 17.1, 8: 14.0, 9: 13.9, 10: 14.3, 11: 13.0, 12: 11.1, 13: 12.5, 14: 13.0, 15: 14.5,
       16: 15.7, 17: 16.2, 18: 16.4}
ENDP = {"AS": (2, 5, 60, 18, 18, 10)}  # L3Harris AS-48461: f1, G1, HPBW1, f2, G2, HPBW2
# CAES/Frontgrade 127RH1 (bilgi aracı listeleri): 7–18 GHz, 5–8 dBi, E 30°, H 60°, doğrusal, EW, VSWR 2,5:1, WRD650
# dalga kılavuzu arayüzü, 6,00 × 2,50 × 1,10 in, 15 oz. Güç taşıma yayımlanmamış. Kazanç uçları arası
# log-frekans interpolasyonu; hüzme frekansla sabit kabul edildi (TBR). ±45° eğik montajda hüzme elipsi 45° döner:
# asal düzlem kesitleri 1/sqrt(cos²45/60² + sin²45/30²) ≈ 37,9° (Az = El).
RH1 = dict(f1=7.0, g1=5.0, f2=18.0, g2=8.0, e=30.0, h=60.0)
RH1_ROT = 1 / math.sqrt(0.5 / RH1["h"] ** 2 + 0.5 / RH1["e"] ** 2)
# Anten yönleri (boresight, gövde eksenine göre). Taban K-05; varyantlar kullanıcı kararı 2026-11-29.
BORE = {"Taban": [45, 135, 225, 315], "V1": [30, 150, 210, 330], "V2": [30, 150, 210, 330], "V3": [30, 150, 210, 330],
        "R": [30, 150, 210, 330], "P": [0, 180]}


def araliklar(v):
    b = sorted(BORE[v])
    return [(b[(i + 1) % len(b)] - b[i]) % 360 for i in range(len(b))]

G_IN = [  # (anahtar, etiket, değer, birim, not)
    ("sec", "1) Ortak ERP zinciri ve kapsama", None, None, None),
    ("erp", "ERP gereksinimi, ana hüzme (EHS-SA-002)", 28, "dBW", "K-01 / K-05"),
    ("erpmin", "Kapsama içi minimum ERP, asal düzlemler (EHS-SA-031)", 23, "dBW", "K-06"),
    ("lline", "RF anahtar + kablo kaybı, 18 GHz (EHS-PA-033)", 1.5, "dB", "Taban PA_Butceler B7"),
    ("marj", "Tasarım marjı", 1, "dB", "Taban PA_Butceler B8"),
    ("nsec", "Sabit TX sektörü / anten sayısı (K-05)", 4, "adet", "FR/FL/AR/AL, boresight ±45° / ±135°"),
    ("half", "Kadran sınırı (boresight'tan açı)", "=180/{nsec}", "°", "360 / (2 · sektör sayısı)"),
    ("eledge", "Elevasyon kapsama kenarı (EHS-SA-003)", 30, "°", "El ±30°"),
    ("k", "Gauss hüzme sabiti: kayıp ≈ k·(θ/HPBW)²", 12, "dB", "Standart yaklaşım"),
    ("cap", "Gauss yaklaşımının kullanıldığı en büyük kayıp", 12, "dB", "≈ ana hüzme kenarı; ötesi kapsama sayılmaz"),
    ("floor", "Yan lob bölgesi kaybı (sınır/kenar ERP hesabında üst sınır)", 30, "dB", "Bilgi amaçlı"),
    ("sec", "2) MPM modeli (taban MPM_PA_Butceler §4)", None, None, None),
    ("lout", "MPM iç çıkış kaybı (MPC-03: kuplör + LPF)", 0.5, "dB", "K-07"),
    ("etwt", "TWT verimi (bant ortalaması, piyasa kalibrasyonu)", 0.33, "—", "Stellant M1225/M1229/M1231 besleme güçlerinden ηTWT·ηEPC ≈ 0,28–0,31 → ηTWT ≈ %33 (eski varsayım %40; taban gereksinimleri %40 ile)"),
    ("eepc", "EPC HV verimi", 0.88, "—", "Guc_Butcesi B9"),
    ("heat", "TWT ısıtıcı gücü", 8, "W", "MPM_PA_Butceler B34"),
    ("sspa", "SSPA sürücü DC (TWT'li mimari)", 15, "W", "Guc_Butcesi B10"),
    ("ctrl", "Kontrol kartı + LV kaybı", 12, "W", "MPM_PA_Butceler B38"),
    ("lin0", "Taban lineer mod kazancı (EHS-PA-106)", 56, "dB", "150 W'ta; varyantta 10·log(P/150) ile ölçeklenir"),
    ("sec", "3) Sistem bütçeleri (taban PA_Butceler §3–4, §7)", None, None, None),
    ("dcoth", "Diğer LRU'ların yayın DC'si (RWR 90 + Jammer 125 + Anahtar 10 + PDU 30)", 255, "W", "PA_Butceler B24:B28"),
    ("dclim", "Sistem yayın DC limiti (EHS-SA-022)", 1050, "W", "TBR; 800 → 1050 W kullanıcı kararı 2026-11-29: tüm varyantları kapsar (K-16)"),
    ("moth", "MPM ve TX antenleri dışındaki kütle", 20.0, "kg", "28,5 − 4,5 (MPM) − 4 × 1,0 (anten); PC-09/10 dahil"),
    ("mlim", "Sistem kütle limiti (EHS-SA-023)", 30, "kg", "K-13"),
    ("mres", "MPM kütle rezervi (tahsis = tahmin + rezerv)", 0.3, "kg", "Taban: 4,2 tahmin → 4,5 tahsis"),
]
GV = {k: v for k, _, v, _, _ in G_IN if k != "sec"}
GV["half"] = 180 / GV["nsec"]

VAR = ["Taban", "V1", "V2", "V3", "R", "P"]  # V1–V3 AS-48461-07; R = 127RH1 bilgi (jet adayı); P = pod (ön/arka)
VAR_HDR = {
    "Taban": "Taban — teorik anten\n(9 dBi, 90° × 45°)",
    "V1": "V1 — Tek port, ±45° eğik montaj\nAS-48461-07",
    "V2": "V2 — Dairesel, özel 90° hibrit\nAS-48461-07",
    "V3": "V3 — H/V, hazır SPDT anahtar\nAS-48461-07",
    "R": "Bilgi — CAES/Frontgrade 127RH1\n(±45° eğik; MALE bilgi, jette J4 varyantı)",
    "P": "P — Pod: ön/arka 1'er anten\nAS-48461-07, tek port ±45° eğik",
}
PV = {  # varyanta özgü girdiler
    "pol": {"Taban": 0, "V1": 3.0, "V2": 3.0, "V3": 1.25, "R": 3.0, "P": 3.0},
    "extra": {"Taban": 0, "V1": 0, "V2": 0.6, "V3": 0.5, "R": 0.2, "P": 0},
    "akg": {"Taban": 1.0, "V1": 2.0, "V2": 2.0, "V3": 2.0, "R": 0.43, "P": 2.0},
    "mmpm": {"Taban": 4.2, "V1": 4.4, "V2": 4.8, "V3": 3.9, "R": 12.8, "P": 4.0},
    "mext": {"Taban": 0, "V1": 0.1, "V2": 1.1, "V3": 0.8, "R": 0.4, "P": 0.05},
    "xpol": {"Taban": 0, "V1": 20, "V2": 3.0, "V3": 1.25, "R": 20, "P": 20},
    # pod'a özgü (diğerlerinde ortak girdiler geçerli)
    "lline": {"P": 0.8},     # SPDT ≈ 0,4 dB + ≈ 0,5 m kablo ≈ 0,4 dB (TBR)
    "dcoth": {"P": 240},     # RWR 70 + Jammer 125 + SPDT 5 + fanlar 40 W (iç 28 VDC bara)
    "conv": {"P": 0.92},     # pod güç modülü 270 VDC → 28 VDC verimi (TBR)
    "moth": {"P": 26.5},     # RWR 4,5 + Jammer 5 + SPDT/kablo 1,5 + güç modülü 3,5 + yapı/radom/soğutma 11 + RX/RWR ant. 1,0
}


# Jet varyantları (kullanıcı kararı 2026-11-30): gövde içi dağıtık; anten konfigürasyonu taban/V1/V2/V3 ile aynı.
# Fark: jet ortamı ve ±60° yatış zarfı (TBR). Polarizasyon: V2 dairesel 3 dB (değişmez); V3 H/V seçimi ±60° yatışta
# en kötü 45° uyumsuzluk → 3 dB; V1 ±45° eğik: düz uçuşta 3 dB, ±45° yatışta bir polarizasyona sıfır (açık karar).
JET = {"J0": "Taban", "J1": "V1", "J2": "V2", "J3": "V3", "J4": "R"}  # J4: 127RH1 geniş hüzme (kullanıcı kararı 2026-11-30)
JET_HDR = {"J0": "J0 — Jet, taban (teorik 9 dBi)", "J1": "J1 — Jet, V1 anteni (±45° eğik)",
           "J2": "J2 — Jet, V2 anteni (dairesel)", "J3": "J3 — Jet, V3 anteni (H/V anahtar)",
           "J4": "J4 — Jet, 127RH1 geniş hüzme (±45° eğik)"}
for _j, _b in JET.items():
    BORE[_j] = BORE[_b]
    for _d in PV.values():
        if _b in _d:
            _d[_j] = _d[_b]
PV["pol"]["J3"] = 3.0
PV["xpol"]["J3"] = 3.0
# Jet pod'ları (kullanıcı kararı 2026-11-30): ön/arka 1'er anten, RWR MALE pod'daki gibi sınırlı; JP1 = J1 anteni,
# JP4 = J4 anteni (127RH1). Pylon 4. nesil jet uçağı uyumlu 115/200 VAC 3 faz; pod güç modülü → 28 VDC (%92). JP4'te MPM AC'den doğrudan.
JET.update({"JP1": "V1", "JP4": "R"})
JET_HDR.update({"JP1": "JP1 — Jet pod, J1 anteni (AS-48461-07, ön/arka)", "JP4": "JP4 — Jet pod, J4 anteni (127RH1, ön/arka)"})
for _j, _b in (("JP1", "V1"), ("JP4", "R")):
    BORE[_j] = [0, 180]
    for _d in PV.values():
        if _b in _d:
            _d[_j] = _d[_b]
PV["lline"].update(JP1=0.8, JP4=0.8)
PV["dcoth"].update(JP1=240, JP4=240)
PV["conv"].update(JP1=0.92, JP4=0.92)
PV["moth"].update(JP1=26.5, JP4=26.5)
PV["mext"].update(JP1=0.05, JP4=0.2)   # JP1: 2 port yükü; JP4: 2 WRD650 adaptörü
PV["mmpm"].update(JP1=4.0, JP4=11.3)   # JP4 ≈ 635 W konvansiyonel TWT (745 W'ta 12,8 kg'dan ölçek, TBR)
PV["acfe"] = {"J4": 0.96, "JP4": 0.96}  # J4: MPM 115/200 VAC 3 faz girişli, PFC doğrultucu verimi (TBR; kullanıcı kararı 2026-11-30, 4. nesil jet uçağı uyumlu)
PV["mmpm"]["J3"] = 4.7  # 180 W TWT sınıfı (V1 160 W 4,4 kg ile V2 185 W 4,8 kg arası) — varyant MPM tahsisi 5,0 kg


def sistem_dc(v, dc):
    """Platformdan çekilen yayın gücü: diğer yükler güç modülünden; MPM DC girişliyse o da modülden, AC girişliyse doğrudan."""
    c = pv("conv", v)
    return pv("dcoth", v) / c + (dc if pv("acfe", v) < 1 else dc / c)


def taban_anten(v):
    return JET.get(v, v)


def pv(key, v):
    return PV.get(key, {}).get(v, GV[key] if key in GV else (1.0 if key in ("conv", "acfe") else None))


def gain_bw(v, f):
    """(kazanç, Az HPBW, El HPBW) — bant dışıysa None."""
    v = taban_anten(v)
    if v == "Taban":
        return 9.0, 90.0, 45.0
    if v == "R":
        if f < RH1["f1"]:
            return None
        x = math.log(f / RH1["f1"]) / math.log(RH1["f2"] / RH1["f1"])
        return RH1["g1"] + (RH1["g2"] - RH1["g1"]) * x, RH1_ROT, RH1_ROT
    f1, g1, b1, f2, g2, b2 = ENDP["AS"]
    x = math.log(f / f1) / math.log(f2 / f1)
    bw = b1 * (b2 / b1) ** x
    return g1 + (g2 - g1) * x, bw, bw


def model():
    res = {}
    for v in VAR + list(JET):
        pts = {f: gain_bw(v, f) for f in FREQS}
        gs = [p[0] for p in pts.values() if p]
        az = [p[1] for p in pts.values() if p]
        el = [p[2] for p in pts.values() if p]
        fmin = min((f for f in FREQS if pts[f]), key=lambda f: pts[f][0])
        L = pv("lline", v) + GV["marj"] + PV["pol"][v] + PV["extra"][v]
        preq_dbw = GV["erp"] + L - min(gs)
        preq = 10 ** (preq_dbw / 10)
        psel = 150 if taban_anten(v) == "Taban" else math.ceil(preq / 5 - 1e-9) * 5
        pamp = psel * 10 ** (GV["lout"] / 10)
        tech = "Mini-TWT + SSPA sürücü"
        dc = (pamp / GV["etwt"] / GV["eepc"] + GV["heat"] / GV["eepc"] + GV["sspa"] + GV["ctrl"]) / pv("acfe", v)
        gaps = araliklar(v)
        rows = {}
        for f, p in pts.items():
            if not p:
                rows[f] = None
                continue
            g, b_az, b_el = p
            erp = 10 * math.log10(psel) + g - L
            pay = erp - GV["erpmin"]
            th = 0 if pay < 0 else b_az * math.sqrt(min(pay, GV["cap"]) / GV["k"])
            thel = 0 if pay < 0 else b_el * math.sqrt(min(pay, GV["cap"]) / GV["k"])
            cov = sum(min(g_, 2 * th) for g_ in gaps) / 360
            quad = erp - min(GV["k"] * ((max(gaps) / 2) / b_az) ** 2, GV["floor"])
            eled = erp - min(GV["k"] * (GV["eledge"] / b_el) ** 2, GV["floor"])
            rows[f] = dict(erp=erp, pay=pay, th=th, thel=thel, cov=cov, quad=quad, el=eled)
        good = [r for r in rows.values() if r]
        r18 = rows[18]
        naz = math.ceil(360 / (2 * r18["th"]) - 0.01)
        nel = math.ceil(2 * GV["eledge"] / (2 * r18["thel"]) - 0.01)
        mall = pv("moth", v) + PV["mmpm"][v] + GV["mres"] + len(BORE[v]) * PV["akg"][v] + PV["mext"][v]
        inb = [rows[f]["cov"] for f in FREQS if rows[f]]
        res[v] = dict(gmin=min(gs), gmax=max(gs), azmin=min(az), azmax=max(az), elmin=min(el), L=L, fmin=fmin,
                      hp_az_gmin=pts[fmin][1], hp_el_gmin=pts[fmin][2],
                      preq_dbw=preq_dbw, preq=preq, psel=psel, pamp=pamp, tech=tech, dc=dc,
                      heat=dc - psel, eff=psel / dc, lin=GV["lin0"] + 10 * math.log10(psel / 150),
                      erpmin=10 * math.log10(psel) + min(gs) - L, erpmax=10 * math.log10(psel) + max(gs) - L,
                      sysdc=sistem_dc(v, dc), sysm=mall,
                      cov=[(rows[f]["cov"] if rows[f] else 0) for f in FREQS],
                      covmin=min((rows[f]["cov"] if rows[f] else 0) for f in FREQS),
                      covin_min=min(inb), covin_max=max(inb),
                      quadmin=min(r["quad"] for r in good), elmin_erp=min(r["el"] for r in good),
                      gaps=gaps, naz=naz, nel=nel, nfix=naz * nel, mfix=naz * nel * PV["akg"][v],
                      xerp=10 * math.log10(psel) + min(gs) - L + PV["pol"][v] - PV["xpol"][v], rows=rows)
    return res
