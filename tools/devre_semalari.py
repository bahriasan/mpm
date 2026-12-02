"""Devre seviyesi şemalar: tools/devre/*.svg kaynaklarını bağımsız SVG dosyalarına çevirir.

Kaynak şemalar sınıf tabanlıdır (c-amber, ts, th, arr ...). Bu betik renk ve yazı stillerini dosyanın içine gömer,
beyaz arka plan ekler ve sonucu Tasarimlar/IHA/Devre/ altına yazar; böylece GitHub'da ve PDF'te aynı görünür.
Açıklamalar tools/devre/aciklama.md'de; model_cizim.py bunu Blok_Semalari_IHA.md §4 olarak ekler.

Değerler İHA tabanının (V0) ICD ve bütçe sayfalarından elle aktarılmıştır (TBR); V0 değişirse şema da güncellenmelidir.
Kullanım: py tools/devre_semalari.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KAYNAK = ROOT / "tools" / "devre"
HEDEF = ROOT / "Tasarimlar" / "IHA" / "Devre"

# rampa: (dolgu, kenar, başlık yazısı, alt yazı)
RAMPA = {
    "blue": ("#E6F1FB", "#185FA5", "#0C447C", "#185FA5"),
    "amber": ("#FAEEDA", "#854F0B", "#633806", "#854F0B"),
    "coral": ("#FAECE7", "#993C1D", "#712B13", "#993C1D"),
    "red": ("#FCEBEB", "#A32D2D", "#791F1F", "#A32D2D"),
    "gray": ("#F1EFE8", "#5F5E5A", "#444441", "#5F5E5A"),
    "purple": ("#EEEDFE", "#534AB7", "#3C3489", "#534AB7"),
    "teal": ("#E1F5EE", "#0F6E56", "#085041", "#0F6E56"),
}
FONT = "'Segoe UI', Arial, sans-serif"
CIZGI = "#73726c"


def stil():
    s = [f".t{{font:400 14px {FONT};fill:#3d3d3a}}", f".ts{{font:400 12px {FONT};fill:#5F5E5A}}",
         f".th{{font:500 14px {FONT};fill:#2C2C2A}}", f".arr{{stroke:{CIZGI};stroke-width:1.5;fill:none}}"]
    for r, (d, k, b, a) in RAMPA.items():
        s.append(f".c-{r}>rect,.c-{r}>circle,.c-{r}>ellipse,rect.c-{r},circle.c-{r}{{fill:{d};stroke:{k}}}")
        s.append(f".c-{r}>.th,.c-{r}>.t{{fill:{b}}} .c-{r}>.ts{{fill:{a}}}")
    return "<style>" + "\n".join(s) + "</style>"


def cevir(svg, ad):
    # ok işareti kimliği dosyaya özgü olmalı: PDF'te SVG'ler Mermaid diyagramlarıyla aynı sayfaya gömülür, "arrow"
    # kimliği Mermaid'inkiyle çakışınca baskı takılıyor
    ok = "ok_" + ad
    svg = svg.replace('id="arrow"', f'id="{ok}"').replace("url(#arrow)", f"url(#{ok})")
    vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg)
    w, h = vb.group(1), vb.group(2)
    svg = svg.replace('<svg width="100%"', f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"', 1)
    svg = svg.replace("var(--t)", "#888780").replace("var(--p)", "#2C2C2A").replace("context-stroke", CIZGI)
    # stil ve beyaz arka plan, <defs>'ten hemen önce (title/desc ilk çocuk olarak kalır)
    return svg.replace("<defs>", stil() + f'<rect width="{w}" height="{h}" fill="#ffffff"/><defs>', 1)


def main():
    HEDEF.mkdir(parents=True, exist_ok=True)
    for f in sorted(KAYNAK.glob("*.svg")):
        (HEDEF / f.name).write_text(cevir(f.read_text(encoding="utf-8"), f.stem), encoding="utf-8")
        print(f"devre: {(HEDEF / f.name).relative_to(ROOT)}")


if __name__ == "__main__":
    main()
