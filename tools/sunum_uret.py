"""MPM özet sunumu: Sonuc/MPM_Ozet_Sunumu.pptx ve PDF'i.

İçerik: kapak; bütün tasarımların genel tablosu (platform → kurulum → anten alt modu); her MPM için bir sayfalık datasheet
(MPM seviyesi, MPM-SA gereksinimleri). Veri: tools/sunum_veri.py (çalışma kitaplarından). PDF: Microsoft PowerPoint (COM).
Kullanım (depo kökünde):  py tools/sunum_uret.py [--png <klasör>]   # --png: görsel kontrol için slayt resimleri
"""
import subprocess
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")
from sunum_veri import veri  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "Sonuc" / "MPM_Ozet_Sunumu.pptx"
BASLIK, GOVDE = "Cambria", "Calibri"
C = dict(dk1="1A1F2B", lt1="FFFFFF", dk2="14213D", lt2="EEF2F7", amber="E09F3E", teal="2A9D8F", kirmizi="C8553D",
         gri="5C6B89", acik="9DB4C0", cizgi="C9D1DC")
PLAT = {"MALE İHA": C["teal"], "Jet uçağı": C["amber"]}
W, H, M = 13.333, 7.5, 0.5


def rgb(h):
    return RGBColor.from_string(h)


def bin_(x):
    return f"{round(x):,}".replace(",", ".")


def tr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", ",")


def metin(sl, x, y, w, h, parcalar, boyut=14, renk="dk1", font=GOVDE, kalin=False, italik=False, hiza=PP_ALIGN.LEFT,
          dikey=MSO_ANCHOR.TOP, dolgu=None, ic=0.0, ad=None):
    """parcalar: str | [(metin, {kalin, renk, boyut, yeni_satir})]."""
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if ad:
        tb.name = ad
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = dikey
    for k in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, k, Inches(ic))
    if dolgu:
        tb.fill.solid()
        tb.fill.fore_color.rgb = rgb(C[dolgu])
    if isinstance(parcalar, str):
        parcalar = [(parcalar, {})]
    p = tf.paragraphs[0]
    p.alignment = hiza
    for t, o in parcalar:
        if o.get("yeni_satir"):
            p = tf.add_paragraph()
            p.alignment = hiza
        r = p.add_run()
        r.text = t
        f = r.font
        f.name, f.size = o.get("font", font), Pt(o.get("boyut", boyut))
        f.bold, f.italic = o.get("kalin", kalin), italik
        f.color.rgb = rgb(C.get(o.get("renk", renk), o.get("renk", renk)))
    return tb


def kutu(sl, x, y, w, h, renk, sekil=MSO_SHAPE.ROUNDED_RECTANGLE, cizgi=None, ad=None):
    s = sl.shapes.add_shape(sekil, Inches(x), Inches(y), Inches(w), Inches(h))
    if ad:
        s.name = ad
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(C[renk])
    if cizgi:
        s.line.color.rgb = rgb(C[cizgi])
        s.line.width = Pt(2)
    else:
        s.line.fill.background()
    if sekil == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.15
    s.shadow.inherit = False
    return s


def hucre(c, t, boyut=10, kalin=False, renk="dk1", dolgu=None, hiza=PP_ALIGN.LEFT):
    c.text = ""
    tf = c.text_frame
    tf.word_wrap = True
    c.margin_left = c.margin_right = Inches(0.05)
    c.margin_top = c.margin_bottom = Inches(0.02)
    c.vertical_anchor = MSO_ANCHOR.MIDDLE
    parcalar = t if isinstance(t, list) else [(t, {})]
    p = tf.paragraphs[0]
    p.alignment = hiza
    for tt, o in parcalar:
        r = p.add_run()
        r.text = tt
        r.font.name, r.font.size = GOVDE, Pt(boyut)
        r.font.bold = o.get("kalin", kalin)
        r.font.color.rgb = rgb(C[o.get("renk", renk)])
    if dolgu:
        c.fill.solid()
        c.fill.fore_color.rgb = rgb(C[dolgu])
    else:
        c.fill.background()


