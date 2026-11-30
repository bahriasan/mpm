"""Özet sunumu verisi: bütün tasarımların genel tablosu + her MPM için datasheet değerleri (MPM seviyesi, MPM-SA).

Değerler her tasarımın kendi çalışma kitabından (Gereksinimler sayfası) ve ortak modelden (tools/anten_model.py) okunur.
Çıktı: JSON (stdout veya verilen dosya). Sunumu tools/sunum_uret.py üretir.
"""
import json
import math
import re
import sys
from pathlib import Path

from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")
from anten_model import GV, PV, pv  # noqa: E402
from varyantlar import ANT, M, koni_bilgi  # noqa: E402
from varyant_ortak import tr  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / "Tasarimlar"
TASARIMLAR = [  # (kod, platform, kurulum, dosya, model anahtarı)
    ("V0", "MALE İHA", "Gövde içi", "IHA/V0_Taban_IHA.xlsx", "Taban"),
    ("V1", "MALE İHA", "Gövde içi", "IHA/V1_QuadRidge_EgikTekPort.xlsx", "V1"),
    ("V2", "MALE İHA", "Gövde içi", "IHA/V2_QuadRidge_Dairesel_Hibrit.xlsx", "V2"),
    ("V3", "MALE İHA", "Gövde içi", "IHA/V3_QuadRidge_HV_Anahtar.xlsx", "V3"),
    ("P", "MALE İHA", "Pod", "IHA/P_Pod_OnArka.xlsx", "P"),
    ("J0", "Jet uçağı", "Gövde içi", "Ucak/J0_Taban_Jet.xlsx", "J0"),
    ("J1", "Jet uçağı", "Gövde içi", "Ucak/J1_QuadRidge_EgikTekPort_Jet.xlsx", "J1"),
    ("J2", "Jet uçağı", "Gövde içi", "Ucak/J2_QuadRidge_Dairesel_Hibrit_Jet.xlsx", "J2"),
    ("J3", "Jet uçağı", "Gövde içi", "Ucak/J3_QuadRidge_HV_Anahtar_Jet.xlsx", "J3"),
    ("JP1", "Jet uçağı", "Pod", "Ucak/JP1_Pod_QuadRidge_Jet.xlsx", "JP1"),
]
SIGMA = {"MALE İHA": 1, "Jet uçağı": 2}  # RCS kabulü (m²), kullanıcı kararı 2026-11-30; notional, gerçek değer gizli
ANTEN = {  # kısa anten / polarizasyon tanımı (genel tablo)
    "V0": ("Teorik 9 dBi, 90° × 45°", "Belirtilmemiş, kayıp yok sayıldı"),
    "V1": ("AS-48461-07, tek port", "±45° eğik doğrusal"),
    "V2": ("AS-48461-07 + 90° hibrit", "Dairesel"),
    "V3": ("AS-48461-07 + SPDT anahtar", "H/V seçilebilir"),
    "P": ("AS-48461-07, tek port", "±45° eğik doğrusal"),
    "J0": ("Teorik 9 dBi, 90° × 45°", "Belirtilmemiş, kayıp yok sayıldı"),
    "J1": ("AS-48461-07, tek port", "±45° eğik doğrusal"),
    "J2": ("AS-48461-07 + 90° hibrit", "Dairesel"),
    "J3": ("AS-48461-07 + SPDT anahtar", "H/V seçilebilir"),
    "JP1": ("AS-48461-07, tek port", "±45° eğik doğrusal"),
}


def gereksinimler(wb):
    g = wb["Gereksinimler"]
    return {g.cell(r, 1).value: dict(baslik=g.cell(r, 3).value, metin=str(g.cell(r, 4).value or ""),
                                     deger=str(g.cell(r, 9).value or ""))
            for r in range(2, g.max_row + 1) if g.cell(r, 1).value}


