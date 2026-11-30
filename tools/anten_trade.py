"""Dört anten tasarımının (taban + 3 gerçek anten) karşılaştırma dokümanını üretir.

Kullanım (depo kökünde):  py tools/anten_trade.py
Çıktı: Tasarimlar/Anten_Trade.xlsx  (formüller Excel'de açılınca hesaplanır)
Betik aynı hesabı Python'da da yapıp özetini ekrana yazar (formül kontrolü için).
"""
import math
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "Tasarimlar" / "Anten_Trade.xlsx"

FN = "Arial"
F_IN = Font(name=FN, color="0000FF")
F_FX = Font(name=FN)
F_LINK = Font(name=FN, color="008000")
F_B = Font(name=FN, bold=True)
F_T = Font(name=FN, bold=True, size=13)
F_NOTE = Font(name=FN, italic=True, color="595959")
FILL_H = PatternFill("solid", fgColor="D9E1F2")
FILL_S = PatternFill("solid", fgColor="EDEDED")
FILL_Y = PatternFill("solid", fgColor="FFFF00")
WRAP = Alignment(wrap_text=True, vertical="top")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anten_model import BORE, ENDP, FREQS, G_IN, GV, PV, RH1, RH1_ROT, VAR, VAR_HDR, araliklar, gain_bw, model, pv  # noqa: E402
from anten_model import JET, JET_HDR  # noqa: E402

YATIS_J = 60  # tools/varyantlar.py YATIS ile aynı

R = model()


# ---------------------------------------------------------------- yardımcılar
def cell(ws, ref, v, font=F_FX, fmt=None, fill=None, wrap=False):
    c = ws[ref]
    c.value = v
    c.font = font
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    if wrap:
        c.alignment = WRAP
    return c


def widths(ws, w):
    for i, x in enumerate(w, 1):
        ws.column_dimensions[get_column_letter(i)].width = x


wb = Workbook()
wsO = wb.active
wsO.title = "Ozet"
wsG = wb.create_sheet("Girdiler")
wsA = wb.create_sheet("Anten_Verisi")
wsE = wb.create_sheet("ERP_Kapsama")
wsK = wb.create_sheet("Kapsama_Secenekleri")
wsS = wb.create_sheet("Kaynaklar")

# ---------------------------------------------------------------- Girdiler
cell(wsG, "A1", "Ortak girdiler — mavi = girdi, siyah = formül", F_T)
cell(wsG, "A2", "Taban çalışma kitabındaki (Tasarimlar/IHA/V0_Taban_IHA.xlsx) değerlerden alınmıştır; TBR.", F_NOTE)
GA = {}
r = 4
for key, lab, val, unit, note in G_IN:
    if key == "sec":
        r += 1 if r > 4 else 0
        cell(wsG, f"A{r}", lab, F_B, fill=FILL_S)
        for c in "BCD":
            wsG[f"{c}{r}"].fill = FILL_S
        r += 1
        continue
    GA[key] = f"Girdiler!$B${r}"
    cell(wsG, f"A{r}", lab, wrap=True)
    if isinstance(val, str) and val.startswith("="):
        cell(wsG, f"B{r}", val.format(nsec=f"B{int(GA['nsec'].split('$')[-1])}"), F_FX, "0.0")
    else:
        fmt = "0%" if isinstance(val, float) and val < 1 and unit == "—" else ("0.0" if isinstance(val, float) else "0")
        cell(wsG, f"B{r}", val, F_IN, fmt)
    cell(wsG, f"C{r}", unit)
    cell(wsG, f"D{r}", note, wrap=True)
    r += 1
widths(wsG, [62, 12, 8, 60])

# ---------------------------------------------------------------- Anten_Verisi
cell(wsA, "A1", "Anten verisi, frekansa göre — mavi = veri sayfası / girdi, siyah = formül", F_T)
cell(wsA, "A2", "V1–V3: AS-48461-07; bilgi sütunu: CAES/Frontgrade 127RH1. Kazanç katalog uç değerlerinden log-frekans interpolasyonu (TBR); 127RH1 hüzmesi sabit, ±45° eğik montajda 60° × 30° elips 45° döner → asal düzlemlerde ≈ 37,9° (TBR). 127RH1 bandı 7 GHz ile başlar (6–7 GHz boş).", F_NOTE)
hdr = ["f (GHz)", "Taban kazanç (dBi)", "Taban Az HPBW (°)", "Taban El HPBW (°)",
       "AS-48461-07 kazanç (dBi)", "AS-48461-07 HPBW, Az = El (°)", "127RH1 kazanç (dBi)", "127RH1 HPBW, eğik montaj, Az = El (°)"]
for i, h in enumerate(hdr):
    c = cell(wsA, f"{get_column_letter(i + 1)}4", h, F_B, fill=FILL_H, wrap=True)
EP0 = 4 + len(FREQS) + 3  # uç değer tablosu başlığı
cell(wsA, f"A{EP0}", "Katalog uç değerleri (log-frekans interpolasyonu)", F_B, fill=FILL_S)
for i, h in enumerate(["f1 (GHz)", "G1 (dBi)", "HPBW1 (°)", "f2 (GHz)", "G2 (dBi)", "HPBW2 (°)"]):
    cell(wsA, f"{get_column_letter(i + 2)}{EP0}", h, F_B, fill=FILL_S)
EPR = {"AS": EP0 + 1}
cell(wsA, f"A{EPR['AS']}", "AS-48461 (2–18 GHz; 5–18 dBi; 60°–10° nom.)")
for i, x in enumerate(ENDP["AS"]):
    cell(wsA, f"{get_column_letter(i + 2)}{EPR['AS']}", x, F_IN, "0")
EPR["RH1"] = EP0 + 2
cell(wsA, f"A{EPR['RH1']}", "127RH1 (7–18 GHz; 5–8 dBi; E 30°, H 60°; HPBW sütunu = eğik montajdaki kesit)")
for i, x in enumerate((RH1["f1"], RH1["g1"], round(RH1_ROT, 1), RH1["f2"], RH1["g2"], round(RH1_ROT, 1))):
    cell(wsA, f"{get_column_letter(i + 2)}{EPR['RH1']}", x, F_IN, "0.0")
TB = EP0 + 4
cell(wsA, f"A{TB}", "Taban anten (teorik)", F_B, fill=FILL_S)
cell(wsA, f"A{TB + 1}", "Kazanç (dBi)"); cell(wsA, f"B{TB + 1}", 9, F_IN, "0.0")
cell(wsA, f"A{TB + 2}", "Az HPBW (°)"); cell(wsA, f"B{TB + 2}", 90, F_IN, "0")
cell(wsA, f"A{TB + 3}", "El HPBW (°)"); cell(wsA, f"B{TB + 3}", 45, F_IN, "0")
FR0 = 5
for i, f in enumerate(FREQS):
    rr = FR0 + i
    cell(wsA, f"A{rr}", f, F_IN, "0.0")
    cell(wsA, f"B{rr}", f"=$B${TB + 1}", F_FX, "0.0")
    cell(wsA, f"C{rr}", f"=$B${TB + 2}", F_FX, "0")
    cell(wsA, f"D{rr}", f"=$B${TB + 3}", F_FX, "0")
    for v, gc, bc in (("AS", "E", "F"),):
        e = EPR[v]
        x = f"LN($A{rr}/$B${e})/LN($E${e}/$B${e})"
        cell(wsA, f"{gc}{rr}", f"=$C${e}+($F${e}-$C${e})*{x}", F_FX, "0.0")
        cell(wsA, f"{bc}{rr}", f"=$D${e}*($G${e}/$D${e})^({x})", F_FX, "0.0")
    e = EPR["RH1"]
    x = f"LN($A{rr}/$B${e})/LN($E${e}/$B${e})"
    cell(wsA, f"G{rr}", f'=IF($A{rr}<$B${e},"",$C${e}+($F${e}-$C${e})*{x})', F_FX, "0.0")
    cell(wsA, f"H{rr}", f'=IF($A{rr}<$B${e},"",$D${e})', F_FX, "0.0")