def tablo(sl, satir, x, y, colW, rowH, ad):
    gs = sl.shapes.add_table(len(satir), len(colW), Inches(x), Inches(y), Inches(sum(colW)), Inches(rowH * len(satir)))
    gs.name = ad
    tb = gs.table
    tb.first_row = tb.horz_banding = False
    for i, w in enumerate(colW):
        tb.columns[i].width = Inches(w)
    for r in tb.rows:
        r.height = Inches(rowH)
    return tb


def altlik(sl, n):
    metin(sl, M, H - 0.42, 6, 0.3, "MPM 6–18 GHz · tasarım varyantları özeti", boyut=10, renk="gri", ad="Altlık")
    metin(sl, W - M - 0.6, H - 0.42, 0.6, 0.3, str(n), boyut=10, renk="gri", hiza=PP_ALIGN.RIGHT, ad="Sayfa no")


def baslik(sl, parcalar, w=W - 2 * M):
    metin(sl, M, 0.3, w, 0.75, parcalar, boyut=28, renk="dk2", font=BASLIK, kalin=True, dikey=MSO_ANCHOR.MIDDLE, ad="Başlık")


def uret(D):
    pr = Presentation()
    pr.slide_width, pr.slide_height = Inches(W), Inches(H)
    bos = pr.slide_layouts[6]
    pr.core_properties.title = "MPM (6–18 GHz) tasarım varyantları — özet"
    # ---- kapak
    sl = pr.slides.add_slide(bos)
    sl.background.fill.solid()
    sl.background.fill.fore_color.rgb = rgb(C["dk2"])
    metin(sl, M, 2.3, W - 2 * M - 3, 1.3, "MPM (6–18 GHz) tasarım varyantları", boyut=40, renk="lt1", font=BASLIK, kalin=True,
          dikey=MSO_ANCHOR.BOTTOM, ad="Başlık")
    metin(sl, M, 3.8, W - 2 * M - 3, 1.6, [
        (f"Özet sunumu: 2 platform, {len(D)} tasarım, her biri için MPM datasheet'i", {"boyut": 18}),
        ("MALE İHA (V0–V3, P) · Jet uçağı (J0–J3, JP1) · Değerlerin çoğu TBR · 2026-11-30",
         {"boyut": 14, "yeni_satir": True}),
        ("RCS kabulü: İHA σ = 1 m² → ERP 28 dBW (58 dBm); jet σ = 2 m² → ERP 31 dBW (61 dBm). Tek TWT.",
         {"boyut": 14, "yeni_satir": True})], renk="acik", ad="Alt başlık")
    for i, (d, ad) in enumerate(((2.4, "Radar halkası dış"), (1.3, "Radar halkası iç"))):
        o = (2.4 - d) / 2
        kutu(sl, W - 3.3 + o, 0.9 + o, d, d, "dk2", MSO_SHAPE.OVAL, cizgi="amber", ad=ad)
    kutu(sl, W - 2.2, 2.0, 0.2, 0.2, "amber", MSO_SHAPE.OVAL, ad="Radar merkezi")
    # ---- genel tablo
    sl = pr.slides.add_slide(bos)
    baslik(sl, "Bütün tasarımlar: platform, kurulum ve anten alt modları")
    hd = ["Platform", "Kurulum", "Kod", "Anten", "Polarizasyon", "TX anten (yön)", "ERP hedefi · RCS σ",
          "Kapsama (≥ 23 / 26 dBW)", "MPM çıkışı", "Yükselteç", "MPM beslemesi", "MPM girişi", "Sistem kütle / güç"]
    colW = [0.8, 0.7, 0.45, 1.3, 1.0, 1.35, 0.9, 1.05, 0.7, 1.1, 1.0, 0.75, 1.23]  # toplam 12,33" = W − 2M
    tb = tablo(sl, [hd] + D, M, 1.2, colW, 0.38, "Genel tablo")
    for j, t in enumerate(hd):
        hucre(tb.cell(0, j), t, kalin=True, renk="lt1", dolgu="dk2", boyut=9)
    for i, x in enumerate(D, 1):
        kar = lambda ok, t: (t, {"kalin": not ok, "renk": "dk1" if ok else "kirmizi"})  # noqa: E731
        vals = [x["platform"], x["kurulum"], x["kod"], x["anten"], x["pol"], x["ntx"],
                f"{tr(x['hedef'], 0)} dBW · {x['sigma']} m²", x["kapsama"], f"{bin_(x['P'])} W",
                x["yukseltec"], x["besleme"], f"{bin_(x['dclim'])} W",
                [kar(x["sysm_ok"], f"{tr(x['sysm'])} kg"), (" / ", {}), kar(x["sysdc_ok"], f"{bin_(x['sysdc'])} W")]]
        for j, v in enumerate(vals):
            hucre(tb.cell(i, j), v, kalin=(j == 2), dolgu="lt1", boyut=9)
    # birleştirmeler: platform ve kurulum
    def birlestir(col, anahtar):
        i = 1
        while i <= len(D):
            j = i
            while j < len(D) and anahtar(D[j]) == anahtar(D[i - 1]):
                j += 1
            ust = tb.cell(i, col)
            if j > i:
                ust.merge(tb.cell(j, col))
            if col == 0:
                hucre(ust, D[i - 1]["platform"], kalin=True, renk="lt1", dolgu=None, hiza=PP_ALIGN.CENTER)
                ust.fill.solid()
                ust.fill.fore_color.rgb = rgb(PLAT[D[i - 1]["platform"]])
            else:
                hucre(ust, D[i - 1]["kurulum"], kalin=True, dolgu="lt2", hiza=PP_ALIGN.CENTER)
            i = j + 1
    birlestir(0, lambda x: x["platform"])
    birlestir(1, lambda x: (x["platform"], x["kurulum"]))
    metin(sl, M, H - 1.15, W - 2 * M, 0.6, [
        ("Alt modlar: ", {"kalin": True}),
        ("kurulum (gövde içi / pod) ve anten–polarizasyon. V0/J0 teorik anten tabanı; J1–J3 V1–V3'ün jet karşılığı, "
         "JP1 jet pod'u. ERP hedefi RCS kabulünden (İHA 1 m², jet 2 m²; sayfa 3). Her tasarımda tek TWT. "
         "Kırmızı: sistem limiti aşımı (30 kg / 1050 W, TBR). Bütün MPM'ler Lineer · Sabit güç · Satürasyon · Kalibrasyon modlarında çalışır.", {})], boyut=11, renk="gri",
          ad="Açıklama")
    altlik(sl, 2)
    rcs_sayfasi(pr, bos, D)
    anten_sayfasi(pr, bos, D)
    # ---- datasheet'ler
    gw = W - 2 * M - 2 * 0.3
    w1, w2 = gw * 0.37, gw * 0.315
    for n, x in enumerate(D, 5):
        sl = pr.slides.add_slide(bos)
        renk = PLAT[x["platform"]]
        C["_p"] = renk
        baslik(sl, [(f"MPM-{x['kod']}", {"renk": "_p"}), (f"  ·  {bin_(x['P'])} W, 6–18 GHz TWT yükselteç modülü", {})],
               w=W - 2 * M - 2.3)
        et = kutu(sl, W - M - 2.05, 0.42, 2.05, 0.5, "_p", ad="Platform etiketi")
        tf = et.text_frame
        tf.text = f"{x['platform']} · {x['kurulum']}"
        r = tf.paragraphs[0].runs[0]
        r.font.size, r.font.bold, r.font.name = Pt(12), True, GOVDE
        r.font.color.rgb = rgb(C["lt1"])
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        metin(sl, M, 1.05, W - 2 * M, 0.3, f"Uygulama: {x['uygulama']}. Yükselteç: {x['yukseltec']}.", boyut=12, renk="gri",
              italik=True, ad="Uygulama")
        e = x["erp"]
        kart = [(f"{bin_(x['P'])} W", f"doymuş çıkış, MPM flanşı · {tr(x['Pdbm'])} dBm"),
                (f"{tr(e['sat']['erp0'] - 30)} dBW",
                 f"ERP anten dahil (min) · hedef ≥ {tr(x['hedef'], 0)} dBW"),
                (f"{bin_(x['dclim'])} W", "giriş gücü, yayında · " + ("115 VAC 3 faz" if x["besleme"].startswith("115") else "28 VDC")),
                (f"{tr(x['kutle'])} kg", f"kütle · {tr(x['hacim'])} L hacim")]
        kw = (W - 2 * M - 3 * 0.3) / 4
        for i, (v, a) in enumerate(kart):
            kx = M + i * (kw + 0.3)
            kutu(sl, kx, 1.45, kw, 0.9, "lt2", ad=f"Kart {i + 1}")
            metin(sl, kx + 0.2, 1.47, kw - 0.4, 0.5, v, boyut=26, renk="dk2", font=BASLIK, kalin=True,
                  dikey=MSO_ANCHOR.MIDDLE, ad=f"Kart {i + 1} değer")
            metin(sl, kx + 0.2, 1.97, kw - 0.4, 0.34, a, boyut=10.5, renk="gri", ad=f"Kart {i + 1} açıklama")
        ty = 2.84
        for (bas, veri_, tx, tw, ad) in (("RF performansı (MPM çıkış flanşında, anten hariç)", x["rf"], M, w1, "RF tablosu"),
                                         ("Güç ve zamanlama", x["guc"], M + w1 + 0.3, w2, "Güç tablosu"),
                                         ("Çevre ve mekanik", x["cevre"], M + w1 + w2 + 0.6, w2, "Çevre tablosu")):
            metin(sl, tx, ty - 0.36, tw, 0.32, bas, boyut=13, renk="dk2", kalin=True, ad=ad + " başlık")
            t = tablo(sl, veri_, tx, ty, [tw * 0.5, tw * 0.5], 0.25, ad)
            for i, (a, b) in enumerate(veri_):
                d = "lt1" if i % 2 else "lt2"
                hucre(t.cell(i, 0), a, renk="gri", dolgu=d)
                hucre(t.cell(i, 1), b, kalin=True, dolgu=d)
        # anten dahil güç zinciri (sistem seviyesi)
        ex, ew = M + w1 + 0.3, 2 * w2 + 0.3
        ey = ty + 9 * 0.25 + 0.12
        metin(sl, ex, ey, ew, 0.32, [("Anten dahil güç (sistem seviyesi, ana hüzme)", {}),
                                     ("  beklenen değer, 1 dB tasarım marjı hariç", {"boyut": 10, "kalin": False, "renk": "gri"})],
              boyut=13, renk="dk2", kalin=True, ad="ERP başlık")
        ek = f", ek −{tr(e['ek'])} dB" if e["ek"] else ""
        gaz = f"{tr(e['g0'])} dBi" if e["g0"] == e["g1"] else f"{tr(e['g0'])}–{tr(e['g1'])} dBi"
        polt = f"pol. −{tr(e['pol'], 2).rstrip('0').rstrip(',')} dB" if e["pol"] else "pol. kaybı yok"
        dbw = lambda v: f"{tr(v)} dBm ({tr(v - 30)} dBW)"  # noqa: E731
        aralik = lambda a, b: dbw(a) if abs(a - b) < 0.05 else f"{tr(a)}–{tr(b)} dBm ({tr(a - 30)}–{tr(b - 30)} dBW)"  # noqa: E731
        satirlar = [["Ölçüm noktası", "Doyum (satürasyon)", "Sabit güç / lineer üst sınır"],
                    ["MPM çıkış flanşı", dbw(e["sat"]["flans"]), dbw(e["sg"]["flans"])],
                    [f"Anten girişi (RF yolu −{tr(e['yol'])} dB{ek})", dbw(e["sat"]["giris"]), dbw(e["sg"]["giris"])],
                    [f"ERP (anten {gaz}, {polt})", aralik(e["sat"]["erp0"], e["sat"]["erp1"]),
                     aralik(e["sg"]["erp0"], e["sg"]["erp1"])],
                    [f"Kapsama (ERP ≥ {tr(x['emin'], 0)} dBW)", e["kap"], "—"]]
        t = tablo(sl, satirlar, ex, ey + 0.36, [ew * 0.34, ew * 0.33, ew * 0.33], 0.25, "ERP tablosu")
        for i, r in enumerate(satirlar):
            for j, v in enumerate(r):
                if i == 0:
                    hucre(t.cell(i, j), v, kalin=True, renk="lt1", dolgu="dk2")
                else:
                    hucre(t.cell(i, j), v, kalin=(j > 0), renk=("gri" if j == 0 else "dk1"), dolgu=("lt2" if i % 2 else "lt1"))
        # modlar (RF sütununun altında)
        metin(sl, M, ty + 13 * 0.25 + 0.3, w1, 0.62, [
            ("Güç modları: ", {"kalin": True, "renk": "dk2"}),
            ("Lineer · Sabit güç (P1dB − 3 dB) · Satürasyon · Kalibrasyon", {}),
            ("Durumlar: ", {"kalin": True, "renk": "dk2", "yeni_satir": True}),
            ("Kapalı → Isınma → Bekleme-1 → Bekleme-2 → Yayın (↔ susturma); Bozulmuş, Bakım, EMCON inhibit", {})],
            boyut=10, ad="Modlar")
        metin(sl, M, H - 0.42, 9.5, 0.3, f"Kaynak: {x['dosya']} (MPM-SA; ısı EHS-PA-021; ERP: tools/anten_model.py). "
              f"Değerler gereksinim sınırları, TBR.", boyut=10, renk="gri", ad="Kaynak")
        metin(sl, W - M - 0.6, H - 0.42, 0.6, 0.3, str(n), boyut=10, renk="gri", hiza=PP_ALIGN.RIGHT, ad="Sayfa no")
    OUT.parent.mkdir(exist_ok=True)
    pr.save(OUT)
    return OUT


