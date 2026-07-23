# 📦 Corporate Supply Chain & Retail Master Data Analytics Dashboard

Sebuah pipa data (*data pipeline*) ujung-ke-ujung (*end-to-end*) dan *dashboard business intelligence* interaktif yang dirancang untuk mensimulasikan otomatisasi **Master Data Operations** serta sistem kendali logistik dalam lingkungan ritel korporat. Aplikasi ini bertindak sebagai penyaring data operasional (*data gatekeeper*), memastikan penjaminan kualitas data (*data quality assurance/QA*) yang ketat sebelum menyajikan metrik komersial dan inventaris gudang.

🚀 **Aplikasi Web Live:** [https://retail-supply-chain-dashboard-riyadhi.streamlit.app/]

---

## 🛠️ Modul Arsitektur Utama

### 1. 🛡️ Data Quality Gatekeeper (Master Data Cleansing)
Bertindak sebagai mesin penyerapan data (*data ingestion*) otomatis menggunakan **Pandas** untuk menegakkan batasan integritas data pada dataset mentah yang belum divalidasi.
*   **Logika De-duplikasi:** Mendeteksi dan menghapus log transaksi yang redundan serta entri `Product_ID` yang tumpang tindih secara otomatis.
*   **Imputasi Nilai Kosong (Missing Value):** Mengisi nilai *null* secara dinamis (misalnya, mengklasifikasikan entri yang hilang sebagai `"Uncategorized"` atau `"Unknown Product"`) untuk menghilangkan kesalahan proses pada tahap berikutnya (*downstream errors*).
*   **Standardisasi Tipe Data:** Membersihkan akhiran teks kotor (seperti `"pcs"`) dari string mentah dan mengonversi data menjadi tipe data numerik kaku yang diperlukan untuk perkiraan matematis yang akurat.

### 2. 📈 Analisis Distribusi Penjualan & Komersial (Simulasi Modul SD & FI/CO)
Memproses dataset yang telah diverifikasi untuk mengevaluasi arus pendapatan ritel korporat dan jejak pasokan regional.
*   Menghasilkan KPI eksekutif dinamis yang mengukur margin pendapatan agregat dan volume penjualan inventaris.
*   Memvisualisasikan alokasi pendapatan di berbagai dimensi produk dan pembagian wilayah geografis (`Store_Region`) menggunakan mesin interaktif **Plotly**.

### 3. 📦 Manajemen Material & Optimasi Inventaris (Simulasi Modul MM & Analisis ABC)
Menggunakan pemodelan logistik standar untuk mengklasifikasikan item stok secara matematis berdasarkan kontribusi finansial internal.
*   **Mesin Analisis ABC:** Membagi portofolio inventaris menjadi kelas strategis (Kelas A: Nilai Tinggi/70% Pendapatan, Kelas B: Nilai Menengah/20% Pendapatan, Kelas C: Nilai Rendah/10% Pendapatan).
*   **Sistem Peringatan Dini Penipisan Stok:** Memicu peringatan visual pada antarmuka pengguna (*UI alerts*) secara langsung dan kondisional kapan pun aset gudang berprioritas tinggi (Kelas A) turun di bawah ambang batas aman operasional (< 20 unit).

---

## 💻 Tech Stack & Dependensi

*   **Bahasa Pemrograman Utama:** Python
*   **Manipulasi Data & Pipa Data:** Pandas, NumPy
*   **Framework Web Interaktif:** Streamlit (Sidebar & Komponen UI Kustom HTML/CSS)
*   **Mesin Visualisasi Data:** Plotly Express

---

## ⚙️ Cara Menjalankan Secara Lokal

1. Klon repositori ini ke komputer lokal Anda:
   ```bash
   git clone [https://github.com/Riyadhi12/retail-supply-chain-dashboard.git](https://github.com/Riyadhi12/retail-supply-chain-dashboard.git)
   cd retail-supply-chain-dashboard
   ```
2. Instal dependensi yang diperlukan:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan skrip pembuatan data tiruan kustom untuk mendapatkan dataset yang belum diverifikasi:
   ```bash
   python generate_data.py
   ```
4. Jalankan aplikasi Streamlit:
   ```bash
   streamlit run app.py
   ```
5. Unggah file raw_retail_data.csv yang telah dihasilkan melalui panel kontrol samping dashboard untuk mencoba pipa pemrosesan data otomatis.