def d(R, rid):
    t = R[rid]["deger"].replace("≥", "≥ ").replace("≤", "≤ ").replace("  ", " ").strip()
    t = re.sub(r"(\d+) %", r"%\1", t)                                 # 24 % -> %24
    t = re.sub(r"(?<![\d.,])(\d)(\d{3})(?![\d.,])", r"\1.\2", t)     # 3040 -> 3.040
    if re.fullmatch(r"[\d.]+/\d+/\d+ W", t):                          # 3.040/120/80 W
        t = t.replace("/", " / ")
    return t


def sayi(t):
    m = re.search(r"[\d.]+(?:,\d+)?", t.replace(".", "") if re.search(r"\d\.\d{3}", t) else t)
    return float(m.group(0).replace(",", ".")) if m else None


def erp_zinciri(kod, mk, m, P, sg_dbm, kap):
    """Anten dahil güç: MPM flanşı → anten girişi (RF yolu sonrası) → ERP (ana hüzme). Tasarım marjı (1 dB) düşülmez:
    beklenen değerdir; EHS-SA-002'deki ERP gereksinimi (İHA 28 dBW, jet 31 dBW) bu marjla boyutlandırıldı."""
    yol = pv("lline", mk)
    ek, pol = PV["extra"][mk], PV["pol"][mk]
    g0, g1 = (9.0, 9.0) if mk in ("Taban", "J0") else (m["gmin"], m["gmax"])
    sat = 10 * math.log10(P * 1000)
    out = {"yol": yol, "ek": ek, "pol": pol, "g0": g0, "g1": g1, "kap": kap}
    for ad, dbm in (("sat", sat), ("sg", sg_dbm)):
        giris = dbm - yol - ek
        out[ad] = dict(flans=dbm, giris=giris, erp0=giris - pol + g0, erp1=giris - pol + g1)
    return out