def rcs_sayfasi(pr, bos, D):
    """RCS kabulü ve ERP hedefi (kullanıcı kararı 2026-11-30). Analizlerin dayandığı varsayım açıkça yazılır."""
    sl = pr.slides.add_slide(bos)
    baslik(sl, "Analiz varsayımı: RCS kabulü ve ERP hedefi")
    metin(sl, M, 1.15, W - 2 * M, 0.95, [
        ("Kabul (kullanıcı kararı 2026-11-30): ", {"kalin": True, "renk": "dk2"}),
        ("korunan platformun radar kesit alanı MALE İHA için σ = 1 m², jet uçağı için σ = 2 m² alınmıştır. Değerler "
         "notional'dır; gerçek RCS gizli veridir ve bu çalışmada kullanılmamıştır. Gereken ERP, örtme oranı sabit "
         "tutularak σ ile ölçeklenir: ERP = 28 dBW + 10·log(σ / 1 m²).", {})], boyut=13, ad="Kabul metni")
    hd = ["Platform", "RCS kabulü σ", "ERP hedefi, ana hüzme (EHS-SA-002)", "Kapsama alt sınırı (EHS-SA-031)",
          "Eskort hücresi (EHS-SA-051)", "MPM çıkışı (flanş)", "Yükselteç"]
    sat = [hd]
    for plat in ("MALE İHA", "Jet uçağı"):
        xs = [x for x in D if x["platform"] == plat]
        a, b = min(x["P"] for x in xs), max(x["P"] for x in xs)
        sig = xs[0]["sigma"]
        h, e = xs[0]["hedef"], xs[0]["emin"]
        tip = sorted({x["yukseltec"] for x in xs})
        sat.append([plat, f"{sig} m²", f"≥ {tr(h, 0)} dBW ({tr(h + 30, 0)} dBm)", f"≥ {tr(e, 0)} dBW ({tr(e + 30, 0)} dBm)",
                    f"≤ {2 * sig} m² ({sig} + {sig} m²)", f"{bin_(a)}–{bin_(b)} W", " / ".join(tip)])
    cw = [1.4, 1.2, 2.2, 2.1, 1.75, 1.6, 2.08]
    t = tablo(sl, sat, M, 2.35, cw, 0.42, "RCS tablosu")
    for i, r in enumerate(sat):
        for j, v in enumerate(r):
            if i == 0:
                hucre(t.cell(i, j), v, kalin=True, renk="lt1", dolgu="dk2", boyut=11)
            else:
                hucre(t.cell(i, j), v, kalin=(j in (0, 2)), dolgu=("lt2" if i % 2 else "lt1"), boyut=12)
    metin(sl, M, 3.85, W - 2 * M, 2.6, [
        ("Sonuçlar", {"kalin": True, "renk": "dk2", "boyut": 15}),
        ("• Jet hedefi İHA'dan 3 dB yüksek: aynı anten konfigürasyonunda MPM çıkışı yaklaşık 2 katına çıkar.",
         {"yeni_satir": True}),
        ("• Her tasarım tek tüp: İHA'da mini-TWT (≤ 250 W sınıfı), jette tek konvansiyonel TWT (≈ 300–410 W doyum). "
         "Güç birleştirme (çoklu tüp) seçenek dışı bırakıldı.", {"yeni_satir": True}),
        ("• Jette açık noktalar: AS-48461-07 anten portu 200 W CW; tek porttan beslenen J1, J3, JP1'de ≈ 225 W ile aşılır "
         "(J2 hibritle porta ≈ 113 W). Sistem yayın gücü ≈ 1,4–1,7 kW, 1050 W limitini aşar; jet güç ve kütle limitleri "
         "platformla yeniden tanımlanmalı (TBR).", {"yeni_satir": True}),
        ("• Eskort hücresi her iki platformda aynı burn-through oranını verir (≈ 1,4×).", {"yeni_satir": True})],
          boyut=13, ad="Sonuçlar")
    altlik(sl, 3)


