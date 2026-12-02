"""PDF üretimi (indirince okunabilsin diye): Arcadia model dokümanları (Model_*.md, diyagramlar çizilmiş) ve her tasarımın
gereksinim dokümanı (xlsx → PDF). HTML üretilir, yerel Microsoft Edge (headless) ile PDF'e basılır; diyagramları yerel
Mermaid kütüphanesi (tools/vendor/mermaid.min.js, repoya konmaz) çizer. İçerik dışarı gönderilmez.

Kullanım (depo kökünde):  py tools/pdf_uret.py            # hepsi
                          py tools/pdf_uret.py model      # yalnız Model_*.md → PDF
                          py tools/pdf_uret.py gereksinim # yalnız tasarım xlsx → gereksinim PDF'i
"""
import datetime
import html
import re
import subprocess
import sys
import shutil
import tempfile
import time
from pathlib import Path

from openpyxl import load_workbook

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
EDGE = next((p for p in (Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
                         Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
                         Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")) if p.exists()), None)
MERMAID = ROOT / "tools" / "vendor" / "mermaid.min.js"
TASARIM = ROOT / "Tasarimlar"
ORDER = ["EHS-SA", "EHS-LA", "EHS-PA", "MPM-SA", "MPM-LA", "MPM-PA", "ALT"]
SEVIYE = {"EHS-SA": "EH sistemi — sistem analizi (SA)", "EHS-LA": "EH sistemi — mantıksal mimari (LA)",
          "EHS-PA": "EH sistemi — fiziksel mimari (PA)", "MPM-SA": "MPM — sistem gereksinimleri (SA)",
          "MPM-LA": "MPM — mantıksal mimari (LA)", "MPM-PA": "MPM — fiziksel mimari (PA)", "ALT": "MPM alt bileşenleri (ALT)"}

CSS = """
@page { size: A4 %s; margin: 12mm 10mm; }
body { font-family: Arial, 'Segoe UI', sans-serif; font-size: %s; color: #111; }
h1 { font-size: 18pt; margin: 0 0 6pt; } h2 { font-size: 13pt; margin: 14pt 0 6pt; border-bottom: 1px solid #999; }
h3 { font-size: 11pt; margin: 10pt 0 4pt; } h4 { font-size: 10pt; margin: 10pt 0 4pt; } h5 { font-size: 9.5pt; margin: 8pt 0 3pt; }
h1, h2, h3, h4, h5 { break-after: avoid; page-break-after: avoid; }
.blok { break-inside: avoid; page-break-inside: avoid; }
table { border-collapse: collapse; width: 100%%; margin: 4pt 0 8pt; }
th, td { border: 1px solid #bbb; padding: 2pt 3pt; vertical-align: top; text-align: left; }
th { background: #dde4f0; } tr { page-break-inside: avoid; } thead { display: table-header-group; }
tr.acik td { background: #fff7c2; }
code { font-family: Consolas, monospace; font-size: 90%%; background: #f2f2f2; padding: 0 2pt; }
.mermaid { text-align: center; page-break-inside: avoid; margin: 6pt 0 10pt; }
.mermaid svg { max-width: 100%% !important; max-height: 250mm; height: auto; }
.sema { text-align: center; page-break-inside: avoid; margin: 6pt 0 10pt; } .sema svg { max-width: 100%%; height: auto; }
.kapak { border: 1px solid #999; padding: 8pt; margin-bottom: 10pt; background: #f7f7f7; }
.kucuk { font-size: 85%%; color: #444; } .sayfa { page-break-before: always; }
"""


# Sayfa düzeni (kullanıcı notu 2026-12-01: başlık altı boş sayfa kalmasın). Ekran yerleşimi baskı genişliğinde yapılır;
# sayfa sınırları sırayla izlenir (tablolarda satır satır). Sayfanın kalanına sığmayan diyagram, en fazla %40 küçülerek
# sığıyorsa ya da kalan alan sayfanın %40'ından büyükse oraya küçültülür; değilse önündeki başlık/açıklamalarla birlikte
# yeni sayfaya geçer (gerekirse bir sayfaya sığacak kadar küçültülür). Sayfa sonundaki yalnız başlıklar yeni sayfaya alınır.
SAYFALA = r"""
function sayfala(mm, tam){
  const H = mm * 96 / 25.4 - 16, Y = e => e.getBoundingClientRect().top + scrollY,
        B = e => e.getBoundingClientRect().bottom + scrollY, bas = e => /^H[1-5]$/.test(e.tagName);
  const boyut = (svg, h) => { svg.removeAttribute('width'); svg.style.maxWidth = '100%'; svg.style.maxHeight = 'none';
                              svg.style.height = Math.floor(h) + 'px'; svg.style.width = 'auto'; };
  const kir = e => { const d = document.createElement('div'); d.style.breakBefore = 'page'; d.style.pageBreakBefore = 'always';
                     e.parentNode.insertBefore(d, e); return Y(e); };
  const kids = [...document.body.children].filter(e => e.tagName !== 'SCRIPT');
  let p = Y(kids[0]);
  for (const e of kids) {
    let t = Y(e), b = B(e);
    while (t >= p + H) p += H;
    const son = p + H;
    if (bas(e)) { if (son - t < 0.15 * H) p = kir(e); continue; }
    if (b <= son && !(tam && e.querySelector('svg'))) continue;
    if (e.tagName === 'TABLE') {   // satırlar bölünmez; yeni sayfada başlık satırı tekrarlanır
      const th = e.tHead ? e.tHead.getBoundingClientRect().height : 0;
      for (const r of e.querySelectorAll('tbody tr')) if (B(r) > p + H) p = Y(r) - th;
      continue;
    }
    const svg = e.querySelector('svg');
    if (svg && tam) {   // tam sayfa: şema yeni sayfada, sayfa genişliğine veya yüksekliğine büyütülür
      let s = e;
      while (s.previousElementSibling && (bas(s.previousElementSibling) || s.previousElementSibling.tagName === 'P')
             && Y(s.previousElementSibling) > p + 1) s = s.previousElementSibling;
      // Sayfada önünde yalnız başlık/giriş metni varsa (ör. doküman başlığı) burada kalır; önceki bölümden tablo veya
      // liste artığı varsa şema yeni sayfaya geçer (artık küçük olsa da şema küçülmesin)
      const o = s.previousElementSibling, giris = o && (bas(o) || o.tagName === 'P') && Y(o) <= p + 1;
      if (!giris && Y(s) - p > 0.05 * H) p = kir(s);
      const r = svg.getBoundingClientRect(), ust = (B(e) - Y(e)) - r.height, W = document.body.clientWidth - 4;
      const vb = svg.viewBox && svg.viewBox.baseVal, oran = vb && vb.width ? vb.height / vb.width : r.height / r.width;
      const h = Math.min(p + H - Y(e) - ust - 6, W * oran);
      boyut(svg, h);
      continue;
    }
    if (b <= son) continue;
    if (!svg) { while (b > p + H) p += H; continue; }
    const sh = svg.getBoundingClientRect().height, ust = (b - t) - sh;
    const kalan = son - t - ust - 6;
    if (kalan >= 0.6 * sh || kalan >= 0.4 * H) { if (kalan < sh) boyut(svg, kalan); continue; }
    let s = e;   // önündeki başlık ve açıklamaları da taşı
    while (s.previousElementSibling && (bas(s.previousElementSibling) || s.previousElementSibling.tagName === 'P')
           && Y(s.previousElementSibling) > p + 1) s = s.previousElementSibling;
    p = kir(s);
    const yeni = p + H - Y(e) - ust - 6;
    if (sh > yeni) boyut(svg, yeni);
  }
}
"""


# ------------------------------------------------------------------ ortak
def yaz_pdf(govde, pdf, baslik, yatay=False, font="9pt", mermaid=False, tam=False):
    if EDGE is None:
        raise SystemExit("Edge/Chrome bulunamadı")
    js = ""
    if mermaid:
        if not MERMAID.exists():
            raise SystemExit(f"{MERMAID} yok — Mermaid kütüphanesi indirilmeli (README'ye bakın)")
        js = ("<script>" + MERMAID.read_text(encoding="utf-8") + "</script><script>" + SAYFALA +
              "mermaid.initialize({startOnLoad:false, securityLevel:'loose', theme:'default', "
              "flowchart:{htmlLabels:true, useMaxWidth:true}, stateDiagram:{useMaxWidth:true}});"
              "mermaid.run({querySelector:'.mermaid'}).then(()=>{sayfala(" + str(186 if yatay else 273) + ", " + ("true" if tam else "false") + ");"
              "document.title='HAZIR';});</script>")
    ek = "@media screen { body { width: %s; margin: 0; } } body { margin: 0; }" % ("277mm" if yatay else "190mm")
    doc = (f"<!doctype html><html lang='tr'><head><meta charset='utf-8'><title>{html.escape(baslik)}</title>"
           f"<style>{CSS % ('landscape' if yatay else 'portrait', font)}{ek if mermaid else ''}</style></head>"
           f"<body>{govde}{js}</body></html>")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as td:
        hp = Path(td) / "dokuman.html"
        hp.write_text(doc, encoding="utf-8")
        pdf.parent.mkdir(parents=True, exist_ok=True)
        gecici = Path(td) / "cikti.pdf"   # önce geçici klasöre basılır (OneDrive klasörüne doğrudan yazım takılabiliyor)
        cmd = [str(EDGE), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-first-run",
               f"--user-data-dir={Path(td) / 'profil'}", "--virtual-time-budget=90000",
               f"--print-to-pdf={gecici}", hp.as_uri()]
        subprocess.run(cmd, check=True, timeout=600, capture_output=True)
        # Edge bazen başlatıcı çıktıktan sonra yazmayı sürdürür: dosya oluşup boyutu sabitlenene kadar bekle
        son, sabit, t0 = -1, 0, time.time()
        while time.time() - t0 < 300 and sabit < 3:
            n = gecici.stat().st_size if gecici.exists() else -1
            sabit = sabit + 1 if n > 0 and n == son else 0
            son = n
            time.sleep(1)
        if not gecici.exists():
            raise SystemExit(f"{pdf} üretilemedi")
        shutil.copyfile(gecici, pdf)
    return pdf


def satir_ici(t):
    """Markdown satır içi biçim: kod, kalın, italik, bağlantı."""
    t = html.escape(t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![*\w])\*([^*]+)\*(?![*\w])", r"<i>\1</i>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"<a href='\2'>\1</a>", t)
    return t


def md_html(md, kok=None):
    """model_cizim.py'nin ürettiği Markdown alt kümesi → HTML (başlık, tablo, Mermaid, SVG görsel, paragraf, liste)."""
    out, i, L = [], 0, md.splitlines()
    while i < len(L):
        s = L[i]
        g = re.match(r"!\[[^\]]*\]\(([^)]+\.svg)\)$", s.strip())
        if g and kok is not None:   # devre şemaları: SVG satır içine gömülür (sayfala() boyutlandırabilsin)
            out.append("<div class='sema'>" + (kok / g.group(1)).read_text(encoding="utf-8") + "</div>")
            i += 1
            continue
        if s.startswith("```mermaid"):
            j = i + 1
            while not L[j].startswith("```"):
                j += 1
            out.append("<pre class='mermaid'>" + html.escape("\n".join(L[i + 1:j])) + "</pre>")
            i = j + 1
            continue
        m = re.match(r"(#{1,5}) (.*)", s)
        if m:
            n = len(m.group(1))
            cls = ""  # bölümler zorunlu sayfa başı yapmaz; sayfa düzeni sayfala() ile (boş alan bırakmadan)
            out.append(f"<h{n}{cls}>{satir_ici(m.group(2))}</h{n}>")
        elif s.startswith("|"):
            rows = []
            while i < len(L) and L[i].startswith("|"):
                rows.append([c.strip() for c in L[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[2:]]
            out.append("<table><thead><tr>" + "".join(f"<th>{satir_ici(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{satir_ici(c)}</td>" for c in r) + "</tr>" for r in body)
                       + "</tbody></table>")
            continue
        elif s.strip() == "---":
            out.append("<hr>")
        elif s.startswith("- "):
            items = []
            while i < len(L) and L[i].startswith("- "):
                items.append(f"<li>{satir_ici(L[i][2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif s.strip():
            out.append(f"<p>{satir_ici(s)}</p>")
        i += 1
    return "\n".join(bloklar(out))


def bloklar(out):
    """Başlık + açıklama paragrafları + diyagram tek blok: başlık sayfa sonunda yalnız kalmaz (kullanıcı notu 2026-12-01)."""
    son, i = [], 0
    while i < len(out):
        if re.match(r"<h[3-5]", out[i]):
            j = i + 1
            while j < len(out) and out[j].startswith("<p>"):
                j += 1
            if j < len(out) and out[j].startswith(("<pre class='mermaid'>", "<div class='sema'>")):
                son.append("<div class='blok'>" + "".join(out[i:j + 1]) + "</div>")
                i = j + 1
                continue
        son.append(out[i])
        i += 1
    return son


# ------------------------------------------------------------------ model dokümanları
def model_pdfleri():
    for md in sorted(list(TASARIM.glob("*/Model_*.md")) + list(TASARIM.glob("*/Blok_*.md"))):
        pdf = md.with_suffix(".pdf")
        govde = md_html(md.read_text(encoding="utf-8").replace(".md)", ".pdf)"), md.parent)
        yaz_pdf(govde, pdf, md.stem, mermaid=True, font="9pt", yatay=md.stem.startswith("Blok_"),
                tam=md.stem.startswith("Blok_"))  # blok şemaları yatay A4, her şema tam sayfa
        print(f"model: {pdf.relative_to(ROOT)} ({pdf.stat().st_size // 1024} kB)")


# ------------------------------------------------------------------ gereksinim dokümanları
def h(x):
    return html.escape(str(x if x is not None else "")).replace("\n", "<br>")


def gereksinim_pdf(xlsx):
    wb = load_workbook(xlsx)
    rel = xlsx.relative_to(ROOT).as_posix()
    if "Varyant" in wb.sheetnames:
        v = wb["Varyant"]
        baslik, aciklama = v["A1"].value, v["A3"].value
        par = []
        for r in range(7, v.max_row + 1):
            if not v.cell(r, 1).value:
                break
            par.append([v.cell(r, c).value for c in range(1, 4)])
    else:
        baslik = f"{wb['Rehber']['A1'].value} — taban (V0)"
        aciklama = wb["Rehber"]["A2"].value
        par = []
    g = wb["Gereksinimler"]
    rows = [[g.cell(r, c).value for c in range(1, 15)] for r in range(2, g.max_row + 1) if g.cell(r, 1).value]
    k = wb["Acik_Kararlar"]
    kk = [[k.cell(r, c).value for c in range(1, 8)] for r in range(2, k.max_row + 1) if k.cell(r, 1).value]
    say = {lv: sum(1 for r in rows if r[1] == lv) for lv in ORDER}
    acik = sum(1 for r in rows if "AÇIK KARAR" in str(r[10] or ""))
    out = [f"<h1>Gereksinim dokümanı — {h(baslik)}</h1>",
           "<div class='kapak'>"
           f"<p><b>Kaynak:</b> <code>{h(rel)}</code> (Gereksinimler, Acik_Kararlar{', Varyant' if par else ''} sayfaları). "
           f"Bu PDF <code>tools/pdf_uret.py</code> ile çalışma kitabından üretilir; elle düzenlenmez.</p>"
           f"<p>{h(aciklama)}</p>"
           f"<p><b>Gereksinim sayısı:</b> {len(rows)} (" + ", ".join(f"{lv} {n}" for lv, n in say.items())
           + f"); açık karar notlu: {acik}; açık karar: {len(kk)}. Üretim: {datetime.date.today().isoformat()}.</p>"
           "<p class='kucuk'>Sarı satırlar açık karar notu taşır. Değerlerin çoğu TBR durumundadır.</p></div>"]
    if par:
        out += ["<h2>1. Tasarım parametreleri</h2><table><thead><tr><th>Parametre</th><th>Değer</th><th>Not</th></tr>"
                "</thead><tbody>"] + [f"<tr><td>{h(a)}</td><td>{h(b)}</td><td>{h(c)}</td></tr>" for a, b, c in par] + [
                "</tbody></table>"]
    n0 = 2 if par else 1
    out.append(f"<h2 class='sayfa'>{n0}. Gereksinimler</h2>")
    for j, lv in enumerate(ORDER, 1):
        sec = [r for r in rows if r[1] == lv]
        if not sec:
            continue
        out.append(f"<h3>{n0}.{j} {h(SEVIYE[lv])} — {len(sec)} gereksinim</h3>")
        out.append("<table><thead><tr><th style='width:7%'>ID</th><th style='width:10%'>Başlık</th>"
                   "<th style='width:33%'>Gereksinim metni</th><th style='width:10%'>Değer</th><th style='width:8%'>Üst</th>"
                   "<th style='width:9%'>Tahsis</th><th style='width:4%'>Doğr.</th><th style='width:19%'>Not</th></tr></thead><tbody>")
        for r in sec:
            cls = " class='acik'" if "AÇIK KARAR" in str(r[10] or "") else ""
            out.append(f"<tr{cls}><td><b>{h(r[0])}</b></td><td>{h(r[2])}</td><td>{h(r[3])}</td><td>{h(r[8])}</td>"
                       f"<td>{h(r[5])}</td><td>{h(r[6])}</td><td>{h(r[7])}</td><td class='kucuk'>{h(r[10])}</td></tr>")
        out.append("</tbody></table>")
    out.append(f"<h2 class='sayfa'>{n0 + 1}. Açık kararlar</h2>")
    out.append("<table><thead><tr><th style='width:6%'>ID</th><th style='width:12%'>Konu</th><th style='width:27%'>Çelişki</th>"
               "<th style='width:23%'>Seçenekler</th><th style='width:14%'>Etkilenen</th><th style='width:12%'>Karar</th>"
               "<th style='width:6%'>Karar veren</th></tr></thead><tbody>")
    for r in kk:
        out.append("<tr>" + "".join(f"<td>{h(x)}</td>" for x in r) + "</tr>")
    out.append("</tbody></table>")
    pdf = xlsx.with_name(f"{xlsx.stem}_Gereksinimleri.pdf")  # kullanıcı kararı 2026-11-30: <tasarım>_Gereksinimleri.pdf
    yaz_pdf("\n".join(out), pdf, baslik, yatay=True, font="7.5pt")
    print(f"gereksinim: {pdf.relative_to(ROOT)} ({pdf.stat().st_size // 1024} kB)")
    return pdf


def gereksinim_pdfleri():
    for x in sorted(list(TASARIM.glob("IHA/*.xlsx")) + list(TASARIM.glob("Ucak/*.xlsx"))):
        gereksinim_pdf(x)


if __name__ == "__main__":
    is_ = sys.argv[1] if len(sys.argv) > 1 else "hepsi"
    if is_ in ("model", "hepsi"):
        model_pdfleri()
    if is_ in ("gereksinim", "hepsi"):
        gereksinim_pdfleri()
