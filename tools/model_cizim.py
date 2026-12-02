"""Arcadia model diyagramları (Mermaid, GitHub'da doğrudan görüntülenir) — platform klasörü başına dokümanlar.

Ortak kısımlar tabandan bir kez çizilir: EH sistemi (OA → SA → LA → PA) bir dokümanda, MPM alt sistemi (bağlam, SA, LA, PA,
konfigürasyon ağacı) ayrı dokümanda. Her varyant için yalnız tabana göre değişen model elemanları (fark tablosu + fark
diyagramları) çizilir. Kaynak: çalışma kitaplarının model sayfaları. Arayüzler yönlüdür (PA_Arayuzler, MPM_LA_Arayuzler,
MPM_PA_Arayuzler); etiketlerde kimlik + kısa ad, tam metin diyagramın altındaki tabloda (kullanıcı inceleme notları 2026-12-01).

Kullanım (depo kökünde):  py tools/model_cizim.py           # IHA ve Ucak
                          py tools/model_cizim.py IHA      # Tasarimlar/IHA/Model_IHA*.md
"""
import re
import sys
from pathlib import Path

from openpyxl import load_workbook

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent

PLATFORM = {
    "IHA": dict(ad="MALE İHA", klasor="Tasarimlar/IHA", taban=("V0", "V0_Taban_IHA.xlsx"), on="IHA",
                varyantlar=[("V1", "V1_QuadRidge_EgikTekPort.xlsx"), ("V2", "V2_QuadRidge_Dairesel_Hibrit.xlsx"),
                            ("V3", "V3_QuadRidge_HV_Anahtar.xlsx"), ("P", "P_Pod_OnArka.xlsx")],
                gruplar=[("Model_IHA_Varyantlar.md", "varyant farkları", ["V1", "V2", "V3", "P"])]),
    "Ucak": dict(ad="Jet uçağı", klasor="Tasarimlar/Ucak", taban=("J0", "J0_Taban_Jet.xlsx"), on="Ucak",
                 varyantlar=[("J1", "J1_QuadRidge_EgikTekPort_Jet.xlsx"), ("J2", "J2_QuadRidge_Dairesel_Hibrit_Jet.xlsx"),
                             ("J3", "J3_QuadRidge_HV_Anahtar_Jet.xlsx"), ("JP1", "JP1_Pod_QuadRidge_Jet.xlsx")],
                 gruplar=[("Model_Ucak_Varyantlar.md", "gövde içi varyant farkları (J1–J3)", ["J1", "J2", "J3"]),
                          ("Model_Ucak_Podlar.md", "jet pod farkları (JP1)", ["JP1"])]),
}
MODEL = ["OA_Varliklar", "OA_Kabiliyetler", "OA_Faaliyetler", "OA_Senaryolar", "OA_Modlar", "SA_Aktorler", "SA_Fonksiyonlar",
         "LA_Fonksiyonlar", "LA_Bilesenler", "PA_Bilesenler", "PA_Arayuzler", "MPM_Aktorler", "MPM_Fonksiyonlar", "MPM_Modlar",
         "MPM_LA_Fonksiyonlar", "MPM_LA_Bilesenler", "MPM_LA_Arayuzler", "MPM_PA_Bilesenler", "MPM_PA_Arayuzler",
         "ALT_Bilesenler", "ALT_Arayuzler"]
ID = re.compile(r"^[A-Z]{2,4}(?:-[A-Z]{2,4})?-\d{2}$")
DUGUM = re.compile(r"\b(?:PC|SAC|MLC|MPC|ACT)-\d{2}\b")


# ------------------------------------------------------------------ okuma
def satirlar(wb, sh):
    """Kimlikli satırlar: {id: [hücreler]} (sıra korunur)."""
    ws, out = wb[sh], {}
    for r in range(2, ws.max_row + 1):
        k = ws.cell(r, 1).value
        if isinstance(k, str) and ID.match(k.strip()):
            out[k.strip()] = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
    return out


def basliklar(wb, sh):
    ws = wb[sh]
    return [ws.cell(1, c).value for c in range(1, ws.max_column + 1)]


def gereksinim(wb, rid, col=8):
    g = wb["Gereksinimler"]
    for r in range(2, g.max_row + 1):
        if g.cell(r, 1).value == rid:
            return g.cell(r, col + 1).value
    return None


# ------------------------------------------------------------------ Mermaid yardımcıları
def nid(x):
    return "n_" + re.sub(r"[^A-Za-z0-9]", "_", x)


def temiz(t):
    t = str(t or "").replace('"', "'").replace("|", "/").replace("#", "No").replace("<", "‹").replace(">", "›")
    return t.replace(";", ",").replace("`", "'").strip()


def tab(t):
    """Markdown tablo hücresi: yalnız '|' ve satır sonu kaçırılır, metin olduğu gibi kalır (kesilmez)."""
    return str(t if t is not None else "").replace("|", "/").replace("\n", " ").strip()


def sar(t, w=28):
    out, line = [], ""
    for word in str(t).split():
        if line and len(line) + 1 + len(word) > w:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    if line:
        out.append(line)
    return "<br/>".join(out)


def etiket(kid, ad, ek=None, w=28):
    s = f"<b>{temiz(kid)}</b><br/>{sar(temiz(ad), w)}"
    if ek:
        s += f"<br/><i>{sar(temiz(ek), w)}</i>"
    return f'["{s}"]'


def kisa(ad):
    """Diyagram düğümü için kısa ad: parantez içi açıklama atılır (tam ad tablolarda)."""
    return re.sub(r"\s*\([^)]*\)", "", str(ad or "")).strip()


def blok(baslik, satir, aciklama=None):
    out = [f"#### {baslik}", ""]
    if aciklama:
        out += [aciklama, ""]
    out += ["```mermaid", *satir, "```", ""]
    return out


def tablo(basliklar_, satirlar_):
    out = ["| " + " | ".join(basliklar_) + " |", "|" + "---|" * len(basliklar_)]
    out += ["| " + " | ".join(tab(x) for x in r) + " |" for r in satirlar_]
    return out + [""]


def ok(yon):
    return "<-->" if "↔" in str(yon) else "-->"


DIS_STIL = "  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3"


# ------------------------------------------------------------------ 1. OA
def oa_varlik(wb):
    oe, oc = satirlar(wb, "OA_Varliklar"), satirlar(wb, "OA_Kabiliyetler")
    L = ["flowchart LR", '  subgraph sg_oe["Operasyonel varlıklar"]', "    direction TB"]
    L += [f"    {nid(k)}{etiket(k, v[1])}" for k, v in oe.items()]
    L += ["  end", '  subgraph sg_oc["Operasyonel kabiliyetler"]', "    direction TB"]
    L += [f"    {nid(k)}{etiket(k, v[1], w=34)}" for k, v in oc.items()]
    L += ["  end"]
    for k, v in oc.items():
        for e in re.findall(r"OE-\d{2}", str(v[2])):
            L.append(f"  {nid(e)} --- {nid(k)}")
    return L