def anten_sayfasi(pr, bos, D):
    """Örnek anten (AS-48461-07) kazancı ve polarizasyon seçeneklerine göre MPM / TWT gereksinimi (her iki platform)."""
    from anten_model import gain_bw  # noqa: E402
    sl = pr.slides.add_slide(bos)
    baslik(sl, "Örnek anten ve polarizasyon seçeneklerine göre TWT gereksinimi")
    metin(sl, M, 1.1, W - 2 * M, 0.75, [
        ("Yöntem: ", {"kalin": True, "renk": "dk2"}),
        ("TWT gereksinimleri piyasada bulunan örnek bir antene, L3Harris AS-48461-07 çift polarizasyonlu quad-ridge horna göre "
         "hesaplandı. Aynı anten üç farklı polarizasyon bağlantısıyla (tek port eğik, hibritle dairesel, anahtarla H/V) "
         "kullanıldı; her seçeneğin polarizasyon ve ek parça kaybı ERP zincirine eklendi. Boyutlandırmada bant içi en düşük "
         "kazanç (6 GHz) esas alındı.", {})], boyut=12, ad="Yöntem")
    # sol: anten kartı + kazanç tablosu
    lw = 3.55
    kutu(sl, M, 1.95, lw, 4.95, "lt2", ad="Anten kartı")
    metin(sl, M + 0.15, 2.0, lw - 0.3, 0.9, [
        ("L3Harris AS-48461-07", {"kalin": True, "renk": "dk2", "boyut": 14}),
        ("Çift polarizasyonlu quad-ridge horn, 2–18 GHz, iki port; 200 W CW / port; 2,0 kg", {"yeni_satir": True})],
          boyut=10.5, ad="Anten tanımı")
    satir = [["Frekans", "Kazanç", "HPBW (Az = El)"]]
    for f in (6, 8, 10, 12, 14, 16, 18):
        g, hb, _ = gain_bw("V1", f)
        satir.append([f"{f} GHz", f"{tr(g)} dBi", f"{hb:.0f}°"])
    cw = [(lw - 0.3) * k for k in (0.3, 0.33, 0.37)]
    t = tablo(sl, satir, M + 0.15, 2.95, cw, 0.29, "Kazanç tablosu")
    for i, r in enumerate(satir):
        for j, v in enumerate(r):
            if i == 0:
                hucre(t.cell(i, j), v, kalin=True, renk="lt1", dolgu="dk2", boyut=10)
            else:
                hucre(t.cell(i, j), v, kalin=(j == 1), dolgu=("lt1" if i % 2 else "lt2"), boyut=10,
                      renk=("kirmizi" if (j == 1 and i == 1) else "dk1"))
    metin(sl, M + 0.15, 5.35, lw - 0.3, 1.5,
          "Kazanç ve hüzme katalog uç değerlerinden (2 GHz: 5 dBi / 60°, 18 GHz: 18 dBi / 10°) log-frekans interpolasyonu; "
          "TBR, ölçümle doğrulanmalı. Kırmızı: boyutlandırmada kullanılan en düşük kazanç. Teorik taban anten: 9 dBi, "
          "90° × 45°, polarizasyon kaybı yok.", boyut=9.5, renk="gri", ad="Kazanç notu")
    # sağ: polarizasyon seçenekleri tablosu
    X = {x["kod"]: x for x in D}
    sec = [("V0", "J0", "Taban: teorik anten (9 dBi)", "Yok sayıldı (teorik)"),
           ("V1", "J1", "Tek port, ±45° eğik montaj (diğer port yükte)",
            "3 dB (H veya V radara karşı); jette ±45° yatışta sıfıra düşebilir"),
           ("V2", "J2", "İki port + 90° hibrit → dairesel", "3 dB (doğrusal radara karşı), yatıştan bağımsız"),
           ("V3", "J3", "İki port + SPDT anahtar → H / V seçilebilir",
            "İHA 1,25 dB (±30° yatış) · jet 3 dB (±60° yatış)"),
           ("P", "JP1", "Pod: ön/arka 1'er anten, tek port ±45° eğik", "3 dB (V1 gibi)")]
    hd = ["Anten bağlantısı (seçenek)", "Polarizasyon kaybı", "RF yolu + ek parça", "İHA, ERP ≥ 28 dBW: MPM / TWT doyumu",
          "Jet, ERP ≥ 31 dBW: MPM / TWT doyumu"]
    rows = [hd]
    for a, b, ad, pol in sec:
        ea = X[a]["erp"]
        ek = f" + {tr(ea['ek'])} dB" if ea["ek"] else ""
        parca = {"V2": " (hibrit)", "V3": " (SPDT)"}.get(a, "")
        rows.append([f"{a} / {b} — {ad}", pol, f"{tr(ea['yol'])} dB{ek}{parca}",
                     f"{bin_(X[a]['P'])} W / ≈ {bin_(X[a]['pt'])} W", f"{bin_(X[b]['P'])} W / ≈ {bin_(X[b]['pt'])} W"])
    rx, rw = M + lw + 0.3, W - 2 * M - lw - 0.3
    cw = [rw * k for k in (0.29, 0.25, 0.14, 0.16, 0.16)]
    t = tablo(sl, rows, rx, 1.95, cw, 0.55, "Polarizasyon seçenekleri")
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            if i == 0:
                hucre(t.cell(i, j), v, kalin=True, renk="lt1", dolgu="dk2", boyut=10)
            else:
                hucre(t.cell(i, j), v, kalin=(j >= 3), dolgu=("lt2" if i % 2 else "lt1"), boyut=10)
    metin(sl, rx, 5.4, rw, 1.5, [
        ("Hesap: ", {"kalin": True, "renk": "dk2"}),
        ("MPM çıkışı = 10^((ERP + RF yolu + 1 dB marj + polarizasyon + ek kayıp − G_min) / 10), 5 W'a yuvarlanır; "
         "TWT doyumu = MPM × 10^0,05 (MPM içi 0,5 dB çıkış kaybı). ", {}),
        ("Tüp: ", {"kalin": True, "renk": "dk2"}),
        ("İHA'da 120–185 W tek mini-TWT; jette 270–365 W tek konvansiyonel TWT. ", {}),
        ("Polarizasyon kaybı: ", {"kalin": True, "renk": "dk2"}),
        ("tehdit radarının polarizasyonu bilinmediği için en kötü uyumsuzluk alındı; H/V seçilebilen V3 en düşük kaybı "
         "verir, ancak yüksek güçlü anahtar gerektirir.", {})], boyut=10.5, ad="Hesap notu")
    altlik(sl, 4)


PS = r"""
$ErrorActionPreference = 'Stop'
$pp = New-Object -ComObject PowerPoint.Application
try {
  $p = $pp.Presentations.Open('{pptx}', $true, $false, $false)
  $p.SaveAs('{pdf}', 32)
  if ('{png}' -ne '') {
    New-Item -ItemType Directory -Force '{png}' | Out-Null
    foreach ($s in $p.Slides) { $s.Export(('{png}\slayt-{0:D2}.png' -f $s.SlideIndex), 'PNG', 1600, 900) }
  }
  $p.Close()
} finally { $pp.Quit() }
"""


if __name__ == "__main__":
    png = sys.argv[sys.argv.index("--png") + 1] if "--png" in sys.argv else ""
    out = uret(veri())
    print("pptx:", out.relative_to(ROOT))
    ps = PS.replace("{pptx}", str(out)).replace("{pdf}", str(out.with_suffix(".pdf"))).replace("{png}", png)
    subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps], check=True)
    print("pdf:", out.with_suffix(".pdf").relative_to(ROOT))
