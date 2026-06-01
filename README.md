 # 📊 X vs Threads: Sentiment Analysis

Analisis sentimen dan kepuasan pengguna aplikasi **X (Twitter)** dan **Threads** berdasarkan review Google Play Store.

---
## 🎯 Tujuan

Membandingkan tingkat kepuasan pengguna kedua platform melalui:

- Rating bintang
- Analisis sentimen review
- Visualisasi data
---

## 🛠️ Teknologi yang Digunakan
- Google Play Scraper
- Pandas
- VADER Sentiment
- Matplotlib
- OpenPyXL
- Excel Dashboard
---

## ▶️ Cara Menjalankan

   ```bash
python ambil_data.py
python clean_data.py
python sentimen.py
python eda.py
python export_excel.py
   ```
---

## 💻 Contoh Hasil

Ini adaah hasil setelah dijalankan di terminal:

![Hasil Gudang](dashboard.png)

---

## 🔄 Workflow

1. **Data Collection**  
   Mengambil 2.000 review terbaru dari masing-masing aplikasi.

2. **Data Cleaning**  
   Menghapus duplikat, review kosong, dan membersihkan teks.

3. **Sentiment Analysis**  
   Mengklasifikasikan review menjadi:
   - Positif
   - Netral
   - Negatif

4. **EDA & Visualization**
   - Distribusi Rating
   - Perbandingan Sentimen

5. **Dashboard Excel**
   - Total Review
   - Rating Rata-rata
   - Distribusi Rating
   - Sentiment Comparison
---

## 📈 Hasil Utama

- Threads memiliki rating rata-rata lebih tinggi dibanding X.
- X memiliki proporsi review negatif yang lebih besar.
- Review bintang 1 pada X lebih dominan.
- Secara keseluruhan Threads menunjukkan tingkat kepuasan pengguna yang lebih baik.
---

## ⚠️ Keterbatasan

- Data hanya mencakup **4.000 review** (2.000 review per aplikasi).
- Periode data terbatas pada review yang tersedia saat scraping.
- VADER dirancang untuk **Bahasa Inggris**, sehingga akurasi sentimen pada review Bahasa Indonesia belum optimal.
- Masih terdapat review yang hanya berisi rating bintang tanpa komentar.

---

## 🚀 Rencana Pengembangan
Pengembangan yang dapat dilakukan pada penelitian berikutnya:

- Mengumpulkan jumlah review yang lebih besar.
- Mengambil data dalam periode waktu yang lebih panjang.
- Menggunakan model NLP Bahasa Indonesia seperti IndoBERT.
- Menambahkan Word Cloud dan Topic Modeling.
- Membuat dashboard interaktif menggunakan Tableau atau Power BI.
- Membandingkan hasil sentimen dengan rating bintang pengguna.
---

## 🤝 Kontribusi

Kontribusi terbuka! Silakan fork repository ini dan kembangkan sesuai kebutuhan.

---

## 👨‍💻 Author

Created by **Country Ina** - 
Data Analytics Portfolio
---