FR1 = FR0 + len(FREQS) - 1
widths(wsA, [44, 12, 12, 12, 14, 16, 14, 18])
wsA.row_dimensions[4].height = 45

# ---------------------------------------------------------------- Ozet (önce satır planı, ERP_Kapsama ona bağlanır)
OC = {"Taban": "B", "V1": "C", "V2": "D", "V3": "E", "R": "F", "P": "G"}
UCOL = get_column_letter(2 + len(VAR))
NCOL = get_column_letter(3 + len(VAR))
AVC = {"Taban": ("B", "C", "D"), "V1": ("E", "F", "F"), "V2": ("E", "F", "F"), "V3": ("E", "F", "F"), "R": ("G", "H", "H"),
       "P": ("E", "F", "F")}
EC = {}  # ERP_Kapsama sütunları: varyant -> 6 sütun harfi
for j, v in enumerate(VAR):
    EC[v] = [get_column_letter(2 + 6 * j + i) for i in range(6)]
E0 = 6  # ERP_Kapsama ilk frekans satırı
E1 = E0 + len(FREQS) - 1
EMIN = E1 + 2  # en kötü satırı

ROWS = []  # (anahtar, etiket, {v: değer/formül}, birim, not, biçim, girdi_mi)


def add(key, lab, vals, unit="", note="", fmt=None, inp=False):
    ROWS.append((key, lab, vals, unit, note, fmt, inp))


def sec(lab):
    ROWS.append(("__sec", lab, None, None, None, None, None))


O = {}  # anahtar -> satır numarası (ikinci geçişte)


def ref(key, v):
    return f"{OC[v]}{O[key]}"