def oa_faaliyet(wb):
    fa = satirlar(wb, "OA_Faaliyetler")

    def anahtar(item):
        s = str(item[1][2])
        return (1, s) if s.startswith("E") else (0, s)
    ana = [k for k, v in sorted(fa.items(), key=anahtar) if not str(v[2]).startswith("E")]
    esk = [k for k, v in sorted(fa.items(), key=anahtar) if str(v[2]).startswith("E")]
    L = ["flowchart TB"]
    L += [f"  {nid(k)}{etiket(k, v[1], f'sıra {v[2]} · {v[3]}', w=30)}" for k, v in fa.items()]
    for a, b in zip(ana, ana[1:]):
        L.append(f"  {nid(a)} --> {nid(b)}")
    if esk:
        L.append('  subgraph sg_esk["Eskort rolü"]')
        L += [f"    {nid(k)}" for k in esk]
        L.append("  end")
        for a, b in zip(esk, esk[1:]):
            L.append(f"  {nid(a)} --> {nid(b)}")
        L.append(f'  {nid(esk[-1])} -.->|"paket bilgisi"| {nid("OA-03")}')
    return L


def oa_mod(wb):
    md = satirlar(wb, "OA_Modlar")
    L = ["stateDiagram-v2"]
    L += [f'  state "{temiz(k)} {temiz(v[1])}" as {nid(k)}' for k, v in md.items()]
    L.append(f"  [*] --> {nid('MD-01')}")
    for k, v in md.items():
        for seg in str(v[3] or "").split(";"):
            m = re.search(r"(.*)→\s*(MD-\d{2})", seg)
            if m:
                L.append(f"  {nid(k)} --> {nid(m.group(2))} : {temiz(m.group(1)).rstrip(' ,')}")
    for k, v in md.items():
        if "→" not in str(v[3] or ""):
            L.append(f"  note right of {nid(k)} : {temiz(v[3])}")
    return L


# ------------------------------------------------------------------ 2. SA (EH sistemi)
def yon_haritasi(arayuzler, dis_on):
    """Dış aktör → (aktörden sisteme, sistemden aktöre) — arayüz tablosundaki yönlerden."""
    yon = {}
    for v in arayuzler.values():
        kay, hed, cift = DUGUM.findall(str(v[1])), DUGUM.findall(str(v[2])), "↔" in str(v[-1])
        for a in kay:
            if a.startswith(dis_on):
                g, c = yon.get(a, (False, False))
                yon[a] = (True, c or cift)
        for b in hed:
            if b.startswith(dis_on):
                g, c = yon.get(b, (False, False))
                yon[b] = (g or cift, True)
    return yon


