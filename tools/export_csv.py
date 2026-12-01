"""Taban (Tasarimlar/IHA/V0_Taban_IHA.xlsx) içindeki metin tabanlı sayfaları CSV'ye aktarır (git diff için).

Kullanım (depo kökünde):  python tools/export_csv.py
                          python tools/export_csv.py Tasarimlar/IHA/V1_QuadRidge_EgikTekPort.xlsx Tasarimlar/IHA/csv_V1
Her commit'ten önce çalıştırılır; csv_V0/ klasörü çalışma kitabıyla birlikte commit'lenir.
Formül hücreleri dışa aktarılmaz; formül metni yazılır (değerler Excel'de hesaplanır).
"""
import csv
import sys
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "Tasarimlar" / "IHA" / "V0_Taban_IHA.xlsx"
OUT = ROOT / "Tasarimlar" / "IHA" / "csv_V0"
SHEETS = ["Gereksinimler", "Acik_Kararlar", "OA_Varliklar", "OA_Kabiliyetler", "OA_Faaliyetler",
          "OA_Senaryolar", "OA_Modlar", "SA_Aktorler", "SA_Fonksiyonlar", "LA_Fonksiyonlar", "LA_Bilesenler", "PA_Bilesenler",
          "PA_Arayuzler",
          "MPM_Aktorler", "MPM_Fonksiyonlar", "MPM_Modlar", "MPM_LA_Fonksiyonlar", "MPM_LA_Bilesenler",
          "MPM_LA_Arayuzler", "MPM_PA_Bilesenler", "MPM_PA_Arayuzler", "ALT_Bilesenler", "ALT_Arayuzler", "Varyant"]


def main():
    xlsx = Path(sys.argv[1]) if len(sys.argv) > 1 else XLSX
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else OUT
    wb = load_workbook(xlsx)
    out.mkdir(parents=True, exist_ok=True)
    for name in SHEETS:
        if name not in wb.sheetnames:
            print(f"atlandı (yok): {name}")
            continue
        ws = wb[name]
        rows = []
        for row in ws.iter_rows(values_only=True):
            vals = ["" if v is None else str(v).replace("\r\n", "\n") for v in row]
            while vals and vals[-1] == "":
                vals.pop()
            if any(vals):
                rows.append(vals)
        with open(out / f"{name}.csv", "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(rows)
        print(f"{name}: {len(rows)} satır")


if __name__ == "__main__":
    sys.exit(main())