def build_rows():
    ROWS.clear()
    rng = f"{FR0}:{{c}}{FR1}"
    sec("A) Anten")
    add("tip", "Anten", {"Taban": "Teorik: 90° × 45° hüzme, 9 dBi",
                         "V1": "L3Harris AS-48461-07 quad-ridge horn (200 W sürüm), tek port",
                         "R": "CAES/Frontgrade 127RH1 doğrusal EW hornu (bilgi; jet adayı)",
                         "V2": "L3Harris AS-48461-07 quad-ridge horn (200 W sürüm), iki port + hibrit",
                         "V3": "L3Harris AS-48461-07 quad-ridge horn (200 W sürüm), iki port + anahtar",
                         "P": "L3Harris AS-48461-07, pod burun ve kuyruk radomunda 1'er adet, tek port"}, inp=True)
    add("pol_t", "Polarizasyon ve kullanım", {"Taban": "Belirtilmemiş (polarizasyon kaybı yok sayıldı)",
                                              "V1": "Doğrusal, ±45° eğik montaj; diğer port 50 Ω yükte",
                                              "R": "Doğrusal, ±45° eğik montaj",
                                              "V2": "Dairesel: iki port + özel geliştirilecek ≥ 250 W 90° hibrit",
                                              "V3": "H veya V, tehdide göre hazır yüksek güçlü SPDT anahtarla seçilir",
                                              "P": "Doğrusal, ±45° eğik montaj; diğer port 50 Ω yükte"}, inp=True)
    add("band", "Üretici frekans bandı", {"Taban": "6–18 GHz (varsayım)", "V1": "2–18 GHz", "R": "7–18 GHz", "V2": "2–18 GHz",
                                          "V3": "2–18 GHz", "P": "2–18 GHz"}, inp=True)
    add("bandok", "6–18 GHz bandını kapsıyor mu? (EHS-SA-001)", {"Taban": "EVET", "V1": "EVET", "R": "HAYIR: 6–7 GHz yok", "V2": "EVET",
                                                                  "V3": "EVET (anahtar: RLC 18 GHz'e kadar; CPI yalnız 8–18 GHz)", "P": "EVET"}, inp=True)
    for k, lab, fn, ci, fmt in (("gmin", "Bant içi en düşük kazanç", "MIN", 0, "0.0"),
                                ("gmax", "Bant içi en yüksek kazanç", "MAX", 0, "0.0"),
                                ("azmin", "Az HPBW, bant içi en dar", "MIN", 1, "0.0"),
                                ("azmax", "Az HPBW, bant içi en geniş", "MAX", 1, "0.0"),
                                ("elmin", "El HPBW, bant içi en dar", "MIN", 2, "0.0")):
        add(k, lab, {v: f"={fn}(Anten_Verisi!{AVC[v][ci]}{FR0}:{AVC[v][ci]}{FR1})" for v in VAR},
            "dBi" if ci == 0 else "°", "Anten_Verisi", fmt)
    add("pw", "Güç taşıma", {"Taban": "≥ 200 (TBR)", "V1": 200, "V2": 200, "V3": 200, "R": "Yayımlanmamış (WRD650)", "P": 200}, "W CW",
        "V1: tek porttan tam güç; 127RH1: değer yok, WRD650 dalga kılavuzu arayüzü; V2: hibritle her porta P/2; V3: seçilen porta tam güç",
        "0", True)
    add("akg", "Anten kütlesi (adet)", PV["akg"], "kg",
        "V1–V3: 4,4 lb (veri sayfası); 127RH1: 15 oz", "0.00", True)
    add("nant", "TX anten sayısı", {v: len(BORE[v]) for v in VAR}, "adet", "Taban K-05: 4; pod: ön + arka", "0", True)
    add("amt", "Toplam TX anten kütlesi", {v: f"={OC[v]}{{akg}}*{OC[v]}{{nant}}" for v in VAR}, "kg", "", "0.0")
    sec("B) ERP zinciri (EHS-SA-002: her antenin ana hüzmesinde ≥ 28 dBW)")
    add("pol", "Polarizasyon kaybı, tasarım değeri", PV["pol"], "dB",
        "V1: ±45° eğik → H/V radar (kanatlar düz); V2: dairesel → doğrusal ortalama (AR ≈ 3 dB ile 1,8–4,8 dB); V3: seçilen port eşleşik + 30° yatış (cos²30° = 1,25 dB)",
        "0.00", True)
    add("extra", "Ek kayıp (V2: 90° hibrit; V3: SPDT anahtar; 127RH1: WRD650 adaptör)", PV["extra"], "dB", "TBR", "0.0", True)
    add("lline", "RF anahtar + kablo kaybı, 18 GHz", {v: pv("lline", v) for v in VAR}, "dB",
        "Dağıtık: SP4T + uzun kablo 1,5 dB (EHS-PA-033); pod: SPDT + kısa kablo ≈ 0,8 dB (TBR)", "0.0", True)
    add("L", "Toplam kayıp (hat + marj + polarizasyon + ek)",
        {v: f"={OC[v]}{{lline}}+{GA['marj']}+{OC[v]}{{pol}}+{OC[v]}{{extra}}" for v in VAR}, "dB", "", "0.00")
    add("preqd", "Gereken MPM çıkış gücü (flanşta)",
        {v: f"={GA['erp']}+{OC[v]}{{L}}-{OC[v]}{{gmin}}" for v in VAR}, "dBW", "En düşük kazançlı frekansta", "0.00")
    add("preq", "Gereken MPM çıkış gücü (flanşta)", {v: f"=10^({OC[v]}{{preqd}}/10)" for v in VAR}, "W", "", "0.0")
    add("psel", "Seçilen MPM çıkış gücü (gereksinim değeri)",
        {"Taban": 150, **{v: f"=CEILING({OC[v]}{{preq}},5)" for v in VAR[1:]}}, "W",
        "Taban: EHS-PA-002 / MPM-SA-002 (girdi); varyantlar: 5 W'a yuvarlanır", "0")
    add("erpmin", "ERP, ana hüzme, en düşük kazançta",
        {v: f"=10*LOG10({OC[v]}{{psel}})+{OC[v]}{{gmin}}-{OC[v]}{{L}}" for v in VAR}, "dBW", "", "0.00")
    add("erpmax", "ERP, ana hüzme, en yüksek kazançta",
        {v: f"=10*LOG10({OC[v]}{{psel}})+{OC[v]}{{gmax}}-{OC[v]}{{L}}" for v in VAR}, "dBW", "", "0.00")
    add("erpok", "Kontrol (EHS-SA-002)",
        {v: f'=IF({OC[v]}{{erpmin}}>={GA["erp"]}-0.005,"UYGUN","YETERSİZ")' for v in VAR})
    sec("C) MPM / yükselteç tasarımı")
    add("tech", "Yükselteç teknolojisi",
        {v: "Mini-TWT + SSPA sürücü" for v in VAR}, "", "Tasarım TWT'li (kullanıcı kararı)")
    add("pamp", "Yükselteç doyum gücü (iç çıkış kaybı öncesi)",
        {v: f"={OC[v]}{{psel}}*10^({GA['lout']}/10)" for v in VAR}, "W", "Taban: 168 W (MPM-LA-002)", "0.0")
    dc_tw = "{p}/{e1}/{e2}+{h}/{e2}+{s}+{c}"
    dc_gan = "{p}/{pae}/{ed}+{g}+{c}"
    add("dc", "MPM DC girişi, yayın",
        {v: ("=" + dc_tw.format(p=f"{OC[v]}{{pamp}}", e1=GA["etwt"], e2=GA["eepc"], h=GA["heat"], s=GA["sspa"],
                                c=GA["ctrl"])) for v in VAR}, "W", "Kalibre model (TWT %33, 2026-11-29); taban MPM-SA-028 620 W", "0.0")
    add("heat", "MPM ısı atımı, yayın", {v: f"={OC[v]}{{dc}}-{OC[v]}{{psel}}" for v in VAR}, "W", "", "0.0")
    add("eff", "MPM toplam verimi", {v: f"={OC[v]}{{psel}}/{OC[v]}{{dc}}" for v in VAR}, "", "MPM-SA-030 (taban ≥ %29)", "0.0%")
    add("lin", "Lineer mod kazancı (taban 56 dB, çıkış gücüyle ölçeklenir)",
        {v: f"={GA['lin0']}+10*LOG10({OC[v]}{{psel}}/$B${{psel}})" for v in VAR}, "dB",
        "EHS-PA-106 / MPM-SA-073; giriş −10 dBm'de lineer üst sınır Psat − ≈ 6 dB", "0.0")
    add("mmpm", "MPM kütlesi, tahmin", PV["mmpm"], "kg",
        "Taban MPM_PA_Butceler §1; varyantlarda TWT, EPC HV ve şasi güçle ölçeklendi — TBR",
        "0.0", True)
    add("mtah", "MPM kütle tahsisi (tahmin + rezerv)", {v: f"={OC[v]}{{mmpm}}+{GA['mres']}" for v in VAR},
        "kg", "Taban 4,5 kg (EHS-PA-018)", "0.0")
    sec("D) Sistem bütçeleri")
    add("dcoth", "Diğer yüklerin yayın DC'si", {v: pv("dcoth", v) for v in VAR}, "W",
        "Dağıtık: RWR 90 + Jammer 125 + SP4T 10 + PDU 30; pod: RWR 70 + Jammer 125 + SPDT 5 + fanlar 40", "0", True)
    add("conv", "Platform beslemesinden iç baraya dönüşüm verimi", {v: pv("conv", v) for v in VAR}, "",
        "Pod: 270 VDC → 28 VDC güç modülü (TBR); dağıtıkta PDU kaybı 'diğer yükler' içinde", "0%", True)
    add("sysdc", "Sistem yayın DC, platformdan çekilen", {v: f"=({OC[v]}{{dcoth}}+{OC[v]}{{dc}})/{OC[v]}{{conv}}" for v in VAR},
        "W", "", "0")
    add("sysdcok", "Kontrol (EHS-SA-022)",
        {v: f'=IF({OC[v]}{{sysdc}}<={GA["dclim"]},"UYGUN","AŞIM")' for v in VAR})
    add("mext", "Ek kütle (V1: 4 sonlandırma yükü; V2: 4 hibrit + kablo; V3: 4 SPDT anahtar; 127RH1: 4 adaptör)", PV["mext"], "kg", "TBR", "0.0", True)
    add("moth", "MPM ve TX antenleri dışındaki kütle", {v: pv("moth", v) for v in VAR}, "kg",
        "Dağıtık: 20,0 kg (PC-09/10 dahil); pod: RWR 4,5 + Jammer 5 + SPDT/kablo 1,5 + güç modülü 3,5 + yapı/radom/soğutma 11 + "
        "RX/RWR antenleri 1,0 (TBR)", "0.0", True)
    add("sysm", "Sistem kütlesi (diğerleri + MPM tahsisi + antenler + ek)",
        {v: f"={OC[v]}{{moth}}+{OC[v]}{{mtah}}+{OC[v]}{{amt}}+{OC[v]}{{mext}}" for v in VAR}, "kg", "Taban 28,5 kg", "0.0")
    add("sysmok", "Kontrol (EHS-SA-023)",
        {v: f'=IF({OC[v]}{{sysm}}<={GA["mlim"]},"UYGUN","AŞIM")' for v in VAR})
    sec("E) Kapsama, sabit antenler (dağıtık: Az 360°, El ±30°; pod: yalnız ön ve arka sektör; EHS-SA-031: ≥ 23 dBW)")
    add("bore", "Anten yönleri (boresight, gövde eksenine göre)", {v: " / ".join(f"{b}°" for b in BORE[v]) for v in VAR},
        "", "Taban K-05; varyantlar kullanıcı kararı 2026-11-29 (ön/arka ağırlıklı)", None, True)
    add("gapw", "Komşu antenler arası en geniş açı", {v: max(araliklar(v)) for v in VAR}, "°", "Yan sektörler", "0", True)
    add("gapn", "Komşu antenler arası en dar açı", {v: min(araliklar(v)) for v in VAR}, "°", "Burun ve kuyruk", "0", True)
    for f, lab in ((6, "6 GHz"), (10, "10 GHz"), (18, "18 GHz")):
        rr = E0 + FREQS.index(f)
        add(f"cov{f}", f"Az kapsama oranı (≥ 23 dBW), {lab}",
            {v: f"=ERP_Kapsama!{EC[v][3]}{rr}" for v in VAR}, "", "ERP_Kapsama", "0%")
    add("covmin", "Az kapsama oranı, bant içi en kötü", {v: f"=ERP_Kapsama!{EC[v][3]}{EMIN}" for v in VAR}, "",
        "", "0%")
    add("quad", "Yan sektör sınırında ERP (en geniş aralığın ortası), en kötü", {v: f"=ERP_Kapsama!{EC[v][4]}{EMIN}" for v in VAR}, "dBW",
        "Yan lob bölgesi 30 dB ile sınırlandı", "0.0")
    add("eled", "El ±30° ERP, en kötü", {v: f"=ERP_Kapsama!{EC[v][5]}{EMIN}" for v in VAR}, "dBW", "", "0.0")
    add("covok", "Kontrol (EHS-SA-003 / EHS-SA-031)",
        {v: (f'=IF(AND({OC[v]}{{covmin}}>=0.999,MIN({OC[v]}{{quad}},{OC[v]}{{eled}})>={GA["erpmin"]}),"UYGUN",'
             f'IF(AND({OC[v]}{{covmin}}>=0.999,MIN({OC[v]}{{quad}},{OC[v]}{{eled}})>={GA["erpmin"]}-{GA["marj"]}),'
             f'"MARJ İÇİNDE (K-06)","YETERSİZ"))') for v in VAR})
    add("nfix", "Sabit antenle tam kapsama için gereken anten sayısı (18 GHz)",
        {v: f"=Kapsama_Secenekleri!{chr(66 + j)}{{KS_N}}" for j, v in enumerate(VAR)}, "adet", "Kapsama_Secenekleri", "0")
    add("mfix", "Bu anten sayısıyla TX anten kütlesi",
        {v: f"=Kapsama_Secenekleri!{chr(66 + j)}{{KS_M}}" for j, v in enumerate(VAR)}, "kg", "", "0.0")
    sec("F) Polarizasyon duyarlılığı (bilgi)")
    add("pm0", "Kayıp: eşleşik doğrusal radar, kanatlar düz", {"Taban": 0, "V1": 3, "V2": 3, "V3": 0.5, "R": 3, "P": 3}, "dB", "V1: H/V radara (eğik montaj); V3: anahtar kaybı dahil", "0.0", True)
    add("pm30", "Kayıp: eşleşik doğrusal radar, 30° yatış", {"Taban": 0, "V1": "0,3 / 11,7", "V2": 3, "V3": 1.75, "R": "0,3 / 11,7", "P": "0,3 / 11,7"}, "dB", "V1: biri yaklaşır, diğeri uzaklaşır",
        "0.00", True)
    add("xpol", "Kayıp: dik (çapraz) doğrusal radar", PV["xpol"], "dB",
        "V1: dik eğik (∓45°) radar, çapraz pol. −20 dB; V2: AR'ye göre 1,8–4,8 dB; V3: anahtar doğru portu seçer", "0.0", True)
    add("cpol", "Kayıp: dairesel polarizasyonlu radar",
        {"Taban": 0, "V1": 3, "V2": "0 (aynı el) / ≥ 15 (ters el)", "V3": 3, "R": 3, "P": 3}, "dB", "", "0.0", True)
    add("xerp", "ERP, dik doğrusal radara (en düşük kazanç, seçilen güç)",
        {v: f"={OC[v]}{{erpmin}}+{OC[v]}{{pol}}-{OC[v]}{{xpol}}" for v in VAR}, "dBW",
        "V1 dik eğik radara karşı pratikte etkisiz", "0.0")
    sec("G) Riskler ve açık konular")
    add("risk", "Riskler", {
        "Taban": "Teorik: 90° × 45° hüzmede 6–18 GHz boyunca 9 dBi veren katalog anten yok; polarizasyon kaybı yok sayıldı.",
        "V1": "Hazır parçalarla kurulur (hibrit/bölücü/anahtar yok). Tek port 200 W'a karşı ≈ 160 W: SMA konnektör 18 GHz ve "
              "irtifada teyit edilmeli. Eğik polarizasyon yatışa duyarlı: 30° yatışta bir polarizasyona 11,7 dB.",
        "R": "BİLGİ (tasarım dışı): geniş hüzme, jet entegrasyonu için aday. Kazanç düşük (5–8 dBi) → MALE'de MPM ≈ 745 W: mini-TWT sınıfının çok üstünde, DC ≈ 2,3 kW, kütle ve soğutma "
              "MALE için uygun değil. Veriler bilgi aracı listesinden; 60° × 30° hüzme ≈ 13 dBi yönlülüğe karşılık gelir, "
              "5–8 dBi ile çelişiyor → veri sayfası şart. 6–7 GHz yok; güç değeri yayımlanmamış. Yatışa duyarlı eğik polarizasyon.",
        "V2": "≥ 250 W 6–18 GHz 90° hibrit katalogda yok (Narda 4096: 125 W @ 85 °C): özel geliştirme. Port izleme ±1,5 dB / "
              "±17° → AR ≈ 3 dB. Yatıştan bağımsız ≈ 3 dB.",
        "V3": "Hazır SPDT: RLC 18 GHz'te 125 W (120 W kullanımda sınırda), CPI 150 W ama 8–18 GHz. Anahtar ms düzeyinde: "
              "farklı polarizasyonlu eş zamanlı tehditlerde µs zaman paylaşımı yok. Polarizasyon verisi görev verisinden.",
        "P": "Kapsama yalnız ön ve arka koni (≥ 23 dBW: 6 GHz'te ≈ ±16°, 18 GHz'te ≈ ±10°); yan tehditlere karıştırma yok "
             "(kullanıcı kararı: jamming öncelikli, RWR ön/arka sektör). Pod soğutması (ram hava + fan), 270 VDC pylon "
             "beslemesi, harici yük sertifikasyonu ve sürüklenme yeni riskler.",
    }, inp=True)


