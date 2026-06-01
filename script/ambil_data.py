# ============================================================
# STEP 1 — Ambil Data Review X & Threads dari Google Play
# ============================================================
from google_play_scraper import reviews, Sort
import pandas as pd
from datetime import datetime

APPS ={"X" : "com.twitter.android",
       "Threads" : "com.instagram.barcelona"}

jml_review = 2000
bahasa = "id"
negara = "id"

# AMBIL REVIEW
def ambil_review(nama_app, app_id, jml, bahasa, negara):
    print(f"\n Mengambil Review '{nama_app}'...")
    print(f"App ID : {app_id}")
    print(f"Jumlah : {jml} review")
    print(f"Bahasa : {bahasa} | Negara : {negara}")

    hasil, _ = reviews(app_id,
                       lang=bahasa,
                       country=negara,
                       sort=Sort.NEWEST, #review terbaru
                       count=jml,
                       filter_score_with=None) #semua bintang (1-5)

    df = pd.DataFrame(hasil)
    df = df[["userName", "score", "content", "thumbsUpCount", "at", "replyContent", "repliedAt"]]
    df = df.rename(columns={"userName": "nama_user", "content" : "review", "score" : "bintang", "at" : "tanggal"})
    df.insert(0, "platform", nama_app)
    print(f"Berhasil : {len(df)} review diambil")
    return df

# AMBIL DATA KEDUA PLATFORM
print("=" * 55)
print("STEP 1 - REVIEW GOOGLE PLAY")
print("=" * 50)

all_df = []
for nama, app_id in APPS.items():
    df = ambil_review(nama, app_id, jml_review, bahasa, negara)
    all_df.append(df)
    df_gabung = pd.concat(all_df, ignore_index=True)

# RINGKASAN DATA
print("\n" + "=" * 55)
print("RINGKASAN DATA")
print("=" * 55)

for platfrom in df_gabung["platform"].unique():
    subset = df_gabung[df_gabung["platform"] == platfrom]
    print(f"\n {platfrom}")
    print(f"Total Review : {len(subset)}")
    print(f"Rata2 Rating : {subset['bintang'].mean():.2f} bintang")
    print(f"Bintang 5    : {(subset['bintang']==5).sum()} ({(subset['bintang'] == 5).mean()*100:.1f}%)")
    print(f"Bintang 1    : {(subset['bintang'] == 1).sum()} ({(subset['bintang'] == 1).mean()*100:.1f}%)")
    print(f"Review Baru  : {subset['tanggal'].max()}")
    print(f"Review Lama  : {subset['tanggal'].min()}")

print(f"\n TOTAL REVIEW : {len(df_gabung)}")
print(f"Kolom Tersedia  : {list(df_gabung.columns)}")

# SIMPAN CSV
timestamp = datetime.now().strftime("%Y%m%d_%H%M")
nama_file = f"data_review_x_threads_{timestamp}.csv"
df_gabung.to_csv(nama_file, index=False, encoding="utf-8-sig")

print(f"\n File Disimpan : {nama_file}")

# PREVIEW DATA
print("\n PREVIEW DATA")
print(df_gabung.head(5).to_string())