# ============================================================
# STEP 5 - EXPORT EXCEL
# ============================================================
import pandas as pd
import os
from openpyxl import load_workbook
from openpyxl.styles import (Font, PatternFill, Alignment)
from openpyxl.utils import (get_column_letter)

FILE_SENTIMENT = r"G:\DataAnalysis\X_vs_Threads\data\clean\data_review_x_threads_clean.csv"
OUTPUT_DIR = r"G:\DataAnalysis\X_vs_Threads\output"
FILE_EXCEL = os.path.join(OUTPUT_DIR, "hasil_analisis_x_vs_threads.xlsx")

# ============================================================
# STYLE HEADER
# ============================================================
def style_header(ws, warna_hex = "1DA1F2"):
    fill = PatternFill("solid", fgColor=warna_hex)
    font = Font(bold=True, color="FFFFFF")

    for cell in ws[1]:
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(horizontal="center")
    print()

# ============================================================
# AUTO WIDTH
# ============================================================
def auto_width(ws):
    for col in ws.columns:
        max_len = max((len(str(cell.value or "")) for cell in col), default=10)
        ws.column_dimensions[get_column_letter(col[0].column)].width = min(max_len +3, 50)
    print()

# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    print("=" * 55)
    print("STEP 5 - EXPORT EXCEL")
    print("=" * 55)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df = pd.read_csv(FILE_SENTIMENT, encoding="utf-8-sig")

    print(f"\nFile Dibaca : {FILE_SENTIMENT}")
    with pd.ExcelWriter(FILE_EXCEL, engine= "openpyxl") as writer :
        # SHEET 1 - RINGKASAN
        ringkasan = []
        for platform in df["platform"].unique():
            sub = df[df["platform"] == platform]
            ringkasan.append({"Platform": platform,
                              "Total Review" : len(sub),
                              "Rating Rata2" : round(sub["bintang"].mean(),2),
                              "Bintang 1": (sub["bintang"] == 1).sum(),
                              "Bintang 2": (sub["bintang"] == 2).sum(),
                              "Bintang 3": (sub["bintang"] == 3).sum(),
                              "Bintang 4": (sub["bintang"] == 4).sum(),
                              "Bintang 5" : (sub["bintang"] == 5).sum()
                              })

        df_ringkasan = pd.DataFrame(ringkasan)
        df_ringkasan.to_excel(writer, sheet_name="Ringkasan", index=False)

        # SHEET 2 - DATA LENGKAP
        df.to_excel(writer, sheet_name="Data Lengkap", index= False)

        # SHEET 3 - SENTIMEN PLATFORM
        rows = []

        for platform in df["platform"].unique():
            sub = df[df["platform"]== platform]
            total = len(sub)

            for sentimen in ["positif", "netral", "negatif"]:
                jumlah = (sub["sentimen"] == sentimen).sum()
                rows.append({"Platform" : platform,
                             "Sentimen" : sentimen,
                             "JUmlah" : jumlah,
                             "Persentase" : round(jumlah / total * 100, 2)
                             })

        df_sentimen = pd.DataFrame(rows)
        df_sentimen.to_excel(writer, sheet_name="Sentimen Platform", index =False)

    # ============================================================
    # STYLING EXCEL
    # ============================================================
    wb = load_workbook(FILE_EXCEL)
    color_sheet = {"Ringkasan" : "1DA1F2",
                  "Data Lengkap" : "4A4A4A",
                  "Sentimen Platform" : "4CAF50"}

    for sheet, color in (color_sheet.items()):
        ws = wb[sheet]
        style_header(ws, color)
        auto_width(ws)
    wb.save(FILE_EXCEL)

    # ============================================================
    # SELESAI
    # ============================================================
    print("\n" + "=" * 55)
    print("EXPORT EXCEL")
    print("=" * 55)

    print(f"\nFile Excel : {FILE_EXCEL}")
    print("\nSheet :")
    print("- Ringkasan")
    print("- Data Lengkap")
    print("- Sentimen Platform")

    print("\nSTEP 5 SELESAI")