def write_ozet():
    cell(wsO, "A1", "Anten varyantları karşılaştırması — taban (teorik 9 dBi), V1–V3 AS-48461-07 (yönler 30/150/210/330°); 127RH1 bilgi sütunu", F_T)
    cell(wsO, "A2", "Mavi = girdi, siyah = formül, yeşil = başka sayfadan bağlantı. Değerler TBR; formüller Excel'de "
         "açılınca hesaplanır. Kaynaklar sayfasına bakınız.", F_NOTE)
    hr = 4
    for c, t in zip([get_column_letter(i + 1) for i in range(len(VAR) + 3)], ["Parametre"] + [VAR_HDR[v] for v in VAR] + ["Birim", "Not"]):
        cell(wsO, f"{c}{hr}", t, F_B, fill=FILL_H, wrap=True)
    wsO.row_dimensions[hr].height = 45
    r = hr + 1
    for key, lab, vals, unit, note, fmt, inp in ROWS:
        if key == "__sec":
            r += 1
            cell(wsO, f"A{r}", lab, F_B, fill=FILL_S)
            for c in [get_column_letter(i + 2) for i in range(len(VAR) + 2)]:
                wsO[f"{c}{r}"].fill = FILL_S
            r += 1
            continue
        O[key] = r
        r += 1
    return r


build_rows()
END = write_ozet()
# Kapsama_Secenekleri satırları (Ozet'ten referans verilecek)
KS_TH, KS_THEL, KS_NAZ, KS_NEL, KS_N, KS_M = 6, 7, 8, 9, 10, 11
for key, lab, vals, unit, note, fmt, inp in ROWS:
    if key == "__sec":
        continue
    r = O[key]
    cell(wsO, f"A{r}", lab, wrap=True)
    for v in VAR:
        val = vals[v]
        if isinstance(val, str) and val.startswith("="):
            val = val.replace("{KS_N}", str(KS_N)).replace("{KS_M}", str(KS_M))
            for k2, r2 in O.items():
                val = val.replace("{" + k2 + "}", str(r2))
            font = F_LINK if ("!" in val and "Girdiler" not in val) else F_FX
            cell(wsO, f"{OC[v]}{r}", val, font, fmt, wrap=fmt is None)
        else:
            cell(wsO, f"{OC[v]}{r}", val, F_IN, fmt if not isinstance(val, str) else None,
                 wrap=isinstance(val, str))
    cell(wsO, f"{UCOL}{r}", unit)
    cell(wsO, f"{NCOL}{r}", note, F_NOTE, wrap=True)