def veri():
    out = []
    for kod, plat, kur, dosya, mk in TASARIMLAR:
        wb = load_workbook(T / dosya)
        R = gereksinimler(wb)
        m = M[mk]
        P = sayi(d(R, "MPM-SA-002"))
        dclim = sayi(d(R, "MPM-SA-028"))
        pt = int(P * 10 ** 0.05 + 0.5)
        ac = "115" in d(R, "MPM-SA-027")
        konv = pt > 250
        A = ANT.get(kod, {})
        pod = kur == "Pod"
        n = 2 if pod else 4
        yon = "ön 0° / arka 180°" if pod else ("±45° / ±135°" if kod in ("V0", "J0") else "30/150/210/330°")
        if kod in ("V0", "J0"):
            kap = "Az 360°, El ±30° (teorik)"
        elif pod:
            kap = f"Ön/arka koni ±{A.get('koni', math.floor(koni_bilgi(mk)['th_min'][0]))}°"
        else:
            kap = f"Az %{100 * m['covin_min']:.0f}–{100 * m['covin_max']:.0f}"
        sysm, sysdc = m["sysm"], m["sysdc"]
        if kod in ("V0", "J0"):
            sysm, sysdc = 28.5, (pv("dcoth", mk) + dclim)
        vib = re.search(r"Kategori (\d+)", R["MPM-SA-034"]["metin"])
        ivm = re.findall(r"\((\d+(?:,\d+)?) g", R["MPM-SA-050"]["metin"])
        ozet = (wb["Varyant"]["A1"].value if "Varyant" in wb.sheetnames else "Taban (V0): teorik 9 dBi anten, 4 sabit anten")
        uyg = f"{plat}, {kur.lower()}; {ANTEN[kod][0]} ({ANTEN[kod][1]}); {n} TX anten {yon}"
        sigma = SIGMA[plat]                                  # RCS kabulü, kullanıcı kararı 2026-11-30 (notional)
        hedef, emin = pv("erp", mk), pv("erpmin", mk)
        out.append(dict(
            kod=kod, platform=plat, kurulum=kur, dosya=dosya.split("/")[-1], ozet=ozet, uygulama=uyg,
            anten=ANTEN[kod][0], pol=ANTEN[kod][1], ntx=f"{n} ({yon})", kapsama=kap,
            sigma=sigma, hedef=hedef, emin=emin,
            P=P, Pdbm=round(10 * math.log10(P * 1000), 1), pt=pt, dclim=dclim,
            yukseltec=("Konvansiyonel TWT + SSPA" if konv else "Mini-TWT + SSPA"),
            besleme=("115/200 VAC 3 faz 400 Hz" if ac else ("28 VDC (pod iç bara)" if pod else "28 VDC")),
            kutle=sayi(d(R, "MPM-SA-037")), hacim=sayi(d(R, "MPM-SA-038")), isi=sayi(d(R, "EHS-PA-021")),
            lin=sayi(d(R, "MPM-SA-073")), verim=d(R, "MPM-SA-030"), sysm=round(sysm, 1), sysdc=round(sysdc),
            sysm_ok=sysm <= 30, sysdc_ok=sysdc <= 1050, erp=erp_zinciri(kod, mk, m, P, sayi(d(R, "MPM-SA-077")), kap),
            rf=[["Frekans aralığı", d(R, "MPM-SA-001")],
                ["Doymuş çıkış gücü (flanş)", f"{d(R, 'MPM-SA-002')} ({tr(10 * math.log10(P * 1000))} dBm)"],
                ["Bant içi güç düzlüğü", d(R, "MPM-SA-003")],
                ["RF giriş (doyum / lineer)", "0 ±3 dBm / −60…−10 dBm"],
                ["Lineer kazanç; ayar; doğruluk", d(R, "MPM-SA-073")],
                ["Lineer dinamik aralık", d(R, "MPM-SA-074").split(";")[-1].strip()],
                ["Sabit güç modu (P1dB − 3 dB)", d(R, "MPM-SA-077")],
                ["Faz tutarlılığı (AM/PM; gecikme)", d(R, "MPM-SA-076")],
                ["Çok ton IMD", d(R, "MPM-SA-043")],
                ["Harmonikler", d(R, "MPM-SA-044")],
                ["Bant içi gürültü (yayında)", d(R, "MPM-SA-066")],
                ["Giriş / çıkış VSWR", f"{d(R, 'MPM-SA-013')} / {d(R, 'MPM-SA-011')}"],
                ["Uyumsuz yük dayanımı", d(R, "MPM-SA-012")]],
            guc=[["Primer güç", d(R, "MPM-SA-027")],
                 ["Giriş gücü (yayın / B2 / B1)", d(R, "MPM-SA-028")],
                 ["Toplam verim", d(R, "MPM-SA-030")],
                 ["Isı atımı (yayın)", d(R, "EHS-PA-021")],
                 ["Açılış ani akımı", d(R, "MPM-SA-087")],
                 ["Isınma süresi", d(R, "MPM-SA-014")],
                 ["TX tepki / susturma", f"{d(R, 'MPM-SA-015')} / {d(R, 'MPM-SA-016')}"],
                 ["Sürekli çıkış", d(R, "MPM-SA-042")],
                 ["Mod geçişi (güç ±1 dB, faz ±5°)", d(R, "MPM-SA-070").split(";")[0]]],
            cevre=[["Taban plakası sıcaklığı", d(R, "MPM-SA-033")],
                   ["İrtifa; kısmi deşarj", d(R, "MPM-SA-032")],
                   ["Titreşim (MIL-STD-810H)", f"514.8 Kat. {vib.group(1) if vib else 'TBR'}"],
                   ["Şok (fonksiyonel / çarpma)", d(R, "MPM-SA-035")],
                   ["İvme (operasyonel / yapısal)", " / ".join(f"{x} g" for x in ivm) if ivm else d(R, "MPM-SA-050")],
                   ["EMC", "MIL-STD-461G"],
                   ["Kütle / hacim", f"{d(R, 'MPM-SA-037')} / {d(R, 'MPM-SA-038')}"],
                   ["MTBF / katot ömrü", f"{d(R, 'MPM-SA-039')} / {d(R, 'MPM-SA-040')}"]]))
    return out


if __name__ == "__main__":
    js = json.dumps(veri(), ensure_ascii=False, indent=1)
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(js, encoding="utf-8")
    else:
        print(js)
