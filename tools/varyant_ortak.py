"""Varyant çalışma kitaplarını tabandan (Tasarimlar/IHA/V0_Taban_IHA.xlsx) üretmek için ortak kitaplık.

Kural: taban dosyası hiçbir zaman değiştirilmez. Her varyant betiği tabanı yükler, farkları uygular ve
Tasarimlar/ altına ayrı bir dosya olarak kaydeder. Her değişiklik 'Varyant' sayfasındaki günlüğe yazılır.
"""
import math
import re
import sys
from copy import copy
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "Tasarimlar" / "IHA" / "V0_Taban_IHA.xlsx"
OUTDIR = ROOT / "Tasarimlar"
NC = 14
ORDER = ["EHS-SA", "EHS-LA", "EHS-PA", "MPM-SA", "MPM-LA", "MPM-PA", "ALT"]
UP = {"EHS-LA": "EHS-SA", "EHS-PA": "EHS-LA", "MPM-SA": "EHS-PA", "MPM-LA": "MPM-SA", "MPM-PA": "MPM-LA", "ALT": "MPM-PA"}
COL = {"id": 0, "seviye": 1, "baslik": 2, "metin": 3, "gerekce": 4, "ust": 5, "tahsis": 6, "dogr": 7, "deger": 8,
       "durum": 9, "not": 10, "kaynak": 11, "kapsam": 12, "kgerekce": 13}
REQ = re.compile(r"(?:EHS|MPM)-(?:SA|LA|PA)-\d{3}")
YEL = PatternFill("solid", fgColor="FFFF00")
NOF = PatternFill(fill_type=None)
FN = "Arial"


def tr(x, nd=1):
    """Sayıyı Türkçe ondalık virgülüyle yazar."""
    s = f"{x:.{nd}f}"
    if s.lstrip("-").strip("0.") == "":
        s = s.lstrip("-")
    return s.replace(".", ",").replace("-", "−")