for key in ("erpok", "sysdcok", "sysmok", "covok"):
    for v in VAR:
        wsO[f"{OC[v]}{O[key]}"].font = F_B
# Ana bulgular
b = END + 1
cell(wsO, f"A{b}", "Ana bulgular (betikteki Python hesabından)", F_B, fill=FILL_Y)
t = R
inb = [c for v in ("V1", "V2", "V3") for f, c in zip(FREQS, R[v]["cov"]) if R[v]["rows"][f]]
lines = [
    f"1. Gereken MPM (AS-48461-07, en düşük {t['V1']['gmin']:.1f} dBi): V1 tek port ±45° eğik {t['V1']['psel']:.0f} W; V2 özel "
    f"hibritle dairesel {t['V2']['psel']:.0f} W; V3 hazır anahtarla H/V {t['V3']['psel']:.0f} W (taban 150 W). Hepsi TWT'li. "
    f"Bilgi: 127RH1 geniş hüzmeli ama düşük kazançlı ({t['R']['gmin']:.0f}–{t['R']['gmax']:.0f} dBi) → ≈ {t['R']['psel']:.0f} W; "
    "jet entegrasyonunda daha geniş hüzme için aday olarak not edildi.",
    f"2. Yönler 30/150/210/330° (yan aralık 120°, burun/kuyruk 60°). Azimutta ≥ 23 dBW: V1–V3 ≈ %"
    f"{100 * min(c for f, c in zip(FREQS, t['V2']['cov']) if t['V2']['rows'][f]):.0f}–{100 * max(t['V2']['cov']):.0f}; "
    f"127RH1 ≈ %{100 * min(c for f, c in zip(FREQS, t['R']['cov']) if t['R']['rows'][f]):.0f}–{100 * max(t['R']['cov']):.0f}; "
    "El ±30° hiçbirinde tam sağlanmıyor (EHS-SA-003/031).",
    "3. Polarizasyon: V1 yatışa duyarlı (30° yatışta 0,3 / 11,7 dB); V2 yatıştan bağımsız ≈ 3 dB ama hibrit özel geliştirme; "
    "V3 seçilen tehditte 0–1,25 dB ama anahtar ms düzeyinde ve hazır anahtarlar sınırda.",
    f"4. Sistem kütlesi 30 kg'ı aşıyor (V1 {t['V1']['sysm']:.1f}, V2 {t['V2']['sysm']:.1f}, V3 {t['V3']['sysm']:.1f} kg); "
    f"sistem yayın DC'si V1 {t['V1']['sysdc']:.0f}, V2 {t['V2']['sysdc']:.0f}, V3 {t['V3']['sysdc']:.0f} W (limit {GV['dclim']} W).",
]
for i, s in enumerate(lines):
    cell(wsO, f"A{b + 1 + i}", s, wrap=True)
    wsO.merge_cells(f"A{b + 1 + i}:{NCOL}{b + 1 + i}")
    wsO.row_dimensions[b + 1 + i].height = 32
widths(wsO, [50, 26] + [30] * (len(VAR) - 1) + [8, 58])
wsO.freeze_panes = "B5"

# ---------------------------------------------------------------- ERP_Kapsama
cell(wsE, "A1", "ERP ve kapsama, frekansa göre — 4 sabit sektör, seçilen MPM gücüyle", F_T)
cell(wsE, "A2", "Az yarı açı: ERP ≥ 23 dBW kalan açı (Gauss, k·(θ/HPBW)², en fazla 12 dB). Az kapsama oranı = Σ min(aralık, 2θ) / 360 "
     "(komşu antenler arası aralıklar Ozet §E). Yan sınır = en geniş aralığın ortası; El kenarı ±30°; kayıp 30 dB ile sınırlandı.", F_NOTE)
sub = ["ERP, ana hüzme (dBW)", "Pay: ERP − 23 (dB)", "Az yarı açı ≥ 23 dBW (°)", "Az kapsama oranı",
       "Yan sınır ERP (dBW)", "El ±30° ERP (dBW)"]
cell(wsE, "A5", "f (GHz)", F_B, fill=FILL_H)
for v in VAR:
    c0 = EC[v][0]
    cell(wsE, f"{c0}4", VAR_HDR[v].replace("\n", " — "), F_B, fill=FILL_H)
    wsE.merge_cells(f"{c0}4:{EC[v][5]}4")
    for i, s in enumerate(sub):
        cell(wsE, f"{EC[v][i]}5", s, F_B, fill=FILL_H, wrap=True)
wsE.row_dimensions[5].height = 45
for i, f in enumerate(FREQS):
    rr = E0 + i
    ar = FR0 + i
    cell(wsE, f"A{rr}", f"=Anten_Verisi!A{ar}", F_LINK, "0.0")
    for v in VAR:
        g, az, el = AVC[v]
        c = EC[v]
        erp = f"{c[0]}{rr}"
        cell(wsE, erp, f'=IF(Anten_Verisi!{g}{ar}="","bant dışı",10*LOG10(Ozet!${OC[v]}${O["psel"]})'
                       f'+Anten_Verisi!{g}{ar}-Ozet!${OC[v]}${O["L"]})', F_FX, "0.0")
        cell(wsE, f"{c[1]}{rr}", f'=IF(ISNUMBER({erp}),{erp}-{GA["erpmin"]},"")', F_FX, "0.0")
        cell(wsE, f"{c[2]}{rr}", f'=IF(ISNUMBER({c[1]}{rr}),IF({c[1]}{rr}<0,0,Anten_Verisi!{az}{ar}'
                                 f'*SQRT(MIN({c[1]}{rr},{GA["cap"]})/{GA["k"]})),"")', F_FX, "0.0")
        gw, gn = f"Ozet!${OC[v]}${O['gapw']}", f"Ozet!${OC[v]}${O['gapn']}"
        cell(wsE, f"{c[3]}{rr}", f'=IF(ISNUMBER({c[2]}{rr}),(2*MIN({gw},2*{c[2]}{rr})+2*MIN({gn},2*{c[2]}{rr}))/360,0)',
             F_FX, "0%")
        cell(wsE, f"{c[4]}{rr}", f'=IF(ISNUMBER({erp}),{erp}-MIN({GA["k"]}*(({gw}/2)/Anten_Verisi!{az}{ar})^2,'
                                 f'{GA["floor"]}),"")', F_FX, "0.0")
        cell(wsE, f"{c[5]}{rr}", f'=IF(ISNUMBER({erp}),{erp}-MIN({GA["k"]}*({GA["eledge"]}/Anten_Verisi!{el}{ar})^2,'
                                 f'{GA["floor"]}),"")', F_FX, "0.0")
cell(wsE, f"A{EMIN}", "Bant içi en kötü", F_B, fill=FILL_S)
for v in VAR:
    for i, fmt in enumerate(["0.0", "0.0", "0.0", "0%", "0.0", "0.0"]):
        c = EC[v][i]
        cell(wsE, f"{c}{EMIN}", f"=MIN({c}{E0}:{c}{E1})", F_B, fmt, fill=FILL_S)
widths(wsE, [10] + [12] * 24)
wsE.freeze_panes = "B6"

