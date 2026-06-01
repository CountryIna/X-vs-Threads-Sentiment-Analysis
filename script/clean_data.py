# ============================================================
# STEP 2 — Cleaning Data
# ============================================================
import glob
import pandas as pd
import os

# LOAD FILE
files = glob.glob("data_review_x_threads_*.csv")
#Cek File
if not files:
    raise FileNotFoundError(
        "TIDAK DITEMUKAN FILE data_review_x_threads_*.csv"
    )
FILE_RAW = max(files, key=os.path.getctime)
print("Menggunakan file :", FILE_RAW)
FILE_CLEAN = "../data/clean/data_review_x_threads_clean.csv"

def clean(df):
    awal = len(df)

    #Hapus Duplikat
    df = df.drop_duplicates(subset=["platform", "nama_user", "review"])

    #Hapus Review Kosong
    df = df.dropna(subset=["review"])
    df = df[df["review"].str.strip() != ""]

    #Bersihkan Teks Review
    df["review"] = df["review"].str.replace(r"[^\w\s.,!?]"," ", regex=True)
    df["review"] = (df["review"].str.replace(r"\s+", " ", regex=True).str.strip())

    #Format Tanggal
    df["tanggal"] = pd.to_datetime(df["tanggal"], errors="coerce")

    #Hapus tanggal yg gagal diproses
    df = df.dropna(subset=["tanggal"])

    #Tambah kolom bulan
    df["bulan"] = df["tanggal"].dt.to_period("M").astype(str)

    print(f"Sebelum : {awal} baris")
    print(f"Sesudah : {len(df)} baris")
    print(f"Dibuang : {awal - len(df)} baris")

    return df

if __name__ == "__main__":
    print("=" * 50)
    print("STEP 2 - CLEANING DATA")
    print("=" * 50)

    #Baca Data Mentah
    df = pd.read_csv(FILE_RAW, encoding="utf-8-sig")
    print(f"\nFile dibaca : {FILE_RAW}")
    print(f"Total Data : {len(df)} review")
    hasil = []

    #Cleaning per Platfrom
    for platform in df["platform"].unique():
        print(f"\nPlatform : {platform}")
        subset = df[df["platform"] == platform].copy()
        subset = clean(subset)
        hasil.append(subset)

    #Gabungkan Kembali
    df_clean = pd.concat(hasil, ignore_index=True)
    df_clean.to_csv(FILE_CLEAN, index=False, encoding="utf-8-sig")

    print("\n" + "=" * 55)
    print("RINGKASAN")
    print("=" * 55)

    print(f"Total clean data : {len(df_clean)}")

    for platform in df_clean["platform"].unique():
        subset = df_clean[df_clean["platform"] == platform]
        print(f"{platform:<10} : {len(subset):,} review")

    print(f"\nFile Dsimpan : {FILE_CLEAN}")
    print(f"\nSTEP 2 SELESAI")