class Varyant:
    def __init__(self, kod, baslik, ozet, tarih="2026-11-29"):
        self.kod, self.baslik, self.ozet, self.tarih = kod, baslik, ozet, tarih
        self.wb = load_workbook(BASE)
        g = self.wb["Gereksinimler"]
        self.rows = [[g.cell(r, c).value for c in range(1, NC + 1)] for r in range(2, g.max_row + 1) if g.cell(r, 1).value]
        self.style = [copy(g.cell(2, c)._style) for c in range(1, NC + 1)]
        self.byid = {r[0]: r for r in self.rows}
        self.log = []
        self.kaynak = f"Varyant {kod} ({tarih}): gerçek anten"
        self.etiket = f"Varyant {kod}"

    # ------------------------------------------------------------ gereksinim işlemleri
    def r(self, rid):
        if rid not in self.byid:
            raise KeyError(f"{self.kod}: {rid} yok")
        return self.byid[rid]

    def rep(self, rid, eski, yeni, alan=("metin", "deger")):
        row, n = self.r(rid), 0
        for a in alan:
            v = row[COL[a]]
            if isinstance(v, str) and eski in v:
                n += v.count(eski)
                row[COL[a]] = v.replace(eski, yeni)
        if n == 0:
            raise ValueError(f"{self.kod}: {rid} alanlarda ({alan}) '{eski}' bulunamadı")
        self.log.append((rid, "değişti", f"{eski} → {yeni}"))

    def set(self, rid, **kw):
        row = self.r(rid)
        for k, v in kw.items():
            row[COL[k]] = v
            self.log.append((rid, f"{k} yeniden yazıldı", str(v)[:160]))

    def note(self, rid, metin, acik=None):
        row = self.r(rid)
        ek = f"{self.etiket}: {metin}"
        if acik:
            ek = f"AÇIK KARAR {acik} ({self.etiket}): {metin}"
        row[COL["not"]] = (str(row[COL["not"]] or "") + " " + ek).strip()
        self.log.append((rid, "not", ek[:160]))

    def nxt(self, prefix):
        pat = re.compile(rf"^{re.escape(prefix)}-(\d{{3}})$")
        return max([int(m.group(1)) for x in self.rows if (m := pat.match(str(x[0])))] + [0]) + 1

    def add(self, lvl, baslik, metin, gerekce, ust, tahsis, dogr, deger, notu="", prefix=None,
            kapsam="Ortak", kg="Gerçek anten varyantı"):
        p = prefix or lvl
        i = f"{p}-{self.nxt(p):03d}"
        row = [i, lvl, baslik, metin, gerekce, ust, tahsis, dogr, deger, "TBR", notu, self.kaynak, kapsam, kg]
        self.rows.append(row)
        self.byid[i] = row
        self.log.append((i, "eklendi", baslik))
        return i

    def sil(self, ids, neden):
        hedef = set(ids)
        for i in ids:
            self.r(i)
        degisti = True
        while degisti:
            degisti = False
            for r in self.rows:
                if r[0] in hedef:
                    continue
                ps = REQ.findall(str(r[COL["ust"]] or ""))
                if ps and all(p in hedef for p in ps):
                    hedef.add(r[0])
                    degisti = True
        for r in self.rows:
            if r[0] in hedef:
                continue
            ust = str(r[COL["ust"]] or "")
            ps = [p.strip() for p in ust.split(",")]
            kalan = [p for p in ps if p not in hedef]
            if len(kalan) != len(ps):
                r[COL["ust"]] = ", ".join(kalan)
                self.log.append((r[0], "üst bağı silindi", ", ".join(p for p in ps if p in hedef)))
        for i in sorted(hedef):
            self.log.append((i, "silindi", neden))
        self.rows = [r for r in self.rows if r[0] not in hedef]
        self.byid = {r[0]: r for r in self.rows}
        return sorted(hedef)

    def toplu(self, seviyeler, alan, eski, yeni, regex=False):
        n = 0
        for r in self.rows:
            if r[1] not in seviyeler:
                continue
            v = r[COL[alan]]
            if not isinstance(v, str):
                continue
            w = re.sub(eski, yeni, v) if regex else v.replace(eski, yeni)
            if w != v:
                r[COL[alan]] = w
                n += 1
        if n:
            self.log.append((",".join(seviyeler), f"toplu {alan}", f"{eski} → {yeni} ({n} satır)"))
        return n

    def ara(self, seviyeler, desen, alanlar=("baslik", "metin", "deger", "tahsis")):
        pat = re.compile(desen)
        out = []
        for r in self.rows:
            if r[1] in seviyeler:
                for a in alanlar:
                    if isinstance(r[COL[a]], str) and pat.search(r[COL[a]]):
                        out.append((r[0], a, r[COL[a]][:140]))
        return out

    # ------------------------------------------------------------ diğer sayfalar
    def hucre(self, sayfa, ref, deger, girdi=False):
        ws = self.wb[sayfa]
        eski = ws[ref].value
        ws[ref].value = deger
        if girdi:
            ws[ref].font = Font(name=FN, color="0000FF")
        self.log.append((f"{sayfa}!{ref}", "hücre", f"{eski} → {deger}"[:160]))

    def sayfa_rep(self, sayfa, eski, yeni, sutunlar=None):
        ws, n = self.wb[sayfa], 0
        for row in ws.iter_rows():
            for c in row:
                if sutunlar and c.column_letter not in sutunlar:
                    continue
                if isinstance(c.value, str) and not c.value.startswith("=") and eski in c.value:
                    c.value = c.value.replace(eski, yeni)
                    n += 1
        if n:
            self.log.append((sayfa, "toplu metin", f"{eski} → {yeni} ({n} hücre)"))
        return n

    # ------------------------------------------------------------ Arcadia model sayfaları (OA/LA/PA bileşen ve fonksiyonları)
    def model(self, sayfa, kimlik, **hucre):
        """A sütunu = kimlik olan satırın verilen sütunlarını yazar, ör. model("PA_Bilesenler", "PC-04", B="...")."""
        ws = self.wb[sayfa]
        for r in range(1, ws.max_row + 1):
            if ws.cell(r, 1).value == kimlik:
                for col, val in hucre.items():
                    eski = ws[f"{col}{r}"].value
                    ws[f"{col}{r}"].value = val
                    self.log.append((f"{sayfa}!{kimlik}", f"model {col}", f"{eski} → {val}"[:160]))
                return r
        raise KeyError(f"{self.kod}: {sayfa} sayfasında {kimlik} yok")

    def model_ekle(self, sayfa, degerler):
        ws = self.wb[sayfa]
        r = ws.max_row + 1
        for c, val in enumerate(degerler, 1):
            ws.cell(r, c).value = val
            ws.cell(r, c)._style = copy(ws.cell(r - 1, c)._style)
        self.log.append((f"{sayfa}!{degerler[0]}", "model satırı eklendi", str(degerler[1])[:160]))
        return r

    def model_rep(self, sayfa, eski, yeni, sutunlar=None):
        n = self.sayfa_rep(sayfa, eski, yeni, sutunlar)
        if not n:
            raise ValueError(f"{self.kod}: {sayfa} sayfasında '{eski}' bulunamadı")
        return n

    def satir_kopyala_stil(self, sayfa, kaynak_satir, hedef_satir, ncol):
        ws = self.wb[sayfa]
        for c in range(1, ncol + 1):
            ws.cell(hedef_satir, c)._style = copy(ws.cell(kaynak_satir, c)._style)

    def kk(self, kod, konu, aciklama, secenekler, etkilenen):
        k = self.wb["Acik_Kararlar"]
        kr = k.max_row + 1
        vals = [kod, konu, aciklama, secenekler, etkilenen, None, None]
        for c, v in enumerate(vals, 1):
            k.cell(kr, c).value = v
            k.cell(kr, c)._style = copy(k.cell(kr - 1, c)._style)
        k.cell(kr, 6).fill = YEL
        k.cell(kr, 7).fill = YEL
        self.log.append((kod, "açık karar", konu))

    def kk_not(self, kod, metin):
        k = self.wb["Acik_Kararlar"]
        for r in range(2, k.max_row + 1):
            if k.cell(r, 1).value == kod:
                c = k.cell(r, 3)
                c.value = (str(c.value or "") + f" [{self.etiket}: {metin}]").strip()
                self.log.append((kod, "açık karar notu", metin[:160]))
                return
        raise KeyError(kod)

    def rehber(self, metin):
        rh = self.wb["Rehber"]
        r = rh.max_row + 1
        rh.cell(r, 1).value = metin
        rh.cell(r, 1)._style = copy(rh.cell(r - 1, 1)._style)

    # ------------------------------------------------------------ kaydetme
    def _gereksinimler(self):
        g = self.wb["Gereksinimler"]
        merged = []
        for lvl in ORDER:
            merged += [x for x in self.rows if x[1] == lvl]
        merged += [x for x in self.rows if x[1] not in ORDER]
        for rr in range(2, max(g.max_row, len(merged) + 1) + 1):
            for c in range(1, NC + 1):
                g.cell(rr, c).value = None
        for i, row in enumerate(merged):
            rr = 2 + i
            for c in range(1, NC + 1):
                x = g.cell(rr, c)
                x._style = copy(self.style[c - 1])
                x.value = row[c - 1]
            g.cell(rr, 10).fill = YEL if "AÇIK KARAR" in str(row[10]) else NOF
        wi = self.wb["Izlenebilirlik"]
        st = [copy(wi.cell(2, c)._style) for c in range(1, 5)]
        fr = [x for x in range(2, wi.max_row + 1) if str(wi.cell(x, 1).value).startswith(("ALT YOK sayısı", "Not:"))]
        foot = [(wi.cell(x, 1).value, copy(wi.cell(x, 1)._style), wi.cell(x, 3).value, copy(wi.cell(x, 3)._style)) for x in fr]
        for x in range(2, wi.max_row + 1):
            for c in range(1, 5):
                wi.cell(x, c).value = None
        for i, row in enumerate(merged):
            x = 2 + i
            lvl, tah = row[1], str(row[6])
            f = ('="Yaprak (doğrulama seviyesi)"' if lvl == "ALT" else '=IF(C%d=0,"%s","OK")' % (
                x, "Kapsam dışı CI (kendi spec'i)" if lvl == "EHS-PA" and "PC-03" not in tah else "ALT YOK"))
            for c, v in enumerate([row[0], lvl, f'=COUNTIF(Gereksinimler!$F$2:$F$1000,"*"&A{x}&"*")', f], 1):
                wi.cell(x, c).value = v
                wi.cell(x, c)._style = copy(st[c - 1])
        end = 1 + len(merged)
        for j, (a, sa_, cval, sc_) in enumerate(foot):
            x = end + 2 + j
            wi.cell(x, 1).value, wi.cell(x, 1)._style = a, sa_
            if cval:
                wi.cell(x, 3).value = f'=COUNTIF(D2:D{end},"ALT YOK")'
                wi.cell(x, 3)._style = sc_
        return merged

    def _varyant_sayfasi(self, parametreler):
        if "Varyant" in self.wb.sheetnames:
            del self.wb["Varyant"]
        ws = self.wb.create_sheet("Varyant", 0)
        B = Font(name=FN, bold=True)
        T = Font(name=FN, bold=True, size=13)
        N = Font(name=FN)
        H = PatternFill("solid", fgColor="D9E1F2")
        W = Alignment(wrap_text=True, vertical="top")
        ws["A1"] = f"{self.kod} — {self.baslik}"
        ws["A1"].font = T
        ws["A2"] = ("Bu dosya tabandan (Tasarimlar/IHA/V0_Taban_IHA.xlsx, teorik 9 dBi anten) tools/varyant_*.py betiğiyle "
                    "üretilir; elle düzenlenmez. Ortak değişiklikler tabanda yapılır ve betik yeniden çalıştırılır.")
        ws["A3"] = self.ozet
        for c in ("A2", "A3"):
            ws[c].font = N
            ws[c].alignment = W
        ws.merge_cells("A2:D2")
        ws.merge_cells("A3:D3")
        ws.row_dimensions[2].height = 30
        ws.row_dimensions[3].height = 75
        r = 5
        ws.cell(r, 1, "Varyant parametreleri").font = B
        r += 1
        for i, h in enumerate(["Parametre", "Değer", "Not"]):
            c = ws.cell(r, i + 1, h)
            c.font, c.fill = B, H
        for p in parametreler:
            r += 1
            for i, v in enumerate(p):
                c = ws.cell(r, i + 1, v)
                c.font, c.alignment = N, W
        r += 2
        ws.cell(r, 1, f"Tabana göre değişiklik günlüğü ({len(self.log)} kayıt)").font = B
        r += 1
        for i, h in enumerate(["Yer / ID", "İşlem", "Ayrıntı"]):
            c = ws.cell(r, i + 1, h)
            c.font, c.fill = B, H
        for (yer, isl, ayr) in self.log:
            r += 1
            for i, v in enumerate((yer, isl, ayr)):
                c = ws.cell(r, i + 1, v)
                c.font, c.alignment = N, W
        for col, w in zip("ABCD", (34, 28, 100, 20)):
            ws.column_dimensions[col].width = w
        ws.freeze_panes = "A5"

    def kontrol(self):
        ids = {r[0]: r[1] for r in self.rows}
        tah = {r[0]: str(r[6]) for r in self.rows}
        bad, wrong, child = [], [], {i: 0 for i in ids}
        for r in self.rows:
            if r[1] == "EHS-SA":
                continue
            ps = REQ.findall(str(r[5] or ""))
            if not ps:
                bad.append((r[0], r[5]))
            for p in ps:
                if p not in ids:
                    bad.append((r[0], p))
                elif ids[p] != UP[r[1]]:
                    wrong.append((r[0], p))
                else:
                    child[p] += 1
        cocuksuz = [i for i, c in child.items() if c == 0 and ids[i] != "ALT"
                    and not (ids[i] == "EHS-PA" and "PC-03" not in tah[i])]
        from collections import Counter
        say = Counter(ids.values())
        return dict(sayilar=dict(say), toplam=len(ids), hatali_ust=bad, yanlis_seviye=wrong, cocuksuz=cocuksuz,
                    acik=[r[0] for r in self.rows if "AÇIK KARAR" in str(r[10])])

    def kaydet(self, dosya, parametreler):
        k = self.kontrol()
        if k["hatali_ust"] or k["yanlis_seviye"] or k["cocuksuz"]:
            raise SystemExit(f"{self.kod} zincir hatası: {k}")
        self._gereksinimler()
        self._varyant_sayfasi(parametreler)
        yol = OUTDIR / dosya
        yol.parent.mkdir(parents=True, exist_ok=True)
        self.wb.save(yol)
        print(f"{self.kod}: {yol.name} | {k['toplam']} gereksinim {k['sayilar']} | açık karar notlu: {len(k['acik'])} | "
              f"günlük {len(self.log)} kayıt")
        return yol


# ---------------------------------------------------------------- ortak mühendislik modeli
def mpm_twt(P, lout=0.5, etwt=0.40, eepc=0.88, heat=8, sspa=15, ctrl=12):
    """TWT'li MPM: P = flanşta doymuş güç (W)."""
    pt = P * 10 ** (lout / 10)
    beam = pt / etwt
    epc_loss = beam * (1 / eepc - 1)
    dc = beam + epc_loss + heat / eepc + sspa + ctrl
    return dict(pt=pt, beam=beam, epc_loss=epc_loss, epc_heat=epc_loss + heat / eepc - heat, dc=dc, heat_tot=dc - P,
                twt_heat=beam - pt + heat, out_heat=pt - P)


def yukari(x, adim):
    return math.ceil(x / adim - 1e-9) * adim