# ---------------------------------------------------------------- Kapsama_Secenekleri
cell(wsK, "A1", "Kapsama seçenekleri — gerçek antenlerle EHS-SA-003 / EHS-SA-031 nasıl sağlanır?", F_T)
cell(wsK, "A3", "1) Sabit antenle tam kapsama (18 GHz, seçilen MPM gücüyle)", F_B, fill=FILL_S)
for c, t in zip([get_column_letter(i + 1) for i in range(len(VAR) + 1)], ["Büyüklük"] + [VAR_HDR[v] for v in VAR]):
    cell(wsK, f"{c}5", t, F_B, fill=FILL_H, wrap=True)
wsK.row_dimensions[5].height = 45
r18e = E0 + FREQS.index(18)
r18a = FR0 + FREQS.index(18)
labs = {KS_TH: ("Az yarı açı ≥ 23 dBW, 18 GHz (°)", "0.0"), KS_THEL: ("El yarı açı ≥ 23 dBW, 18 GHz (°)", "0.0"),
        KS_NAZ: ("Azimut sektör sayısı (360° için)", "0"), KS_NEL: ("Elevasyon sıra sayısı (±30° için)", "0"),
        KS_N: ("Toplam sabit anten", "0"), KS_M: ("TX anten kütlesi (kg)", "0.0")}
for rr, (lab, fmt) in labs.items():
    cell(wsK, f"A{rr}", lab)
for j, v in enumerate(VAR):
    col = chr(66 + j)
    c = EC[v]
    el = AVC[v][2]
    cell(wsK, f"{col}{KS_TH}", f"=ERP_Kapsama!{c[2]}{r18e}", F_LINK, "0.0")
    cell(wsK, f"{col}{KS_THEL}", f'=IF(ERP_Kapsama!{c[1]}{r18e}<0,0,Anten_Verisi!{el}{r18a}*SQRT(MIN(ERP_Kapsama!{c[1]}{r18e},'
                                 f'{GA["cap"]})/{GA["k"]}))', F_FX, "0.0")
    cell(wsK, f"{col}{KS_NAZ}", f"=CEILING(360/(2*{col}{KS_TH})-0.01,1)", F_FX, "0")
    cell(wsK, f"{col}{KS_NEL}", f"=CEILING(2*{GA['eledge']}/(2*{col}{KS_THEL})-0.01,1)", F_FX, "0")
    cell(wsK, f"{col}{KS_N}", f"={col}{KS_NAZ}*{col}{KS_NEL}", F_B, "0")
    cell(wsK, f"{col}{KS_M}", f"={col}{KS_N}*Ozet!{OC[v]}{O['akg']}", F_FX, "0.0")
cell(wsK, f"A{KS_M + 1}", "−0,01: yuvarlama toleransı (taban El kenarı 22,9 dBW, K-06 kabulü).", F_NOTE)
k0 = KS_M + 3
cell(wsK, f"A{k0}", "2) Kapsama konseptleri (nitel)", F_B, fill=FILL_S)
hd = ["Konsept", "Nasıl", "MPM gücüne etkisi", "Kapsama (EHS-SA-003/031)", "Çoklu tehdit (EHS-SA-004)", "Kütle / risk"]
for i, h in enumerate(hd):
    cell(wsK, f"{get_column_letter(i + 1)}{k0 + 1}", h, F_B, fill=FILL_H, wrap=True)
KON = [
    ("K1 — 4 sabit sektör, bu antenlerle", "Mevcut mimari; anten değişir",
     "V1 ≈ 160 W, V2 ≈ 185 W, V3 ≈ 120 W (Ozet §B)", "Sağlanmaz: Az ≈ %22–35, El ±30° yok", "Var (SP4T ile µs düzeyinde)",
     "Kütle 30 kg'ı aşar; gereksinimler gevşetilmeli (EHS-SA-003/031)"),
    ("K2 — Mekanik yönlendirme (gimbal)", "Ön ve arka birer gimballi horn; yön RWR/DOA'dan",
     "K1 ile aynı (ana hüzme kazancı)", "Sağlanır (gimbal açı aralığında)",
     "Zayıf: aynı anda tek yön; mekanik dönüş ms–s", "Gimbal + kontrol kütlesi; DOA ≤ ≈ 3° gerekir; yeni LA/PA bileşeni"),
    ("K3 — Çok hüzmeli dizi (Rotman lens / anahtarlı hüzme)", "Sektör başına N hüzme; hüzme seçimi µs",
     "Lens kaybı (≈ 1–2 dB) eklenir; dizi kazancı yüksek", "Sağlanır", "Var (hüzme anahtarlama µs)",
     "En karmaşık ve ağır; ALQ-184 yaklaşımı; geniş bant lens geliştirmesi"),
    ("K4 — Geniş hüzmeli özel anten (≈ 6–7 dBi, 90° × 45°)", "Mevcut mimari; sabit hüzme genişlikli özel horn",
     "Artar: doğrusal ≈ 224–299 W, dairesel ≈ 560 W (önceki analiz)", "Sağlanır (taban konsepti)",
     "Var", "Özel geliştirme ama düşük risk; AS-48461 değil"),
]
for i, rowv in enumerate(KON):
    for j, s in enumerate(rowv):
        cell(wsK, f"{get_column_letter(j + 1)}{k0 + 2 + i}", s, wrap=True)
    wsK.row_dimensions[k0 + 2 + i].height = 48
widths(wsK, [44, 30, 30, 30, 30, 40])

# ---------------------------------------------------------------- Kaynaklar
cell(wsS, "A1", "Kaynaklar ve model notları", F_T)
SRC = [
    ("V1", "L3Harris AS-48461 Series veri sayfası (04/2020)",
     "https://www.l3harris.com/sites/default/files/2020-09/antenna-as-48461-series-sas.pdf",
     "2–18 GHz; 5–18 dBi; HPBW 60°–10° nom.; çapraz pol. −20 dB maks.; port izolasyonu ≥ 25 dB (4–18 GHz); faz izleme ±17°; "
     "genlik izleme ±1,5 dB; VSWR 2,5:1; -07: 200 W CW her konnektör; SMA dişi; 4,4 lb; hibritli/anahtarlı sürümler (-03/-04/-05) 10 W."),
    ("Bilgi", "CAES/Frontgrade 127RH1 (bilgi aracı listesi; jet entegrasyonu adayı)",
     "https://www.everythingrf.com/products/waveguide-horn-antennas/cobham-advanced-electronic-solutions/617-1290-127rh1",
     "7–18 GHz; 5–8 dBi; E 30°, H 60°; doğrusal; EW; VSWR 2,5:1; WRD650 dalga kılavuzu arayüzü; 6,00 × 2,50 × 1,10 in; 15 oz "
     "(arama özetleri; sayfa bot korumalı, caes.com sertifika hatası). Güç ve frekansa göre kazanç yok. Frontgrade genel ifadesi: "
     "port başına 500 W CW'ye kadar hornlar."),
    ("V2", "Narda-MITEQ 4096, 90° hibrit 6–18 GHz", "https://www.nardamiteq.com/hybrids-90-degree-sma-f-6-to-18-ghz-125-watt-high-power/",
     "125 W ortalama (kasa ≤ 85 °C), 3 kW tepe, kayıp ≤ 0,75 dB, izolasyon ≥ 17 dB; özel sipariş. V2 için yetersiz (≥ 250 W gerekli)."),
    ("V3", "RLC Electronics 18 GHz yüksek güçlü SPDT", "https://www.rfglobalnet.com/doc/ghz-high-power-spdt-switch-0001",
     "18 GHz'te 125 W (koşullar teyit edilmeli)."),
    ("V3", "CPI Beverly Microwave 8–18 GHz anahtar", "https://pdf.directindustry.com/pdf/cpi/8-18-ghz-switch/33711-202033.html",
     "8–18 GHz, 150 W CW (6–8 GHz yok)."),
    ("Model", "Hüzme yaklaşımı", "", "Kayıp ≈ 12·(θ/HPBW)² dB (Gauss); 12 dB'de kesildi; yan lob tabanı 30 dB. V1/V2 frekans "
     "değerleri katalog uç değerlerinden log-frekans interpolasyonu (TBR)."),
    ("Model", "MPM DC modeli", "", "TWT'li: MPM_PA_Butceler §4 (TWT %40, EPC %88, ısıtıcı 8 W, SSPA 15 W, kontrol+LV 12 W). "
     "V1/V2 aynı modelle ölçeklenir."),
    ("Model", "Polarizasyon", "", "Dairesel → doğrusal: 3 dB ort. (AR 3 dB ile 1,8–4,8 dB). Doğrusal → doğrusal: cos²ψ "
     "(30° yatış 1,25 dB). Port izleme ±1,5 dB / ±17° ile AR ≈ 3 dB (V1)."),
]
for i, h in enumerate(["Varyant", "Kaynak", "URL", "Kullanılan değerler / not"]):
    cell(wsS, f"{get_column_letter(i + 1)}3", h, F_B, fill=FILL_H)