def sa_baglam(wb):
    sac, pi = satirlar(wb, "SA_Aktorler"), satirlar(wb, "PA_Arayuzler")
    yon = yon_haritasi(pi, "SAC")
    L = ["flowchart LR", '  EH(("<b>EH sistemi</b>"))']
    sol = list(sac)[: (len(sac) + 1) // 2]
    for k, v in sac.items():
        L.append(f"  {nid(k)}{etiket(k, kisa(v[1]), v[2], w=26)}")
        lab = temiz(v[4])
        gir, cik = yon.get(k, (False, False))
        if gir and cik:
            L.append(f'  {nid(k)} <-->|"{lab}"| EH')
        elif gir:
            L.append(f'  {nid(k)} -->|"{lab}"| EH')
        elif cik:
            L.append(f'  EH -->|"{lab}"| {nid(k)}')
        else:
            L.append(f'  {nid(k)} -.-|"{lab}"| EH')
    return L


def sa_fonksiyon(wb):
    fa, sf = satirlar(wb, "OA_Faaliyetler"), satirlar(wb, "SA_Fonksiyonlar")
    L = ["flowchart LR", '  subgraph sg_oa["OA faaliyetleri"]', "    direction TB"]
    L += [f"    {nid(k)}{etiket(k, v[1], w=30)}" for k, v in fa.items()]
    L += ["  end", '  subgraph sg_sf["Sistem fonksiyonları (EH sistemi)"]', "    direction TB"]
    L += [f"    {nid(k)}{etiket(k, v[1], w=32)}" for k, v in sf.items()]
    L += ["  end"]
    for k, v in sf.items():
        for o in re.findall(r"OA-\d{2}", str(v[3])):
            L.append(f"  {nid(o)} --> {nid(k)}")
    return L


# ------------------------------------------------------------------ 3. LA (EH sistemi)
def la_tahsis(wb):
    """Her mantıksal bileşen bir kutu; içinde tahsis edilen fonksiyonlar ve gerçekledikleri sistem fonksiyonu."""
    lf, lc = satirlar(wb, "LA_Fonksiyonlar"), satirlar(wb, "LA_Bilesenler")
    kutular = []
    for k, v in lc.items():
        icerik = [f"{f} {fv[1]} ⟵ {fv[3]}" for f, fv in lf.items() if re.search(rf"\b{k}\b", str(fv[4]))]
        lab = f"<b>{k}</b> {sar(temiz(v[1]), 30)}<br/>" + "<br/>".join(f"· {sar(temiz(i), 40)}" for i in icerik)
        kutular.append((k, f'["{lab}"]'))
    return kutu_izgara(kutular)


def kutu_izgara(kutular, sutun=2):
    """Bağsız kutuları sütunlara dizer (görünmez bağlarla), oklar olmadan okunur bir ızgara."""
    L = ["flowchart TB"]
    for k, lab in kutular:
        L.append(f"  {nid(k)}{lab}")
    for s in range(sutun):
        kol = [k for i, (k, _) in enumerate(kutular) if i % sutun == s]
        for a, b in zip(kol, kol[1:]):
            L.append(f"  {nid(a)} ~~~ {nid(b)}")
    return L


def la_pa(wb):
    lc, pc = satirlar(wb, "LA_Bilesenler"), satirlar(wb, "PA_Bilesenler")
    kutular = []
    for k, v in pc.items():
        icerik = [f"{x} {kisa(lc[x][1])}" for x, xv in lc.items() if re.search(rf"\b{k}\b", str(xv[3]))]
        lab = f"<b>{k}</b> {sar(temiz(kisa(v[1])), 34)}<br/>" + "<br/>".join(f"· {temiz(i)}" for i in icerik)
        kutular.append((k, f'["{lab}"]'))
    return kutu_izgara(kutular)


def la_pa_tablo(wb):
    lc, pc = satirlar(wb, "LA_Bilesenler"), satirlar(wb, "PA_Bilesenler")
    out = tablo(["Mantıksal bileşen", "Fiziksel bileşen(ler)"], [(f"{k} {v[1]}", v[3]) for k, v in lc.items()])
    return out


# ------------------------------------------------------------------ 4. PA (EH sistemi)
PA_GRUP = [("RF", "RF sinyal yolu", "TB"), ("Güç", "Besleme", "LR"), ("Veri / ayrık", "Kontrol, veri ve ayrık sinyaller", "TB"),
           ("Termal / mekanik / EM", "Termal, mekanik ve elektromanyetik (eş-konum)", "LR")]


def arayuz_diyagram(dugum_ad, arayuzler, tur, yon="LR", dis_on=("SAC", "ACT")):
    """Yönlü arayüz diyagramı: yalnız bu türdeki arayüzler ve uçları. Etiket = kimlik + akış (kısaltılmadan sarılır)."""
    L, kenar, kul = [f"flowchart {yon}"], [], []
    for k, v in arayuzler.items():
        if str(v[3]) != tur:
            continue
        for a in DUGUM.findall(str(v[1])):
            for b in DUGUM.findall(str(v[2])):
                kenar.append(f'  {nid(a)} {ok(v[5])}|"{k}<br/>{sar(temiz(v[4]), 26)}"| {nid(b)}')
                kul += [a, b]
    dis = []
    for d in dict.fromkeys(kul):
        ad = kisa(dugum_ad.get(d, d))
        if d.startswith(dis_on):
            L.append(f'  {nid(d)}[/"<b>{d}</b><br/>{sar(temiz(ad), 24)}"/]')
            dis.append(nid(d))
        elif "anten" in ad.lower():
            L.append(f'  {nid(d)}(["<b>{d}</b><br/>{sar(temiz(ad), 24)}"])')
        else:
            L.append(f'  {nid(d)}["<b>{d}</b><br/>{sar(temiz(ad), 24)}"]')
    L += kenar
    if dis:
        L += [DIS_STIL, f"  class {','.join(dis)} dis"]
    return L


def pa_bolum(wb, no, baslik_on=""):
    pc, sac, pi = satirlar(wb, "PA_Bilesenler"), satirlar(wb, "SA_Aktorler"), satirlar(wb, "PA_Arayuzler")
    ad = {k: v[1] for k, v in pc.items()} | {k: v[1] for k, v in sac.items()}
    md = []
    for i, (tur, bas, yon) in enumerate(PA_GRUP, 1):
        md += blok(f"{no}.{i} {baslik_on}{bas}", arayuz_diyagram(ad, pi, tur, yon),
                   "Kesik çerçeveler sistem dışı aktörlerdir (SA_Aktorler); yuvarlak kutular anten. Oklar akış yönünü, "
                   "çift yönlü oklar karşılıklı değişimi gösterir." if i == 1 else None)
    md += [f"#### {no}.{len(PA_GRUP) + 1} {baslik_on}Arayüz tablosu (PA_Arayuzler)", ""]
    md += tablo(["Kimlik", "Kaynak", "Yön", "Hedef", "Tür", "Akış"],
                [(k, v[1], v[5], v[2], v[3], v[4]) for k, v in pi.items()])
    return md


# ------------------------------------------------------------------ 5. MPM
def mpm_baglam(wb):
    act, mpi = satirlar(wb, "MPM_Aktorler"), satirlar(wb, "MPM_PA_Arayuzler")
    yon = yon_haritasi(mpi, "ACT")
    L = ["flowchart LR", '  MPM(("<b>MPM</b><br/>PC-03"))']
    for k, v in act.items():
        kar = v[6] if len(v) > 6 else None
        L.append(f"  {nid(k)}{etiket(k, kisa(v[1]), kisa(str(kar).split(';')[0]) if kar else None, w=28)}")
        lab = temiz(v[2])
        gir, cik = yon.get(k, (False, False))
        if gir and cik:
            L.append(f'  {nid(k)} <-->|"{lab}"| MPM')
        elif gir:
            L.append(f'  {nid(k)} -->|"{lab}"| MPM')
        elif cik:
            L.append(f'  MPM -->|"{lab}"| {nid(k)}')
        else:
            L.append(f'  MPM -.->|"{lab}"| {nid(k)}')
    return L


def mpm_sa(wb):
    lf, mf = satirlar(wb, "LA_Fonksiyonlar"), satirlar(wb, "MPM_Fonksiyonlar")
    kul = list(dict.fromkeys(x for v in mf.values() for x in re.findall(r"LF-\d{2}", str(v[4]))))
    L = ["flowchart LR", '  subgraph sg_lf["EH sistemi mantıksal fonksiyonları (LF)"]', "    direction TB"]
    L += [f"    {nid(k)}{etiket(k, lf[k][1], lf[k][4], w=28)}" for k in kul if k in lf]
    L += ["  end", '  subgraph sg_mf["MPM fonksiyonları (MPM SA, MF)"]', "    direction TB"]
    L += [f"    {nid(k)}{etiket(k, v[1], w=30)}" for k, v in mf.items()]
    L += ["  end"]
    for k, v in mf.items():
        for f in re.findall(r"LF-\d{2}", str(v[4])):
            L.append(f"  {nid(f)} --> {nid(k)}")
    return L


MPM_DURUM = [("KAPALI", "Kapalı"), ("ISINMA", "Isınma"), ("BEKLEME-1", "Bekleme-1 (Hazır-soğuk)"),
             ("BEKLEME-2", "Bekleme-2 (Hazır-sıcak)"), ("TX", "Yayın (TX)"), ("SUSTURMA", "RF Susturma"),
             ("BOZULMU", "Bozulmuş Mod"), ("BAKIM", "Bakım / IBIT"), ("INHIBIT", "EMCON Hard-Inhibit")]


def _durum(tok):
    t = tok.upper().replace("İ", "I").replace("Ş", "S")
    for k, _ in MPM_DURUM:
        if k in t:
            return "s_" + re.sub(r"[^A-Z0-9]", "", k)
    return None


def mpm_mod(wb):
    ws = wb["MPM_Modlar"]
    L = ["stateDiagram-v2"]
    L += [f'  state "{temiz(ad)}" as s_{re.sub(r"[^A-Z0-9]", "", k)}' for k, ad in MPM_DURUM]
    L.append("  [*] --> s_KAPALI")
    for r in range(2, ws.max_row + 1):
        gecis, sure = str(ws.cell(r, 4).value or ""), str(ws.cell(r, 5).value or "")
        bas = gecis.split(":")[0]
        if "Herhangi" in bas:
            hedef = _durum(bas.split("→")[-1])
            if hedef:
                L.append(f"  note left of {hedef} : her aktif moddan, {temiz(sure)}")
            continue
        for o in ("↔", "→"):
            if o in bas:
                a, b = bas.split(o, 1)
                kaynaklar = [_durum(x) for x in a.split("/")]
                hb = _durum(b)
                for ka in kaynaklar:
                    if ka and hb:
                        lab = temiz(sure if sure not in ("—", "None") else "")
                        L.append(f"  {ka} --> {hb}" + (f" : {lab}" if lab else ""))
                        if o == "↔":
                            L.append(f"  {hb} --> {ka}")
                break
    return L


def akislar(mlc):
    """MLC'ler paralel akışlara (MPM_LA_Bilesenler 'Akış' sütunu): {akış adı: [MLC, ...]} — sıra korunur."""
    out = {}
    for k, v in mlc.items():
        out.setdefault(str(v[4] or "—"), []).append(k)
    return out


def mpm_la(wb):
    """Paralel akışlar yan yana sütunlar; her sütunda mantıksal bileşenler akış sırasıyla, içlerinde fonksiyonları."""
    mlf, mlc = satirlar(wb, "MPM_LA_Fonksiyonlar"), satirlar(wb, "MPM_LA_Bilesenler")
    L, yer = ["flowchart LR"], set()
    ak = akislar(mlc)
    for i, (adi, uyeler) in enumerate(ak.items(), 1):
        L += [f'  subgraph sg_ak{i}["Akış {temiz(adi)}"]', "    direction TB"]
        for k in uyeler:
            L += [f'    subgraph {nid(k)}_sg["{temiz(k)} {temiz(mlc[k][1])}"]', "      direction TB"]
            icerik = []
            for f, fv in mlf.items():
                tah = re.findall(r"MLC-\d{2}", str(fv[4]))
                if tah and k == tah[0] and f not in yer:
                    yer.add(f)
                    diger = [x for x in tah if x != k]
                    ek = f"⟵ {fv[3]}" + (f" · ayrıca {', '.join(diger)}" if diger else "")
                    L.append(f"      {nid(f)}{etiket(f, fv[1], ek, w=24)}")
                    icerik.append(f)
            for a, b in zip(icerik, icerik[1:]):
                L.append(f"      {nid(a)} ~~~ {nid(b)}")
            L.append("    end")
        for a, b in zip(uyeler, uyeler[1:]):
            L.append(f"    {nid(a)}_sg --> {nid(b)}_sg")
        L.append("  end")
    for a in range(1, len(ak)):
        L.append(f"  sg_ak{a} ~~~ sg_ak{a + 1}")
    return L


MLI_GRUP = [(("RF", "Güç"), "RF sinyal yolu, besleme ve yüksek gerilim (akış 1 ve 2)", {1, 2}),
            (("Komut",), "Komut ve emniyet ayrıkları", None), (("Koruma",), "Koruma ve izleme", None),
            (("Termal",), "Termal", None)]


def mpm_la_arayuz(wb, gruplar, odak=None, yon="LR"):
    """Akışlar sütun; 'odak' verilirse diğer akışların bileşenleri tek bir özet düğümünde toplanır."""
    mlc, act, mli = satirlar(wb, "MPM_LA_Bilesenler"), satirlar(wb, "MPM_Aktorler"), satirlar(wb, "MPM_LA_Arayuzler")
    satir = {k: v for k, v in mli.items() if str(v[6]) in gruplar}
    ak = akislar(mlc)
    serit = {k: i for i, (_, uy) in enumerate(ak.items(), 1) for k in uy}
    ozet = {}

    def dugum(x):
        if odak and x.startswith("MLC") and serit[x] not in odak:
            ozet.setdefault(serit[x], []).append(x)
            return f"ozet_{serit[x]}"
        return nid(x)
    kenar = []
    for k, v in satir.items():
        lab = f"{k}<br/>{sar(temiz(v[5]), 18)}"
        for a in DUGUM.findall(str(v[1])):
            for b in DUGUM.findall(str(v[2])):
                e = f'  {dugum(a)} {ok(v[7])}|"{lab}"| {dugum(b)}'
                if e not in kenar:
                    kenar.append(e)
    kul = list(dict.fromkeys(x for v in satir.values() for x in DUGUM.findall(f"{v[1]} {v[2]}")))
    L = [f"flowchart {yon}"]
    for i, (adi, uyeler) in enumerate(ak.items(), 1):
        burada = [k for k in uyeler if k in kul and not (odak and i not in odak)]
        if not burada:
            continue
        L += [f'  subgraph sg_ak{i}["Akış {temiz(adi)}"]', "    direction TB"]
        L += [f"    {nid(k)}{etiket(k, mlc[k][1], w=22)}" for k in burada]
        L.append("  end")
    for i, uy in ozet.items():
        uy = list(dict.fromkeys(uy))
        adi = list(ak)[i - 1]
        L.append(f'  ozet_{i}["<i>Akış {temiz(adi.split("—")[0].strip())} bileşenleri</i><br/>{", ".join(uy)}"]')
    dis = []
    for x in kul:
        if x.startswith("ACT"):
            L.append(f'  {nid(x)}[/"<b>{x}</b><br/>{sar(temiz(kisa(act[x][1])), 22)}"/]')
            dis.append(nid(x))
    L += kenar
    if dis:
        L += [DIS_STIL, f"  class {','.join(dis)} dis"]
    return L


def mpm_pa(wb):
    mlc, mpc = satirlar(wb, "MPM_LA_Bilesenler"), satirlar(wb, "MPM_PA_Bilesenler")
    kutular = []
    for k, v in mpc.items():
        icerik = [f"{x} {mlc[x][1]}" for x in re.findall(r"MLC-\d{2}", str(v[2])) if x in mlc]
        lab = (f"<b>{k}</b> {sar(temiz(kisa(v[1])), 30)}<br/><i>{sar(temiz(v[3]), 34)}</i><br/>"
               + "<br/>".join(f"· {temiz(i)}" for i in icerik))
        kutular.append((k, f'["{lab}"]'))
    return kutu_izgara(kutular)


MPI_GRUP = [(("RF", "Güç"), "RF sinyal yolu ve besleme", "TB"), (("Kontrol / veri",), "Kontrol ve veri", "LR"),
            (("Termal / mekanik",), "Termal ve mekanik", "LR")]


def mpm_pa_arayuz(wb, turler, yon="LR"):
    mpc, act, mpi = satirlar(wb, "MPM_PA_Bilesenler"), satirlar(wb, "MPM_Aktorler"), satirlar(wb, "MPM_PA_Arayuzler")
    ad = {k: v[1] for k, v in mpc.items()} | {k: v[1] for k, v in act.items()}
    L = None
    for t in turler:
        part = arayuz_diyagram(ad, mpi, t, yon, dis_on=("ACT",))
        if L is None:
            L = part
        else:
            mevcut = set(L)
            L += [x for x in part[1:] if x not in mevcut]
    # sınıf satırlarını sona topla
    sinif = [x for x in L if x.startswith("  class ") or x.startswith("  classDef")]
    L = [x for x in L if x not in sinif]
    dis = sorted({d for x in sinif if x.startswith("  class ") for d in x[8:].split(" ")[0].split(",")})
    if dis:
        L += [DIS_STIL, f"  class {','.join(dis)} dis"]
    return L


def konfig_bolum(wb, baslik):
    """Konfigürasyon ağacı: fiziksel bileşen → alt bileşenler (tablo; ok içermeyen kutu diyagramı yerine)."""
    mpc, sc = satirlar(wb, "MPM_PA_Bilesenler"), satirlar(wb, "ALT_Bilesenler")
    gruplar = {}
    for k, v in sc.items():
        u = str(v[1]).strip()
        if u.startswith("MPC"):
            gruplar.setdefault(u, []).append((k, v))
    rows = [(f"{u} {kisa(mpc[u][1])}", k, v[2], v[3], v[4]) for u in mpc for k, v in gruplar.get(u, [])]
    return [f"#### {baslik}", ""] + tablo(["Fiziksel bileşen", "Alt bileşen", "Ad", "İşlev", "Kritik parametre"], rows)


def mpm_pa_tablo(wb):
    mpc = satirlar(wb, "MPM_PA_Bilesenler")
    return tablo(["Fiziksel bileşen", "Ad", "Tip", "Gerçeklediği mantıksal bileşenler"],
                 [(k, v[1], v[3], v[2]) for k, v in mpc.items()])


def anten_konfig(wb, kod):
    pc, sc = satirlar(wb, "PA_Bilesenler"), satirlar(wb, "ALT_Bilesenler")
    parca = [(k, v) for k, v in sc.items() if str(v[1]).startswith("PC-05")]
    L = ["flowchart TB", f"  {nid('PC-04')}{etiket('PC-04', pc['PC-04'][1])}"]
    for p in ("PC-05", "PC-06"):
        L.append(f"  {nid(p)}{etiket(p, pc[p][1], w=34)}")
        L.append(f"  {nid('PC-04')} -->|RF| {nid(p)}")
    L.append(f'  subgraph sg_cfg["{temiz(kod)}: her TX antenin konfigürasyon parçaları"]')
    L.append("    direction TB")
    L += [f"    {nid(k)}{etiket(k, v[2], v[4], w=30)}" for k, v in parca]
    L.append("  end")
    L += [f"  {nid('PC-05')} --> sg_cfg", f"  {nid('PC-06')} --> sg_cfg"]
    if any("komut" in str(v[2]).lower() for _, v in parca):
        L.append(f"  {nid('PC-01')}{etiket('PC-01', pc['PC-01'][1])}")
        k = next(k for k, v in parca if "komut" in str(v[2]).lower())
        L.append(f'  {nid("PC-01")} -.->|"polarizasyon komutu"| {nid(k)}')
    return L


# ------------------------------------------------------------------ blok şemaları (fiziksel katman; kullanıcı isteği 2026-12-01)
RENK = {"RF": "#c0392b", "Güç": "#e67e22", "Kontrol": "#2471a3", "Ayrık": "#2471a3", "Veri / ayrık": "#7d3c98",
        "Kontrol / veri": "#2471a3", "Veri": "#7d3c98", "Ölçüm": "#138d75", "Işın": "#b7950b", "Isı": "#7f8c8d",
        "Termal / mekanik / EM": "#7f8c8d", "Termal / mekanik": "#7f8c8d", "Mekanik": "#a6acaf", "Yazılım": "#5d6d7e",
        "Bağlantı": "#566573"}
RENK_ACIKLAMA = ("Çizgi renkleri: RF kırmızı, güç ve yüksek gerilim turuncu, kontrol ve ayrık sinyaller mavi, veri mor, ölçüm "
                 "yeşil, elektron ışını sarı, ısı ve mekanik gri. Kesik çerçeveler dış birimlerdir.")


def renkli(kenarlar):
    """[(kenar satırı, tür)] → kenar satırları + linkStyle renkleri."""
    L = [k for k, _ in kenarlar]
    for i, (_, t) in enumerate(kenarlar):
        L.append(f"  linkStyle {i} stroke:{RENK.get(t, '#555')},stroke-width:2px")
    return L


def blok_eh(wb):
    pc, sac, pi = satirlar(wb, "PA_Bilesenler"), satirlar(wb, "SA_Aktorler"), satirlar(wb, "PA_Arayuzler")
    kul = list(dict.fromkeys(x for v in pi.values() for x in DUGUM.findall(f"{v[1]} {v[2]}")))
    L = ["flowchart LR", '  subgraph sg_eh["EH sistemi"]', "    direction LR"]
    for k, v in pc.items():
        ad = sar(temiz(kisa(v[1])), 22)
        sekil = ('(["', '"])') if "anten" in str(v[1]).lower() else ('["', '"]')
        L.append(f"    {nid(k)}{sekil[0]}<b>{k}</b><br/>{ad}{sekil[1]}")
    L.append("  end")
    dis = [x for x in kul if x.startswith("SAC")]
    L += [f'  {nid(x)}[/"<b>{x}</b><br/>{sar(temiz(kisa(sac[x][1])), 20)}"/]' for x in dis]
    kenar = []
    for k, v in pi.items():
        for a in DUGUM.findall(str(v[1])):
            for b in DUGUM.findall(str(v[2])):
                kenar.append((f'  {nid(a)} {ok(v[5])}|"{k}"| {nid(b)}', str(v[3])))
    L += renkli(kenar)
    L += [DIS_STIL, f"  class {','.join(nid(x) for x in dis)} dis"]
    return L


def blok_mpm(wb):
    mpc, act, sc, mpi = (satirlar(wb, "MPM_PA_Bilesenler"), satirlar(wb, "MPM_Aktorler"), satirlar(wb, "ALT_Bilesenler"),
                         satirlar(wb, "MPM_PA_Arayuzler"))
    L = ["flowchart LR", '  subgraph sg_mpm["MPM (PC-03)"]', "    direction LR"]
    for k, v in mpc.items():
        alt = [kisa(s[2]) for s in sc.values() if str(s[1]).strip() == k]
        icerik = "<br/>".join(f"· {sar(temiz(a), 30)}" for a in alt)
        L.append(f'    {nid(k)}["<b>{k} {sar(temiz(kisa(v[1])), 26)}</b>' + (f"<br/>{icerik}" if icerik else "") + '"]')
    L.append("  end")
    kul = list(dict.fromkeys(x for v in mpi.values() for x in DUGUM.findall(f"{v[1]} {v[2]}") if x.startswith("ACT")))
    L += [f'  {nid(x)}[/"<b>{x}</b><br/>{sar(temiz(kisa(act[x][1])), 20)}"/]' for x in kul]
    kenar = []
    for k, v in mpi.items():
        for a in DUGUM.findall(str(v[1])):
            for b in DUGUM.findall(str(v[2])):
                kenar.append((f'  {nid(a)} {ok(v[5])}|"{k}"| {nid(b)}', str(v[3])))
    L += renkli(kenar)
    L += [DIS_STIL, f"  class {','.join(nid(x) for x in kul)} dis"]
    return L


SC_ID = re.compile(r"\b(?:SC-[A-Z]+-\d{2}|ACT-\d{2})\b")


def blok_ic(wb, m):
    """Bir MPM fiziksel bileşeninin iç blok şeması: kendi alt bileşenleri, aralarındaki ve dışa giden yönlü bağlantılar."""
    mpc, act, sc, sci = (satirlar(wb, "MPM_PA_Bilesenler"), satirlar(wb, "MPM_Aktorler"), satirlar(wb, "ALT_Bilesenler"),
                         satirlar(wb, "ALT_Arayuzler"))
    ust = {k: str(v[1]).strip() for k, v in sc.items()}
    kendi = [k for k, u in ust.items() if u == m]
    satir = {k: v for k, v in sci.items()
             if any(ust.get(x) == m for x in SC_ID.findall(f"{v[1]} {v[2]}"))
             and (str(v[3]) != "Bağlantı" or m == "MPC-07")}
    kul = list(dict.fromkeys(x for v in satir.values() for x in SC_ID.findall(f"{v[1]} {v[2]}")))
    dugum = lambda x: f'{nid(x)}["<b>{x}</b><br/>{sar(temiz(kisa(sc[x][2])), 22)}"]'  # noqa: E731
    L = ["flowchart LR", f'  subgraph sg_m["{m} {temiz(kisa(mpc[m][1]))}"]', "    direction LR"]
    aileler = list(dict.fromkeys(re.sub(r"-\d{2}$", "", k) for k in kendi))
    BOLUM = {"SC-LV": "Giriş/LV bölümü", "SC-EPC": "HV bölümü"}
    for a in aileler:
        uyeler = [k for k in kendi if k.startswith(a + "-")]
        if len(aileler) > 1:
            L += [f'    subgraph sg_{a.replace("-", "_")}["{BOLUM.get(a, a)}"]', "      direction LR"]
            L += [f"      {dugum(k)}" for k in uyeler] + ["    end"]
        else:
            L += [f"    {dugum(k)}" for k in uyeler]
    L.append("  end")
    dis_sg = {}
    for x in kul:
        if x in kendi or x.startswith("ACT"):
            continue
        dis_sg.setdefault(ust[x], []).append(x)
    for u, uy in dis_sg.items():
        L += [f'  subgraph sg_{nid(u)}["{temiz(u)} {temiz(kisa(mpc[u][1]))}"]', "    direction TB"]
        L += [f"    {dugum(x)}" for x in uy] + ["  end", f"  style sg_{nid(u)} fill:#fafafa,stroke:#999,stroke-dasharray: 3 3"]
    disa = [x for x in kul if x.startswith("ACT")]
    L += [f'  {nid(x)}[/"<b>{x}</b><br/>{sar(temiz(kisa(act[x][1])), 20)}"/]' for x in disa]
    kenar = []
    for k, v in satir.items():
        for a in SC_ID.findall(str(v[1])):
            for b in SC_ID.findall(str(v[2])):
                kenar.append((f'  {nid(a)} {ok(v[5])}|"{sar(temiz(v[4]), 20)}"| {nid(b)}', str(v[3])))
    L += renkli(kenar)
    if disa:
        L += [DIS_STIL, f"  class {','.join(nid(x) for x in disa)} dis"]
    tab_ = [(k, v[1], v[5], v[2], v[3], v[4]) for k, v in satir.items()]
    return L, tab_


def blok_dokumani(P, wb0, f0, plat, model_ad):
    md = [f"# Blok şemaları — {P['ad']} (fiziksel katman)", "",
          f"Bu doküman `tools/model_cizim.py {plat}` ile tabanın (`{f0}`) model sayfalarından üretilir; elle düzenlenmez. "
          f"Arcadia modeli: [{model_ad}]({model_ad}).", "",
          "**İçerik:** §1 EH sistemi blok şeması (LRU seviyesi), §2 MPM blok şeması (fiziksel bileşen seviyesi), §3 MPM "
          "fiziksel bileşenlerinin iç blok şemaları (alt bileşen seviyesi)"
          + (", §4 devre seviyesi şemalar (tasarım ve tedarik)" if P["on"] == "IHA" else "") + ". Varyantlarda yapı aynıdır; farklar (pod mimarisi, "
          "jette konvansiyonel TWT) varyant dokümanlarında.", "", RENK_ACIKLAMA, ""]
    pi, mpi = satirlar(wb0, "PA_Arayuzler"), satirlar(wb0, "MPM_PA_Arayuzler")
    md += ["## 1. EH sistemi blok şeması", ""]
    md += blok("1.1 EH sistemi — fiziksel bileşenler ve arayüzler", blok_eh(wb0),
               "Oklar üzerindeki kimlikler aşağıdaki tabloda (PA_Arayuzler).")
    md += tablo(["Kimlik", "Kaynak", "Yön", "Hedef", "Tür", "Akış"], [(k, v[1], v[5], v[2], v[3], v[4]) for k, v in pi.items()])
    md += ["## 2. MPM blok şeması", ""]
    md += blok("2.1 MPM — fiziksel bileşenler, alt bileşenleri ve arayüzler", blok_mpm(wb0),
               "Her fiziksel bileşen kutusunda alt bileşenleri listelenir; oklar üzerindeki kimlikler aşağıdaki tabloda "
               "(MPM_PA_Arayuzler).")
    md += tablo(["Kimlik", "Kaynak", "Yön", "Hedef", "Tür", "Akış"], [(k, v[1], v[5], v[2], v[3], v[4]) for k, v in mpi.items()])
    md += ["## 3. MPM fiziksel bileşenlerinin iç blok şemaları", "",
           "Her şemada bileşenin kendi alt bileşenleri düz çerçevede; bağlandığı diğer bileşenlerin alt bileşenleri kesik "
           "çerçevede, dış birimler paralelkenar. Bağlantılar ALT_Arayuzler'den (SCI-xx).", ""]
    for i, (m, v) in enumerate(satirlar(wb0, "MPM_PA_Bilesenler").items(), 1):
        L, t = blok_ic(wb0, m)
        md += blok(f"3.{i} {m} {kisa(v[1])}", L, f"*{tab(v[3])}*")
        md += tablo(["Kimlik", "Kaynak", "Yön", "Hedef", "Tür", "Akış"], t)
    if P["on"] == "IHA":   # devre seviyesi şemalar (İHA tabanı değerleriyle): tools/devre/, tools/devre_semalari.py
        import devre_semalari
        devre_semalari.main()
        md += (ROOT / "tools" / "devre" / "aciklama.md").read_text(encoding="utf-8").splitlines() + [""]
    return md


# ------------------------------------------------------------------ farklar
def fark(wb0, wb1):
    out = []
    for sh in MODEL:
        a, b = satirlar(wb0, sh), satirlar(wb1, sh)
        hb = basliklar(wb1, sh)
        for k in b:
            if k not in a:
                out.append((sh, k, "eklendi", "", " · ".join(str(x) for x in b[k][1:] if x)))
                continue
            for i, (x, y) in enumerate(zip(a[k], b[k])):
                if x != y:
                    out.append((sh, k, hb[i] if i < len(hb) else f"sütun {i + 1}", x, y))
        for k in a:
            if k not in b:
                out.append((sh, k, "silindi", "", ""))
    return out


ESIK = [("MPM çıkışı", "EHS-PA-002"), ("MPM giriş gücü limiti", "EHS-PA-013"), ("MPM ısısı", "EHS-PA-021"),
        ("MPM kütlesi", "EHS-PA-018"), ("Ani akım", "MPM-SA-087"), ("Lineer kazanç", "EHS-PA-106"),
        ("RF yolu (anahtar + kablo)", "EHS-PA-033"), ("TX anten", "EHS-PA-037")]


# ------------------------------------------------------------------ dokümanlar
def sistem_dokumani(P, wb0, f0, farklar, vw, plat):
    md = [f"# Arcadia modeli — {P['ad']}: EH sistemi ve MPM alt sistemi", "",
          f"Bu doküman `tools/model_cizim.py {plat}` ile çalışma kitaplarının model sayfalarından üretilir; elle "
          "düzenlenmez. Diyagramlar GitHub'da doğrudan görüntülenir (Mermaid).", "",
          f"**Yapı:** ortak model tabandan (`{f0}`) bir kez çizilir: EH sistemi (§1–4) ve MPM alt sistemi (§5–6). Varyantlar ("
          + ", ".join(k for k, _ in P["varyantlar"]) + ") için yalnız tabana göre değişen model elemanları ayrı dokümanda "
          "gösterilir. Arcadia zinciri: OA → SA → LA → PA → (MPM = PC-03) → MPM SA → MPM LA → MPM PA → alt bileşenler.", ""]
    md += ["## 0. Ortak ve varyanta özgü kısımlar", "", "| Model sayfası | " + " | ".join(k for k, _ in P["varyantlar"]) + " |",
           "|---|" + "---|" * len(vw)]
    for sh in MODEL:
        hucre = []
        for k, _, _ in vw:
            ids = sorted({x[1] for x in farklar[k] if x[0] == sh})
            hucre.append("ortak" if not ids else ", ".join(ids) if len(ids) <= 4 else f"{len(ids)} eleman")
        md.append(f"| {sh} | " + " | ".join(hucre) + " |")
    md += ["", "*'ortak': tabanla aynı. Değerler (güç, ısı, kütle) bu tabloda değil, varyant dosyasında.*", ""]
    md += ["## 1. Operasyonel analiz (OA)", ""]
    md += blok("1.1 Operasyonel varlıklar ve kabiliyetler", oa_varlik(wb0))
    md += blok("1.2 Operasyonel faaliyetler (görev akışı)", oa_faaliyet(wb0))
    md += blok("1.3 Operasyonel modlar", oa_mod(wb0))
    md += ["## 2. Sistem analizi (SA) — EH sistemi", ""]
    md += blok("2.1 Sistem bağlamı (dış aktörler)", sa_baglam(wb0),
               "EH sistemi kara kutu olarak; okların yönü PA arayüzlerinden (PA_Arayuzler) gelir. Kesik bağ: dolaylı değişim.")
    md += blok("2.2 OA faaliyetleri → sistem fonksiyonları (SF)", sa_fonksiyon(wb0))
    sf = satirlar(wb0, "SA_Fonksiyonlar")
    md += tablo(["Kimlik", "Sistem fonksiyonu", "Açıklama", "OA faaliyeti"], [(k, v[1], v[2], v[3]) for k, v in sf.items()])
    md += ["## 3. Mantıksal mimari (LA) — EH sistemi", ""]
    md += blok("3.1 Mantıksal fonksiyonların mantıksal bileşenlere tahsisi", la_tahsis(wb0),
               "Her mantıksal fonksiyonun altında gerçeklediği sistem fonksiyonu (⟵ SF) yazılıdır.")
    md += ["#### 3.2 Mantıksal bileşenlerin fiziksel bileşenlere tahsisi (LA → PA)", ""] + la_pa_tablo(wb0)
    md += ["## 4. Fiziksel mimari (PA) — EH sistemi, taban", "",
           "Fiziksel arayüzler türlerine göre ayrı diyagramlarda; tam liste bölüm sonundaki tabloda.", ""]
    md += pa_bolum(wb0, 4)
    return md


def mpm_dokumani(wb0):
    md = ["## 5. MPM alt sistemi", "",
          "MPM'in yapısı bütün varyantlarda aynıdır; değerler varyant dosyasında. **İzlenebilirlik:** EH sistemi LF (PC-03'e "
          "tahsisli LC'ler) → MPM fonksiyonu (MF) → MPM mantıksal fonksiyonu (MLF) → MPM mantıksal bileşeni (MLC) → MPM "
          "fiziksel bileşeni (MPC) → alt bileşen (SC).", ""]
    md += blok("5.1 MPM bağlam diyagramı (aktörler)", mpm_baglam(wb0),
               "Her aktörün altında EH sistemi PA'sındaki karşılığı yazılıdır; okların yönü MPM_PA_Arayuzler'den gelir.")
    md += blok("5.2 MPM sistem analizi (SA): EH sistemi fonksiyonları → MPM fonksiyonları", mpm_sa(wb0))
    md += blok("5.3 MPM durumları", mpm_mod(wb0))
    md += blok("5.4 MPM mantıksal mimarisi: paralel akışlar, mantıksal bileşenler ve fonksiyonları", mpm_la(wb0),
               "Üç paralel akış: 1 RF sinyal yolu, 2 besleme ve yüksek gerilim, 3 kontrol, emniyet, izleme ve termal. Akış "
               "içindeki oklar mantıksal sırayı gösterir; akışlar arası bağlar §5.5'te. Her fonksiyonun altında üst MPM "
               "fonksiyonu (⟵ MF) yazılıdır.")
    for i, (gr, bas, odak) in enumerate(MLI_GRUP, 1):
        md += blok(f"5.5.{i} MPM mantıksal arayüzleri — {bas}", mpm_la_arayuz(wb0, gr, odak, "TB" if odak else "LR"),
                   "Diğer akışın bileşenleri italik özet kutusunda toplanır; ayrıntısı ilgili diyagramda." if odak else None)
    mli = satirlar(wb0, "MPM_LA_Arayuzler")
    md += [f"#### 5.5.{len(MLI_GRUP) + 1} MPM mantıksal arayüz tablosu (MPM_LA_Arayuzler)", ""]
    md += tablo(["Kimlik", "Kaynak", "Yön", "Hedef", "Akış", "İlgili gereksinim"],
                [(k, v[1], v[7], v[2], v[3], v[4]) for k, v in mli.items()])
    md += ["#### 5.6 MPM mantıksal → fiziksel bileşenler (MLC → MPC)", ""] + mpm_pa_tablo(wb0)
    for i, (tr_, bas, yon) in enumerate(MPI_GRUP, 1):
        md += blok(f"5.7.{i} MPM fiziksel arayüzleri — {bas}", mpm_pa_arayuz(wb0, tr_, yon))
    mpi = satirlar(wb0, "MPM_PA_Arayuzler")
    md += [f"#### 5.7.{len(MPI_GRUP) + 1} MPM fiziksel arayüz tablosu (MPM_PA_Arayuzler)", ""]
    md += tablo(["Kimlik", "Kaynak", "Yön", "Hedef", "Tür", "Akış"], [(k, v[1], v[5], v[2], v[3], v[4]) for k, v in mpi.items()])
    md += ["## 6. Konfigürasyon ağacı — MPM", ""]
    md += konfig_bolum(wb0, "6.1 MPM fiziksel bileşenleri → alt bileşenler (konfigürasyon parçaları)")
    return md


def uret(plat):
    P = PLATFORM[plat]
    kl = ROOT / P["klasor"]
    k0, f0 = P["taban"]
    sis_ad = f"Model_{P['on']}.md"
    wb0 = load_workbook(kl / f0)
    vw = [(k, f, load_workbook(kl / f)) for k, f in P["varyantlar"]]
    farklar = {k: fark(wb0, wb) for k, _, wb in vw}
    linkler = ", ".join(f"[{ad}]({ad})" for ad, _, _ in P["gruplar"])
    sis = sistem_dokumani(P, wb0, f0, farklar, vw, plat) + mpm_dokumani(wb0) + ["---", "", f"Varyant farkları: {linkler}", ""]
    dosyalar = [(sis_ad, sis), (f"Blok_Semalari_{P['on']}.md", blok_dokumani(P, wb0, f0, plat, sis_ad))]
    vd = {k: (f, wb) for k, f, wb in vw}
    for ad, baslik, kodlar in P["gruplar"]:
        g = [f"# Arcadia modeli — {P['ad']}: {baslik}", "",
             f"Ortak model (EH sistemi ve MPM): [{sis_ad}]({sis_ad}). Bu dosya yalnız tabana (`{f0}`) "
             f"göre değişenleri gösterir; `tools/model_cizim.py {plat}` ile üretilir.", "",
             "## 7. Varyant farkları", "", "### 7.1 Değerler (yapı aynı, değerler varyanta göre)", "",
             "| Gereksinim | " + " | ".join([k0] + kodlar) + " |", "|---|" + "---|" * (len(kodlar) + 1)]
        for e, rid in ESIK:
            g.append(f"| {e} ({rid}) | " + " | ".join(tab(gereksinim(w, rid)) for w in [wb0] + [vd[k][1] for k in kodlar]) + " |")
        g.append("")
        for i, k in enumerate(kodlar, 2):
            f, wb = vd[k]
            fk = farklar[k]
            g += [f"### 7.{i} {k} — `{f}`", "", f"*{tab(wb['Varyant']['A1'].value)}*", ""]
            pa_deg = sorted({x[1] for x in fk if x[0] in ("PA_Bilesenler", "PA_Arayuzler")})
            j = 1
            if set(pa_deg) <= {"PC-05", "PC-06", "PI-25"}:
                g += blok(f"7.{i}.{j} TX anten konfigürasyonu ({k})", anten_konfig(wb, k),
                          "Yalnız TX anten bileşeni ve konfigürasyon parçaları tabandan farklı; geri kalan PA ortak modeldeki gibi.")
            else:
                g += [f"#### 7.{i}.{j} Fiziksel mimari ({k})", "", "Mimari tabandan farklı; bütün fiziksel arayüzler yeniden "
                      "çizildi.", ""]
                g += [x.replace("#### ", "##### ") for x in pa_bolum(wb, f"7.{i}.{j}")]
                j += 1
                if any(x[0] == "LA_Bilesenler" for x in fk):
                    g += [f"#### 7.{i}.{j} LA → PA tahsisi ({k})", ""] + la_pa_tablo(wb)
                    j += 1
                g += blok(f"7.{i}.{j} TX anten konfigürasyonu ({k})", anten_konfig(wb, k))
            j += 1
            if any(x[0] in ("MPM_PA_Bilesenler", "MPM_PA_Arayuzler") or
                   (x[0] == "ALT_Bilesenler" and not x[1].startswith("SC-ANT")) for x in fk):
                g += [f"#### 7.{i}.{j} MPM fiziksel bileşenleri ({k})", "", "MPM fiziksel yapısı tabandan farklı (yükselteç "
                      "sınıfı).", ""] + mpm_pa_tablo(wb)
                j += 1
                g += konfig_bolum(wb, f"7.{i}.{j} MPM konfigürasyon ağacı ({k})")
            g += [f"#### 7.{i}.x Model fark tablosu ({k} − {k0})", "", "| Sayfa | Eleman | Alan | Taban | Varyant |",
                  "|---|---|---|---|---|"]
            for sh, eid, alan, x0, x1 in fk:
                g.append(f"| {sh} | {eid} | {tab(alan)} | {tab(x0)} | {tab(x1)} |")
            g.append("")
        dosyalar.append((ad, g))
    for ad, icerik in dosyalar:
        out = kl / ad
        out.write_text("\n".join(icerik), encoding="utf-8")
        n = sum(1 for x in icerik if x == "```mermaid")
        print(f"{plat}: {out.relative_to(ROOT)} | {n} diyagram")
    print("farklar: " + ", ".join(f"{k} {len(v)}" for k, v in farklar.items()))


if __name__ == "__main__":
    for p in (sys.argv[1:] or ["IHA", "Ucak"]):
        uret(p)
