"""Arcadia model diyagramları (Mermaid, GitHub'da doğrudan görüntülenir) — platform klasörü başına tek doküman.

Ortak kısımlar (OA, LA, PA, MPM LA/PA, konfigürasyon parçaları) tabandan bir kez çizilir; her varyant için yalnız tabana
göre değişen model elemanları (fark tablosu + fark diyagramları) çizilir. Kaynak: çalışma kitaplarının model sayfaları.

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
    "IHA": dict(ad="MALE İHA", klasor="Tasarimlar/IHA", taban=("V0", "V0_Taban_IHA.xlsx"),
                varyantlar=[("V1", "V1_QuadRidge_EgikTekPort.xlsx"), ("V2", "V2_QuadRidge_Dairesel_Hibrit.xlsx"),
                            ("V3", "V3_QuadRidge_HV_Anahtar.xlsx"), ("P", "P_Pod_OnArka.xlsx")],
                cikti="Model_IHA.md", gruplar=[("Model_IHA_Varyantlar.md", "varyant farkları", ["V1", "V2", "V3", "P"])]),
    "Ucak": dict(ad="Jet uçağı", klasor="Tasarimlar/Ucak", taban=("J0", "J0_Taban_Jet.xlsx"),
                 varyantlar=[("J1", "J1_QuadRidge_EgikTekPort_Jet.xlsx"), ("J2", "J2_QuadRidge_Dairesel_Hibrit_Jet.xlsx"),
                             ("J3", "J3_QuadRidge_HV_Anahtar_Jet.xlsx"), ("J4", "J4_127RH1_GenisHuzme_Jet.xlsx"),
                             ("JP1", "JP1_Pod_QuadRidge_Jet.xlsx"), ("JP4", "JP4_Pod_127RH1_Jet.xlsx")],
                 cikti="Model_Ucak.md",
                 gruplar=[("Model_Ucak_Varyantlar.md", "gövde içi varyant farkları (J1–J4)", ["J1", "J2", "J3", "J4"]),
                          ("Model_Ucak_Podlar.md", "jet pod farkları (JP1, JP4)", ["JP1", "JP4"])]),
}
MODEL = ["OA_Varliklar", "OA_Kabiliyetler", "OA_Faaliyetler", "OA_Senaryolar", "OA_Modlar", "LA_Fonksiyonlar", "LA_Bilesenler",
         "PA_Bilesenler", "MPM_Aktorler", "MPM_Fonksiyonlar", "MPM_Modlar", "MPM_LA_Fonksiyonlar", "MPM_LA_Bilesenler",
         "MPM_LA_Arayuzler", "MPM_PA_Bilesenler", "ALT_Bilesenler"]
ID = re.compile(r"^[A-Z]{2,4}(?:-[A-Z]{2,4})?-\d{2}$")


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


def temiz(t, n=None):
    t = str(t or "").replace('"', "'").replace("|", "/").replace("#", "No").replace("<", "‹").replace(">", "›")
    t = t.replace(";", ",").replace("`", "'").strip()
    if n and len(t) > n:
        t = t[: n - 1].rstrip() + "…"
    return t


def tab(t, n=None):
    """Markdown tablo hücresi: yalnız '|' ve satır sonu kaçırılır, metin olduğu gibi kalır."""
    t = str(t or "").replace("|", "/").replace("\n", " ").strip()
    return t[: n - 1].rstrip() + "…" if n and len(t) > n else t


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


def etiket(kid, ad, ek=None, w=28, n=90):
    s = f"<b>{temiz(kid)}</b><br/>{sar(temiz(ad, n), w)}"
    if ek:
        s += f"<br/><i>{sar(temiz(ek, 60), w)}</i>"
    return f'["{s}"]'


def blok(baslik, satir, aciklama=None):
    out = [f"#### {baslik}", ""]
    if aciklama:
        out += [aciklama, ""]
    out += ["```mermaid", *satir, "```", ""]
    return out


def ust_duzey_ayir(text):
    """Virgül/noktalı virgülle ayır; parantez içindekiler bölünmez."""
    out, cur, d = [], "", 0
    for ch in str(text or ""):
        if ch in "([":
            d += 1
        elif ch in ")]":
            d = max(0, d - 1)
        if ch in ",;" and d == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return [x for x in out if x]


def parantez(t):
    m = re.search(r"\(([^)]*)\)", t)
    return m.group(1) if m else ""


# ------------------------------------------------------------------ diyagramlar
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
        L.append(f'  subgraph sg_esk["Eskort rolü"]')
        L += [f"    {nid(k)}" for k in esk]
        L.append("  end")
        for a, b in zip(esk, esk[1:]):
            L.append(f"  {nid(a)} --> {nid(b)}")
        L.append(f'  {nid(esk[-1])} -.->|"paket bilgisi"| {nid("OA-03")}')
    return L


def oa_mod(wb):
    md = satirlar(wb, "OA_Modlar")
    L = ["stateDiagram-v2"]
    L += [f'  state "{temiz(k)} {temiz(v[1], 40)}" as {nid(k)}' for k, v in md.items()]
    L.append(f"  [*] --> {nid('MD-01')}")
    for k, v in md.items():
        for seg in str(v[3] or "").split(";"):
            m = re.search(r"(.*)→\s*(MD-\d{2})", seg)
            if m:
                L.append(f"  {nid(k)} --> {nid(m.group(2))} : {temiz(m.group(1), 40).rstrip(' ,')}")
    for k, v in md.items():
        if "→" not in str(v[3] or ""):
            L.append(f"  note right of {nid(k)} : {temiz(v[3], 60)}")
    return L


def la_tahsis(wb):
    lf, lc = satirlar(wb, "LA_Fonksiyonlar"), satirlar(wb, "LA_Bilesenler")
    L = ["flowchart LR"]
    for k, v in lc.items():
        L.append(f'  subgraph {nid(k)}_sg["{temiz(k)} {temiz(v[1])}"]')
        L.append("    direction TB")
        for f, fv in lf.items():
            if k in str(fv[4]):
                L.append(f"    {nid(f)}{etiket(f, fv[1], w=30)}")
        L.append("  end")
    return L


def la_pa(wb):
    lc, pc = satirlar(wb, "LA_Bilesenler"), satirlar(wb, "PA_Bilesenler")
    L = ["flowchart LR", '  subgraph sg_lc["Mantıksal bileşenler (LA)"]', "    direction TB"]
    L += [f"    {nid(k)}{etiket(k, v[1])}" for k, v in lc.items()]
    L += ["  end", '  subgraph sg_pc["Fiziksel bileşenler (PA)"]', "    direction TB"]
    L += [f"    {nid(k)}{etiket(k, v[1], v[3], w=34)}" for k, v in pc.items()]
    L += ["  end"]
    for k, v in lc.items():
        for p in dict.fromkeys(re.findall(r"PC-\d{2}", str(v[3]))):
            L.append(f"  {nid(k)} --> {nid(p)}")
        if "her LRU" in str(v[3]) or "her PC" in str(v[3]) or "her LRM" in str(v[3]):
            L.append(f'  {nid(k)} -.->|"tüm bileşenler"| sg_pc')
    return L


ANAHTAR_PC = [("RWR-GY", "PC-01"), ("RWR LRU", "PC-01"), ("RWR LRM", "PC-01"), ("MPM", "PC-03"), ("Exciter", "PC-02"),
              ("Jammer", "PC-02"), ("RF Anahtar", "PC-04"), ("PDU", "PC-07"), ("güç modülü", "PC-07"), ("TX anten", "PC-05/06"),
              ("dört TX", "PC-05/06"), ("iki TX", "PC-05/06")]


def pa_mimari(wb, sadece=None):
    pc = satirlar(wb, "PA_Bilesenler")
    L = ["flowchart TB"]
    for k, v in pc.items():
        if sadece and k not in sadece:
            continue
        sekil = ('(["', '"])') if "anten" in str(v[3]).lower() else ('["', '"]')
        lab = etiket(k, v[1], v[3], w=30)[2:-2]
        L.append(f"  {nid(k)}{sekil[0]}{lab}{sekil[1]}")
    dis, kenar = {}, {}
    for k, v in pc.items():
        if sadece and k not in sadece:
            continue
        for tok in ust_duzey_ayir(v[4]):
            hedef = re.findall(r"PC-\d{2}", tok)
            if not hedef:
                for kw, p in ANAHTAR_PC:
                    if kw.lower() in tok.lower():
                        hedef = ["PC-05", "PC-06"] if p == "PC-05/06" else [p]
                        break
            lab = temiz(parantez(tok), 30)
            if not hedef:
                if re.search(r"tüm (LRU|PC|LRM)", tok):
                    continue
                ad = temiz(re.sub(r"\s*\([^)]*\)", "", tok), 50)
                dn = "x_" + re.sub(r"[^A-Za-z0-9]", "_", ad)[:30]
                dis[dn] = ad
                hedef = [dn]
            for h in hedef:
                if h == k or (sadece and h.startswith("PC") and h not in sadece):
                    continue
                hn = h if h.startswith("x_") else nid(h)
                kenar.setdefault(tuple(sorted((nid(k), hn))), lab)
    for dn, ad in dis.items():
        L.append(f'  {dn}[/"{sar(ad, 26)}"/]')
    for (a, b), lab in kenar.items():
        L.append(f'  {a} ---|"{lab}"| {b}' if lab else f"  {a} --- {b}")
    L.append("  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3")
    if dis:
        L.append(f"  class {','.join(dis)} dis")
    return L


def mpm_baglam(wb):
    act = satirlar(wb, "MPM_Aktorler")
    L = ["flowchart LR", '  MPM(("<b>MPM</b><br/>PC-03"))']
    sol = list(act)[: (len(act) + 1) // 2]
    for k, v in act.items():
        L.append(f"  {nid(k)}{etiket(k, v[1], v[3], w=30)}")
        lab = temiz(v[2], 24)
        L.append(f'  {nid(k)} ---|"{lab}"| MPM' if k in sol else f'  MPM ---|"{lab}"| {nid(k)}')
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
                L.append(f"  note left of {hedef} : her aktif moddan, {temiz(sure, 30)}")
            continue
        for ok in ("↔", "→"):
            if ok in bas:
                a, b = bas.split(ok, 1)
                kaynaklar = [_durum(x) for x in a.split("/")]
                hb = _durum(b)
                for ka in kaynaklar:
                    if ka and hb:
                        lab = temiz(sure if sure not in ("—", "None") else "", 30)
                        L.append(f"  {ka} --> {hb}" + (f" : {lab}" if lab else ""))
                        if ok == "↔":
                            L.append(f"  {hb} --> {ka}")
                break
    return L


def mpm_la(wb):
    mlf, mlc = satirlar(wb, "MPM_LA_Fonksiyonlar"), satirlar(wb, "MPM_LA_Bilesenler")
    L, yer, ek = ["flowchart LR"], set(), []
    for k, v in mlc.items():
        L.append(f'  subgraph {nid(k)}_sg["{temiz(k)} {temiz(v[1])}"]')
        L.append("    direction TB")
        for f, fv in mlf.items():
            if re.search(rf"\b{k}\b", str(fv[4])):
                if f in yer:  # birden çok bileşene tahsisli fonksiyon: ilkinde çizilir, diğerine kesik bağ
                    ek.append(f"  {nid(f)} -.-> {nid(k)}_sg")
                else:
                    yer.add(f)
                    L.append(f"    {nid(f)}{etiket(f, fv[1], w=30)}")
        L.append("  end")
    return L + ek


def mpm_la_arayuz(wb):
    mlc, act, mli = satirlar(wb, "MPM_LA_Bilesenler"), satirlar(wb, "MPM_Aktorler"), satirlar(wb, "MPM_LA_Arayuzler")
    L = ["flowchart TB"]
    L += [f"  {nid(k)}{etiket(k, v[1])}" for k, v in mlc.items()]
    kul = set()
    for k, v in mli.items():
        for x in re.findall(r"(?:MLC|ACT)-\d{2}", f"{v[1]} {v[2]}"):
            kul.add(x)
    L += [f"  {nid(k)}[/{etiket(k, v[1])[1:-1]}/]" for k, v in act.items() if k in kul]
    for k, v in mli.items():
        kay = re.findall(r"(?:MLC|ACT)-\d{2}", str(v[1]))
        hed = re.findall(r"(?:MLC|ACT)-\d{2}", str(v[2]))
        lab = temiz(f"{k}: {v[3]}", 46)
        for a in kay:
            for b in hed:
                if a != b:
                    L.append(f'  {nid(a)} -->|"{lab}"| {nid(b)}')
    return L


def mpm_pa(wb):
    mlc, mpc = satirlar(wb, "MPM_LA_Bilesenler"), satirlar(wb, "MPM_PA_Bilesenler")
    L = ["flowchart LR", '  subgraph sg_mlc["MPM mantıksal bileşenleri"]', "    direction TB"]
    L += [f"    {nid(k)}{etiket(k, v[1])}" for k, v in mlc.items()]
    L += ["  end", '  subgraph sg_mpc["MPM fiziksel bileşenleri"]', "    direction TB"]
    L += [f"    {nid(k)}{etiket(k, v[1], v[3], w=30)}" for k, v in mpc.items()]
    L += ["  end"]
    for k, v in mlc.items():
        for p in dict.fromkeys(re.findall(r"MPC-\d{2}", str(v[3]))):
            L.append(f"  {nid(k)} --> {nid(p)}")
    return L


def mpm_pa_arayuz(wb):
    mpc = satirlar(wb, "MPM_PA_Bilesenler")
    L = ["flowchart TB"]
    L += [f"  {nid(k)}{etiket(k, v[1], w=26)}" for k, v in mpc.items()]
    dis, kenar = {}, {}
    for k, v in mpc.items():
        for tok in ust_duzey_ayir(v[5]):
            hedef = re.findall(r"MPC-\d{2}", tok)
            lab = temiz(parantez(tok), 28)
            if not hedef:
                if "tüm MPC" in tok or "tüm" in tok.lower():
                    continue
                ad = temiz(re.sub(r"\s*\([^)]*\)", "", tok), 40)
                dn = "x_" + re.sub(r"[^A-Za-z0-9]", "_", ad)[:30]
                dis[dn] = ad
                hedef = [dn]
            for h in hedef:
                if h == k:
                    continue
                hn = h if h.startswith("x_") else nid(h)
                kenar.setdefault(tuple(sorted((nid(k), hn))), lab)
    for dn, ad in dis.items():
        L.append(f'  {dn}[/"{sar(ad, 24)}"/]')
    for (a, b), lab in kenar.items():
        L.append(f'  {a} ---|"{lab}"| {b}' if lab else f"  {a} --- {b}")
    L.append("  classDef dis fill:#f4f4f4,stroke:#999,stroke-dasharray: 3 3")
    if dis:
        L.append(f"  class {','.join(dis)} dis")
    return L


def konfig_agaci(wb, ust_filtre=None, kok="MPM (PC-03)"):
    """Konfigürasyon ağacı: fiziksel bileşen → alt bileşen (ALT_Bilesenler)."""
    mpc, sc = satirlar(wb, "MPM_PA_Bilesenler"), satirlar(wb, "ALT_Bilesenler")
    gruplar = {}
    for k, v in sc.items():
        u = str(v[1]).strip()
        if ust_filtre and not ust_filtre(u):
            continue
        gruplar.setdefault(u, []).append((k, v))
    L = ["flowchart LR", f'  kok(["<b>{temiz(kok)}</b>"])']
    for u, items in gruplar.items():
        ad = mpc[u][1] if u in mpc else ("TX anten (her biri)" if u.startswith("PC-05") else u)
        L.append(f'  subgraph {nid(u)}_sg["{temiz(u)} {temiz(ad, 40)}"]')
        L.append("    direction TB")
        L += [f"    {nid(k)}{etiket(k, v[2], v[4], w=30, n=70)}" for k, v in items]
        L.append("  end")
        L.append(f"  kok --> {nid(u)}_sg")
    return L


def anten_konfig(wb, kod):
    pc, sc = satirlar(wb, "PA_Bilesenler"), satirlar(wb, "ALT_Bilesenler")
    parca = [(k, v) for k, v in sc.items() if str(v[1]).startswith("PC-05")]
    L = ["flowchart TB", f"  {nid('PC-04')}{etiket('PC-04', pc['PC-04'][1])}"]
    for p in ("PC-05", "PC-06"):
        L.append(f"  {nid(p)}{etiket(p, pc[p][1], w=34, n=120)}")
        L.append(f"  {nid('PC-04')} -->|RF| {nid(p)}")
    L.append(f'  subgraph sg_cfg["{temiz(kod)}: her TX antenin konfigürasyon parçaları"]')
    L.append("    direction TB")
    L += [f"    {nid(k)}{etiket(k, v[2], v[4], w=30, n=70)}" for k, v in parca]
    L.append("  end")
    L += [f"  {nid('PC-05')} --> sg_cfg", f"  {nid('PC-06')} --> sg_cfg"]
    if any("komut" in str(v[2]).lower() for _, v in parca):
        L.append(f"  {nid('PC-01')}{etiket('PC-01', pc['PC-01'][1])}")
        k = next(k for k, v in parca if "komut" in str(v[2]).lower())
        L.append(f'  {nid("PC-01")} -.->|"polarizasyon komutu"| {nid(k)}')
    return L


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


# ------------------------------------------------------------------ doküman
def uret(plat):
    P = PLATFORM[plat]
    kl = ROOT / P["klasor"]
    k0, f0 = P["taban"]
    wb0 = load_workbook(kl / f0)
    vw = [(k, f, load_workbook(kl / f)) for k, f in P["varyantlar"]]
    farklar = {k: fark(wb0, wb) for k, _, wb in vw}
    md = [f"# Arcadia modeli — {P['ad']}", "",
          f"Bu doküman `tools/model_cizim.py {plat}` ile çalışma kitaplarının model sayfalarından üretilir; elle "
          "düzenlenmez. Diyagramlar GitHub'da doğrudan görüntülenir (Mermaid).", "",
          f"**Yapı:** ortak model tabandan (`{f0}`) bir kez çizilir. Varyantlar (" + ", ".join(k for k, _ in P["varyantlar"])
          + ") için yalnız tabana göre değişen model elemanları gösterilir. MPM'in yapısı bütün varyantlarda aynıdır; yalnız "
          "değerleri değişir (bkz. varyant dosyası §6.1).", ""]
    # ortaklık matrisi
    md += ["## 0. Ortak ve varyanta özgü kısımlar", "", "| Model sayfası | " + " | ".join(k for k, _ in P["varyantlar"]) + " |",
           "|---|" + "---|" * len(vw)]
    for sh in MODEL:
        hucre = []
        for k, _, _ in vw:
            ids = sorted({x[1] for x in farklar[k] if x[0] == sh})
            hucre.append("ortak" if not ids else ", ".join(ids) if len(ids) <= 4 else f"{len(ids)} eleman")
        md.append(f"| {sh} | " + " | ".join(hucre) + " |")
    md += ["", "*'ortak': tabanla aynı. Değerler (güç, ısı, kütle) bu tabloda değil, varyant dosyasında (§6.1).*", ""]
    # ortak diyagramlar
    md += ["## 1. Operasyonel analiz (OA) — ortak", ""]
    md += blok("1.1 Operasyonel varlıklar ve kabiliyetler", oa_varlik(wb0))
    md += blok("1.2 Operasyonel faaliyetler (görev akışı)", oa_faaliyet(wb0))
    md += blok("1.3 Operasyonel modlar", oa_mod(wb0))
    md += ["## 2. Mantıksal mimari (LA) — EH sistemi", ""]
    md += blok("2.1 Mantıksal fonksiyonların mantıksal bileşenlere tahsisi", la_tahsis(wb0),
               "Varyantlarda fonksiyon tanımları (polarizasyon, pod) değişir; tahsis yapısı aynıdır (bkz. §6).")
    md += blok("2.2 Mantıksal bileşenlerin fiziksel bileşenlere tahsisi (LA → PA)", la_pa(wb0))
    md += ["## 3. Fiziksel mimari (PA) — EH sistemi, taban", ""]
    md += blok("3.1 Fiziksel bileşenler ve arayüzleri", pa_mimari(wb0),
               "Yuvarlak kutular anten, kesik çerçeveler platform tarafı (dış) arayüzlerdir.")
    md += ["## 4. MPM alt sistemi — ortak (bütün varyantlarda aynı yapı)", ""]
    md += blok("4.1 MPM bağlam diyagramı (aktörler)", mpm_baglam(wb0))
    md += blok("4.2 MPM durumları", mpm_mod(wb0))
    md += blok("4.3 MPM mantıksal fonksiyonları → mantıksal bileşenler", mpm_la(wb0))
    md += blok("4.4 MPM mantıksal arayüzleri", mpm_la_arayuz(wb0))
    md += blok("4.5 MPM mantıksal → fiziksel bileşenler (MLC → MPC)", mpm_pa(wb0))
    md += blok("4.6 MPM fiziksel bileşen arayüzleri", mpm_pa_arayuz(wb0))
    md += ["## 5. Konfigürasyon ağacı — MPM (ortak)", ""]
    md += blok("5.1 MPM fiziksel bileşenleri → alt bileşenler (konfigürasyon parçaları)",
               konfig_agaci(wb0, lambda u: u.startswith("MPC")))
    # varyantlar: her grup ayrı dosya (GitHub tek sayfada sınırlı sayıda/boyutta Mermaid çiziyor)
    linkler = ", ".join(f"[{ad}]({ad})" for ad, _, _ in P["gruplar"])
    ortak = md + ["---", "", f"Varyant farkları: {linkler}", ""]
    dosyalar = [(P["cikti"], ortak)]
    vd = {k: (f, wb) for k, f, wb in vw}
    for ad, baslik, kodlar in P["gruplar"]:
        g = [f"# Arcadia modeli — {P['ad']}: {baslik}", "",
             f"Ortak model (OA, LA, PA, MPM, konfigürasyon ağacı) ve ortaklık matrisi: [{P['cikti']}]({P['cikti']}). Bu dosya "
             f"yalnız tabana (`{f0}`) göre değişenleri gösterir; `tools/model_cizim.py {plat}` ile üretilir.", "",
             "## 6. Varyant farkları", "", "### 6.1 Değerler (yapı aynı, değerler varyanta göre)", "",
             "| Gereksinim | " + " | ".join([k0] + kodlar) + " |", "|---|" + "---|" * (len(kodlar) + 1)]
        for e, rid in ESIK:
            g.append(f"| {e} ({rid}) | " + " | ".join(tab(gereksinim(w, rid)) for w in [wb0] + [vd[k][1] for k in kodlar]) + " |")
        g.append("")
        for i, k in enumerate(kodlar, 2):
            f, wb = vd[k]
            fk = farklar[k]
            g += [f"### 6.{i} {k} — `{f}`", "", f"*{tab(wb['Varyant']['A1'].value)}*", ""]
            pa_deg = sorted({x[1] for x in fk if x[0] == "PA_Bilesenler"})
            j = 1
            if set(pa_deg) <= {"PC-05", "PC-06"}:
                g += blok(f"6.{i}.{j} TX anten konfigürasyonu ({k})", anten_konfig(wb, k),
                          "Yalnız TX anten bileşeni ve konfigürasyon parçaları tabandan farklı; geri kalan PA ortak modeldeki gibi.")
            else:
                g += blok(f"6.{i}.{j} Fiziksel mimari ({k})", pa_mimari(wb),
                          "Mimari tabandan farklı; bütün fiziksel bileşenler yeniden çizildi.")
                j += 1
                if any(x[0] == "LA_Bilesenler" for x in fk):
                    g += blok(f"6.{i}.{j} LA → PA tahsisi ({k})", la_pa(wb))
                    j += 1
                g += blok(f"6.{i}.{j} TX anten konfigürasyonu ({k})", anten_konfig(wb, k))
            j += 1
            if any(x[0] == "MPM_PA_Bilesenler" or (x[0] == "ALT_Bilesenler" and not x[1].startswith("SC-ANT")) for x in fk):
                g += blok(f"6.{i}.{j} MPM fiziksel bileşen arayüzleri ({k})", mpm_pa_arayuz(wb),
                          "MPM fiziksel yapısı tabandan farklı (yükselteç sınıfı / güç girişi).")
                j += 1
                g += blok(f"6.{i}.{j} MPM konfigürasyon ağacı ({k})", konfig_agaci(wb, lambda u: u.startswith("MPC")))
            g += [f"#### 6.{i}.x Model fark tablosu ({k} − {k0})", "", "| Sayfa | Eleman | Alan | Taban | Varyant |",
                  "|---|---|---|---|---|"]
            for sh, eid, alan, x0, x1 in fk:
                g.append(f"| {sh} | {eid} | {tab(alan)} | {tab(x0, 110)} | {tab(x1, 110)} |")
            g.append("")
        dosyalar.append((ad, g))
    for ad, icerik in dosyalar:
        out = kl / ad
        out.write_text("\n".join(icerik), encoding="utf-8")
        n = sum(1 for x in icerik if x == "```mermaid")
        print(f"{plat}: {out.relative_to(ROOT)} | {n} diyagram")
    print("farklar: " + ", ".join(f"{k} {len(v)}" for k, v in farklar.items()))
    return out


if __name__ == "__main__":
    for p in (sys.argv[1:] or ["IHA", "Ucak"]):
        uret(p)