for i, rowv in enumerate(SRC):
    for j, s in enumerate(rowv):
        cell(wsS, f"{get_column_letter(j + 1)}{4 + i}", s, wrap=True)
    wsS.row_dimensions[4 + i].height = 48
widths(wsS, [10, 40, 50, 90])

# ---------------------------------------------------------------- Jet (gövde içi dağıtık; anten konfigürasyonu taban/V1–V3)
wsJ = wb.create_sheet("Jet", 1)
JC = {"J0": "B", "J1": "C", "J2": "D", "J3": "E", "J4": "F", "JP1": "G", "JP4": "H"}
POD = ("JP1", "JP4")
cell(wsJ, "A1", "Jet varyantları (kullanıcı kararları 2026-11-30): J0–J4 gövde içi dağıtık (anten konfigürasyonu taban / V1 / "
     "V2 / V3 ve 127RH1); JP1/JP4 jete takılan pod (ön/arka 1'er anten, J1 / J4 anteni)", F_T)
cell(wsJ, "A2", "Mavi = girdi, siyah = formül, yeşil = Ozet/Girdiler bağlantısı. Değerler TBR (K-J-01…04). "
     "Varyant dosyaları: Tasarimlar/Ucak/J0…J4_*.xlsx, JP1/JP4_Pod_*.xlsx", F_NOTE)
for c, t in zip("ABCDEFGHIJ", ["Parametre"] + [JET_HDR[j] for j in JC] + ["Birim", "Not"]):
    cell(wsJ, f"{c}4", t, F_B, fill=FILL_H, wrap=True)
wsJ.row_dimensions[4].height = 45
JR = {}


def jrow(key, lab, vals, unit="", note="", fmt=None):
    r = 5 + len(JR)
    JR[key] = r
    cell(wsJ, f"A{r}", lab, wrap=True)
    for j, c in JC.items():
        val = vals[j] if isinstance(vals, dict) else vals(j)
        if isinstance(val, str):
            for k, rr in JR.items():
                val = val.replace(f"[{k}]", f"{c}{rr}")
        if isinstance(val, str) and val.startswith("="):
            font = F_LINK if (val.startswith("=Ozet!") or val.startswith("=Girdiler!")) and not any(
                o in val[1:] for o in "+-*/^(") else F_FX
        else:
            font = F_IN
        cell(wsJ, f"{c}{r}", val, font, fmt, wrap=isinstance(val, str) and not val.startswith("="))
    cell(wsJ, f"I{r}", unit)
    cell(wsJ, f"J{r}", note, F_NOTE, wrap=True)


def oz(key, j):
    return f"=Ozet!{OC[JET[j]]}{O[key]}"


def ozp(key, j):
    """Pod sütunlarında (JP) gövde içi Ozet değeri geçerli değil: pod girdisi (anten_model PV)."""
    return pv(key, j) if j in POD else oz(key, j)


jrow("esl", "MALE eşleniği (anten konfigürasyonu)", {j: JET[j] for j in JC})
jrow("kons", "Kurulum / kapsama", {**{j: "Gövde içi; 4 sabit anten" for j in ("J0", "J1", "J2", "J3", "J4")},
                                   **{j: "Harici pod; ön + arka 1'er anten" for j in POD}}, "", "Pod: RWR ön/arka sektör")
jrow("yatis", "Yatış zarfı (polarizasyon kaybı için)", {j: YATIS_J for j in JC}, "°", "Jet manevra zarfı, TBR (MALE: ±30°)", "0")
jrow("pol", "Polarizasyon kaybı, tasarım değeri",
     {"J0": oz("pol", "J0"), "J1": oz("pol", "J1"), "J2": oz("pol", "J2"),
      "J3": "=-20*LOG10(COS(RADIANS(MIN([yatis],45))))", "J4": oz("pol", "J4"), "JP1": oz("pol", "JP1"),
      "JP4": oz("pol", "JP4")}, "dB",
     "J1: düz uçuşta 3 dB, ±45° yatışta dik polarizasyona sıfır (K-J1-04); J2: dairesel, yatıştan bağımsız; "
     "J3: H/V'den uygun olanı seçilir, en kötü uyumsuzluk min(yatış, 45°); J4: J1 gibi ±45° eğik", "0.00")
jrow("extra", "Ek kayıp (hibrit / anahtar)", lambda j: oz("extra", j), "dB", "", "0.0")
jrow("lline", "RF anahtar + kablo kaybı, 18 GHz", lambda j: ozp("lline", j), "dB", "Pod: SPDT + kısa kablo", "0.0")
jrow("gmin", "Bant içi en düşük kazanç", lambda j: oz("gmin", j), "dBi", "", "0.0")
jrow("L", "Toplam kayıp", lambda j: f"=[lline]+{GA['marj']}+[pol]+[extra]", "dB", "", "0.00")
jrow("preq", "Gereken MPM çıkış gücü", lambda j: f"=10^(({GA['erp']}+[L]-[gmin])/10)", "W", "", "0.0")
jrow("psel", "Seçilen MPM çıkış gücü", {"J0": 150, **{j: "=CEILING([preq],5)" for j in ("J1", "J2", "J3", "J4", "JP1", "JP4")}}, "W",
     "J0: taban 150 W (girdi)", "0")
jrow("besl", "MPM primer beslemesi", {"J0": "28 VDC", "J1": "28 VDC", "J2": "28 VDC", "J3": "28 VDC",
                                      "J4": "115/200 VAC 3 faz 400 Hz (4. nesil jet uçağı uyumlu)",
                                      "JP1": "Pod iç 28 VDC (pylon 115/200 VAC 3 faz → güç modülü)",
                                      "JP4": "Pylon 115/200 VAC 3 faz 400 Hz, doğrudan"}, "", "MIL-STD-704F; 4. nesil jet uçağında 270 VDC yok")
jrow("acfe", "AC giriş katı (PFC) verimi", {j: pv("acfe", j) for j in JC}, "", "Yalnız AC girişli MPM (J4), TBR", "0%")
jrow("dc", "MPM giriş gücü, yayın",
     lambda j: f"=([psel]*10^({GA['lout']}/10)/{GA['etwt']}/{GA['eepc']}+{GA['heat']}/{GA['eepc']}+{GA['sspa']}+{GA['ctrl']})/[acfe]",
     "W", "Kalibre model (TWT %33); J4: PFC kaybı dahil", "0.0")
