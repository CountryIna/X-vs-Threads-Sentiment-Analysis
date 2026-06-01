# ============================================================
# STEP 3 — ANALISIS SENTIMEN (POSITIF/NETRAL/NEGATIF)
# ============================================================
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

FILE_CLEAN = r"G:\DataAnalysis\X_vs_Threads\data\clean\data_review_x_threads_clean.csv"

def label_sentimen(review, skor):
    review = str(review).lower()
    kata_negatif = ["jelek", "buruk", "parah", "lemot", "error", "gagal", "sampah", "bug", "crash",
        "lag", "login", "kecewa", "benci", "payah", "rusak", "iklan", "hilang", "banned", "blokir",
        "verifikasi", "masalah", "gangguan", "bermasalah", "lambat", "ribet", "hapus", "uninstall",
        "force close", "tidak bisa", "ga bisa", "nggak bisa", "ajg"
    ]

    if any(kata in review for kata in kata_negatif):
        return "negatif"

    if skor >= 0.05:
        return "positif"
    elif skor <= -0.05:
        return "negatif"
    else:
        return "netral"

if __name__ == "__main__":
    print("=" * 55)
    print("STEP 3 - ANALISIS SENTIMEN")
    print("=" * 55)

    #Baca Data Hasil Cleaning
    df = pd.read_csv(FILE_CLEAN, encoding="utf-8-sig")
    print(f"\n File Dibaca : {FILE_CLEAN}")
    print(f"Total Data : {len(df)} review")

    #Inisialisasi VADER
    analyzer = SentimentIntensityAnalyzer()
    print("\nMemproses Sentimen...")

    #Hitung Skor
    df["skor_sentimen"] = df["review"].apply(lambda x:analyzer.polarity_scores(str(x))["compound"])

    #Label Sentimen
    df["sentimen"] = df.apply(lambda row: label_sentimen(row["review"], row["skor_sentimen"]), axis=1)

    # ============================================================
    # RINGKASAN
    # ============================================================
    print("\n" + "=" * 55)
    print("RINGKASAN SENTIMEN")
    print("=" * 55)

    for platform in df["platform"].unique():
        sub = df[df["platform"]==platform]
        total = len(sub)

        print(f"\n{platform}")
        print(f"Total Review : {total}")

        for label in [ "positif", "netral", "negatif"]:
            jumlah = (sub["sentimen"] == label).sum()
            persen = (jumlah/total * 100)

            print(f"{label.capitalize():<10} : {jumlah:>5} ({persen:.1f}%)")

        print(f"Rating Rata-Rata : {sub['bintang'].mean():.2f}")

    # ============================================================
    # SIMPAN HASIL
    # ============================================================
    df.to_csv(FILE_CLEAN, index=False, encoding="utf-8-sig")
    print("\n" + "=" * 55)
    print("KOLOM BARU")
    print("=" * 55)

    print("skor_sentimen")
    print("sentimen")

    print(f"\nFile Diperbarui : {FILE_CLEAN}")
    print("\nSTEP 3 SELESAI")