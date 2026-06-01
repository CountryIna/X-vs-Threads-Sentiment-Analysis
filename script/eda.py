# ============================================================
# STEP 4 — EDA & VISUALISASI
# ============================================================
import pandas as pd
import matplotlib
from numpy.ma.core import append

from X_vs_Threads.script.ambil_data import app_id

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from collections import Counter
import re
import os

FILE_SENTIMENT = r"G:\DataAnalysis\X_vs_Threads\data\clean\data_review_x_threads_clean.csv"
OUTPUT_DIR = r"G:\DataAnalysis\X_vs_Threads\output"

COLOR_PLATFORM = {"X" : "#1DA1F2", "Threads" : "#000000"}
COLOR_SENTIMEN = {"positif" : "#4CAF50", "netral" : "#FFC107", "negatif" : "#F44336"}

def kata_terbanyak(df,platform, sentimen, n=10):
    teks = " ".join(df[(df["platform"] == platform) & (df["sentimen"] == sentimen)
                    ]["review"].astype(str))

    kata = re.findall(r"\n[a-z]{4,}\b", teks.lower())
    stopwords = { "yang", "dengan", "untuk", "dari","dalam", "adalah", "pada",
        "lebih", "sudah", "bisa", "juga", "saja", "akan","aplikasi", "karena",
        "sangat", "agar", "tetapi", "seperti", "masih", "semoga", "terus"}

    kata = [k for k in kata if k not in stopwords]
    return Counter(kata).most_common(n)

if __name__ == "__main__":
    print("=" * 55)
    print("STEP 4 - EDA & VISUALISASI")
    print("=" * 55)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df = pd.read_csv(FILE_SENTIMENT, encoding="utf-8-sig")

    print(f"\nFile Dibaca : {FILE_SENTIMENT}")
    print(f"Total Data : {len(df)} review")
    platforms = df["platform"].unique()

    # ========================================================
    # RINGKASAN
    # ========================================================
    print("\n" + "=" * 55)
    print("RINGKASAN DATA")
    print("=" * 55)

    for platform in platforms:
        sub = df[df["platform"] == platform]
        print(f"\n{platform}")
        print(f"Total Data : {len((sub))}")
        print(f"Rating Rata-Rata : {sub['bintang'].mean():.2f}")

        for s in ["positif", "netral", "negatif"]:
            jumlah = (sub["sentimen"] == s).sum()
            print(f"{s.capitalize():<10} : {jumlah}")

    print("\nMembuat Visualisasi ...")

    # ========================================================
    # CHART 1 - DISTRIBUSI RATING
    # ========================================================
    fig, axes = plt.subplots(1, len(platforms), figsize=(12,5))
    if len(platforms) == 1:
        axes = [axes]

    for i, platform in enumerate(platforms):
        sub = df[df["platform"] == platform]
        rating = (sub["bintang"].value_counts().sort_index())

        axes[i].bar(rating.index, rating.values, color=COLOR_PLATFORM.get(platform, "gray"))
        axes[i].set_title(f"{platform}\n"
                          f"Rata-Rata"
                          f"{sub['bintang'].mean():.2f}")
        axes[i].set_ylabel("Jumlah Review")
        axes[i].set_xticks([1, 2, 3, 4, 5])

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "chart1_distribusi_rating.png"), dpi=300)
    plt.close()

    print("\nchart1_distribusi_rating.png")

    # ========================================================
    # CHART 2 - PERBANDINGAN SENTIMEN
    # ========================================================
    fig, ax = plt.subplots(figsize=(8,5))
    sentimen_list = ["positif", "netral", "negatif"]
    x = range(len(platforms))
    width = 0.25

    for j, sentimen in enumerate(sentimen_list):
        nilai = []

        for p in platforms:
            sub = df[df["platform"] == p]
            nilai.append((sub["sentimen"] == sentimen).mean() * 100)

        ax.bar([i + j * width for i in x], nilai, width,
               label = sentimen.capitalize(),
               color = COLOR_SENTIMEN[sentimen]
               )

    ax.set_xticks([i + width for i in x])
    ax.set_xticklabels(platforms)
    ax.set_ylabel("Persentase (%)")
    ax.set_title("Perbandingan Sentimen")
    ax.legend()

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "chart2_sentimen.png"), dpi=300)
    plt.close()

    print("chart2_sentimen.png")

    print("\n" + "=" * 55)
    print("SEMUA CHART BERHASIL DI SIMPAN")
    print("=" * 55)

    print(f"Folder Output : {OUTPUT_DIR}")
    print("\nSTEP 4 SELESAI")