jrow("ifaz", "MPM besleme akımı, yayın", {**{j: "=[dc]/28" for j in ("J0", "J1", "J2", "J3", "JP1")},
                                           "J4": "=[dc]/(SQRT(3)*200*0.95)", "JP4": "=[dc]/(SQRT(3)*200*0.95)"}, "A",
     "28 VDC: bara akımı; J4: faz akımı rms (PF 0,95, TBR)", "0.0")
jrow("isi", "MPM ısı atımı, yayın", lambda j: "=[dc]-[psel]", "W", "", "0.0")
jrow("dcoth", "Diğer yüklerin yayın DC'si", lambda j: ozp("dcoth", j), "W", "Pod: RWR 70 + Jammer 125 + SPDT 5 + fan 40", "0")
jrow("conv", "Pod güç modülü verimi (pylon → 28 VDC)", lambda j: ozp("conv", j), "", "Gövde içinde 1 (PDU kaybı diğer yüklerde)",
     "0%")
jrow("sysdc", "Sistem yayın gücü, platformdan", lambda j: "=[dcoth]/[conv]+[dc]/IF([acfe]<1,1,[conv])", "W",
     "MPM AC girişliyse güç modülünden geçmez", "0")
jrow("ipylon", "Platform AC faz akımı (115/200 VAC, PF 0,95)",
     {**{j: "-" for j in ("J0", "J1", "J2", "J3")}, "J4": "=[dc]/(SQRT(3)*200*0.95)",
      **{j: "=[sysdc]/(SQRT(3)*200*0.95)" for j in POD}}, "A",
     "Pod: pylon toplamı (MIL-STD-1760 sınıf I ≈ 10 A/faz, TBR); J4: yalnız MPM", "0.0")
jrow("sysdcok", "Kontrol (EHS-SA-022)", lambda j: f'=IF([sysdc]<={GA["dclim"]},"UYGUN","AŞIM")')
jrow("mtah", "MPM kütle tahsisi", {"J0": oz("mtah", "J0"), "J1": oz("mtah", "J1"), "J2": oz("mtah", "J2"),
                                   "J3": f"={PV['mmpm']['J3']}+{GA['mres']}", "J4": oz("mtah", "J4"),
                                   **{j: f"={PV['mmpm'][j]}+{GA['mres']}" for j in POD}}, "kg",
     "J3: 180 W TWT sınıfı, 4,7 kg tahmin + rezerv (varyant dosyası EHS-PA-018)", "0.0")
jrow("sysm", "Sistem kütlesi",
     lambda j: (f"={oz('moth', j)[1:]}+[mtah]+{oz('amt', j)[1:]}+{oz('mext', j)[1:]}" if j not in POD else
                f"={pv('moth', j)}+[mtah]+2*{PV['akg'][j]}+{pv('mext', j)}"), "kg",
     "Pod: yapı/radom/soğutma 11 + güç modülü 3,5 + RWR 4,5 + Jammer 5 + SPDT 1,5 + RX/RWR ant. 1 + MPM + 2 TX anten", "0.0")
jrow("sysmok", "Kontrol (EHS-SA-023)", lambda j: f'=IF([sysm]<={GA["mlim"]},"UYGUN","AŞIM")')
ort = [("irt", "Operasyon irtifası", "0–50.000 ft (MALE 0–30.000 ft)"),
       ("sic", "Ortam sıcaklığı", "−54…+71 °C (MALE +55 °C)"),
       ("tit", "Titreşim (MIL-STD-810H 514.8)", "Kat. 12 jet (MALE Kat. 13 pervaneli); 519.8 top atışı TBR"),
       ("ivme", "İvme (513.8) operasyonel / yapısal", "9 g / 13,5 g (MALE 3 / 4,5 g)"),
       ("gorev", "Görev süresi", "≥ 8 saat (MALE 24 saat)")]
for k, lab, t in ort:
    jrow(k, lab, {j: t for j in JC}, "", "Tüm jet varyantlarında ortak, TBR (K-J-01)")
jrow("risk", "Varyanta özgü sonuç", {
    "J0": "MALE tabanla aynı güç ve bütçe; yalnız ortam gereksinimleri değişir.",
    "J1": "Güç MALE V1 ile aynı (160 W), ama sabit ±45° eğik polarizasyon manevrada sıfıra düşebilir (K-J1-04): "
          "manevra yapan jet için zayıf seçenek.",
    "J2": "Dairesel polarizasyon yatıştan bağımsız; güç MALE V2 ile aynı (185 W); özel hibrit riski sürer.",
    "J3": "±60° yatışta en kötü polarizasyon kaybı 3 dB → MPM 120 → 180 W; hazır SPDT'ler (125/150 W) yetmez, "
          "≥ 230 W özel anahtar gerekir (K-J3-03).",
    "J4": "Geniş hüzme kapsamayı %22–35'ten %55–68'e, El ±30° kenar ERP'sini ≈ 0'dan ≈ 20,5 dBW'a çıkarır; ama 5 dBi "
          "kazanç için MPM 745 W (konvansiyonel TWT, giriş ≈ 3,0 kW, ısı ≈ 2,3 kW); MPM 115/200 VAC 3 fazdan (≈ 9,2 A/faz, "
          "4. nesil jet uçağı uyumlu); 6–7 GHz yok, güç taşıma yayımlanmamış (K-J4-04…07).",
    "JP1": "MALE pod (P) ile aynı güç (135 W) ve kütle; kapsama ön/arka ±9° koni. Pylon 115/200 VAC 3 faz (4. nesil jet uçağı uyumlu, "
           "≈ 2,6 A/faz); ±45° eğik polarizasyon manevrada sıfıra düşebilir (K-JP1-06).",
    "JP4": "Geniş hüzme koniyi ±9°'den ±24°'ye genişletir; ama MPM 635 W (konvansiyonel TWT, AC'den doğrudan), pod ≈ 2,9 kW "
           "ve ≈ 39 kg; 6–7 GHz yok, güç taşıma yayımlanmamış (K-JP4-07…09)."}, "", "")
wsJ.row_dimensions[JR["risk"]].height = 105
widths(wsJ, [44, 26, 26, 26, 26, 26, 26, 26, 8, 60])
wsJ.freeze_panes = "B5"

OUT.parent.mkdir(exist_ok=True)
wb.save(OUT)

# ---------------------------------------------------------------- konsol özeti
print("kaydedildi:", OUT)
for v in VAR:
    x = R[v]
    print(f"{v:6s} Gmin {x['gmin']:5.1f} Gmax {x['gmax']:5.1f} Az {x['azmin']:4.1f}-{x['azmax']:4.1f} El {x['elmin']:4.1f} | "
          f"L {x['L']:.2f} Preq {x['preq']:6.1f} W Psel {x['psel']:4.0f} W | {x['tech']} amp {x['pamp']:.1f} W "
          f"DC {x['dc']:.1f} W ısı {x['heat']:.1f} W verim {100 * x['eff']:.1f}% lin {x['lin']:.1f} dB | "
          f"ERP {x['erpmin']:.2f}/{x['erpmax']:.2f} | sysDC {x['sysdc']:.0f} sysM {x['sysm']:.1f} | "
          f"cov6 {100 * x['cov'][0]:.0f}% cov10 {100 * x['cov'][FREQS.index(10)]:.0f}% cov18 {100 * x['cov'][-1]:.0f}% "
          f"covmin {100 * x['covmin']:.0f}% quad {x['quadmin']:.1f} el {x['elmin_erp']:.1f} | Nfix {x['naz']}x{x['nel']}="
          f"{x['nfix']} ({x['mfix']:.0f} kg) | xERP {x['xerp']:.1f}")
