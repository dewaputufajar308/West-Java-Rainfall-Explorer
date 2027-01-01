

# 🌧️ West Java Rainfall Explorer

**Dashboard Interaktif Analisis Curah Hujan Wilayah Jawa Barat (2021–2025)**

Aplikasi ini merupakan dashboard interaktif berbasis web yang dikembangkan untuk mengeksplorasi karakteristik dan pola curah hujan historis pada kabupaten/kota di Provinsi Jawa Barat selama periode 2021–2025.

**Akses Aplikasi:**  
https://west-java-rainfall-explorer-aine5motbmhy7qgkrjruxu.streamlit.app/

**Repositori GitHub:**  
https://github.com/dewaputufajar308/West-Java-Rainfall-Explorer

## 1. Deskripsi Proyek

West Java Rainfall Explorer merupakan aplikasi visualisasi data interaktif yang bertujuan membantu pengguna memahami persebaran dan karakteristik curah hujan di wilayah Jawa Barat.

Aplikasi ini menyediakan berbagai visualisasi dan analisis statistik untuk mengeksplorasi perbedaan curah hujan antarwilayah, pola curah hujan bulanan, hubungan antara elevasi stasiun pengamatan dan curah hujan, serta catatan curah hujan pada masing-masing stasiun.

Dashboard ini dikembangkan untuk mendukung eksplorasi data lingkungan dan memberikan informasi historis curah hujan secara lebih mudah melalui visualisasi interaktif.

## 2. Fitur Aplikasi

Aplikasi terdiri atas lima halaman utama:

### 2.1. Ringkasan

Menyajikan gambaran umum dataset curah hujan Jawa Barat, meliputi:
- Jumlah stasiun pengamatan yang digunakan.
- Jumlah kabupaten/kota yang tercakup dalam analisis.
- Jumlah observasi curah hujan yang valid.
- Persentase kelengkapan data.
- Peta persebaran rata-rata curah hujan per kabupaten/kota.
- Peringkat wilayah berdasarkan rata-rata curah hujan.
- Insight analisis untuk membantu memahami hasil visualisasi.

### 2.2. Perbandingan Wilayah

Memungkinkan pengguna membandingkan rata-rata curah hujan antara dua kabupaten/kota berdasarkan rentang tahun yang dipilih.

Fitur yang tersedia:
- Pemilihan dua kabupaten/kota.
- Pemilihan rentang tahun pengamatan.
- Perbandingan rata-rata curah hujan.
- Perhitungan selisih rata-rata curah hujan.
- Grafik perbandingan dan insight analisis.

### 2.3. Tren Curah Hujan

Menyajikan pola perubahan curah hujan bulanan pada kabupaten/kota yang dipilih.

Fitur yang tersedia:
- Pemilihan kabupaten/kota.
- Pemilihan rentang tahun.
- Visualisasi tren curah hujan bulanan.
- Identifikasi bulan dengan curah hujan relatif tertinggi dan terendah.
- Ringkasan statistik pendukung.

### 2.4. Hubungan Elevasi

Mengeksplorasi hubungan antara ketinggian stasiun pengamatan dan rata-rata curah hujan.

Analisis yang disediakan meliputi:
- Pengelompokan stasiun berdasarkan elevasi.
- Perbandingan rata-rata curah hujan antar kelompok elevasi.
- Analisis korelasi menggunakan metode Spearman.
- Insight mengenai hubungan elevasi dan curah hujan.

Hasil analisis bersifat eksploratif dan tidak dapat digunakan untuk menyimpulkan hubungan sebab-akibat.

### 2.5. Detail Stasiun

Menyajikan informasi curah hujan historis pada stasiun pengamatan tertentu.

Pengguna dapat memilih:
- Kabupaten/kota.
- Stasiun pengamatan.
- Tahun pengamatan.
- Bulan pengamatan.

Halaman ini menampilkan nilai curah hujan pada periode yang dipilih, riwayat curah hujan stasiun, serta ringkasan statistik pendukung.

## 3. Dataset

### 3.1. Sumber Data

Data curah hujan yang digunakan diperoleh dari **Southeast Asian Climate Assessment & Dataset (SACA&D)** melalui data indeks curah hujan bulanan (`indexRR`).

Periode data yang dianalisis adalah:

**Januari 2021 – Desember 2025**

### 3.2. Ringkasan Dataset

| Keterangan | Jumlah |
|---|---:|
| Cakupan wilayah | Jawa Barat, Indonesia |
| Periode pengamatan | 2021–2025 |
| Stasiun pengamatan terpilih | 445 |
| Kabupaten/kota yang tercakup | 26 |
| Total catatan stasiun-bulan | 26.700 |
| Observasi curah hujan valid | 24.296 |
| Observasi curah hujan kosong | 2.404 |
| Kelengkapan data | 91,0% |

### 3.3. Berkas Dataset

Berkas data yang digunakan dalam proyek ini meliputi:

| Nama Berkas | Keterangan |
|---|---|
| `west_java_rainfall_corrected_2021_2025.csv` | Dataset curah hujan bulanan yang telah dikoreksi dan disiapkan untuk analisis. |
| `west_java_station_completeness_2021_2025.csv` | Informasi kelengkapan data setiap stasiun pengamatan. |
| `west_java_station_metadata.csv` | Metadata stasiun pengamatan. |
| `west_java_boundary.geojson` | Data batas administratif wilayah Jawa Barat. |

### 3.4. Proses Persiapan Data

Tahapan persiapan dataset meliputi:

1. Memilih stasiun pengamatan yang berada di dalam batas administratif Provinsi Jawa Barat.
2. Mengambil catatan curah hujan bulanan selama periode 2021–2025.
3. Mengonversi satuan asli data curah hujan SACA&D ke dalam milimeter (mm).
4. Mengidentifikasi nilai yang tidak tersedia dan merepresentasikannya sebagai nilai kosong.
5. Memilih stasiun dengan minimal 48 observasi bulanan valid dari total 60 bulan atau tingkat kelengkapan minimal 80%.
6. Menggabungkan data curah hujan dengan metadata stasiun untuk membentuk dataset akhir yang siap dianalisis.

Berdasarkan kriteria tersebut, sebanyak 445 stasiun pengamatan terpilih untuk digunakan dalam analisis.

Nilai curah hujan yang kosong tidak diubah menjadi nol dan tidak dilakukan imputasi terhadap data yang hilang.

## 4. Metodologi Analisis

### 4.1. Rata-rata Curah Hujan Wilayah

Perhitungan rata-rata curah hujan wilayah dilakukan melalui dua tahap.

Pertama, menghitung rata-rata curah hujan dari observasi bulanan valid pada setiap stasiun. Kedua, menghitung rata-rata dari seluruh nilai rata-rata stasiun yang berada pada kabupaten/kota yang sama.

Pendekatan ini memberikan bobot yang sama kepada setiap stasiun pengamatan dalam perhitungan rata-rata wilayah.

### 4.2. Analisis Tren Curah Hujan Bulanan

Analisis tren dilakukan dengan menghitung rata-rata curah hujan pada setiap bulan kalender berdasarkan nilai rata-rata stasiun di kabupaten/kota yang dipilih dan rentang tahun pengamatan.

Hasilnya digunakan untuk mengidentifikasi pola perubahan curah hujan bulanan serta periode dengan curah hujan relatif tinggi dan rendah.

### 4.3. Analisis Hubungan Elevasi dan Curah Hujan

Analisis hubungan elevasi dan curah hujan dilakukan menggunakan metode **korelasi peringkat Spearman (Spearman's Rank Correlation)**.

Metode ini digunakan untuk mengukur arah dan kekuatan hubungan monotonik antara elevasi stasiun pengamatan dan rata-rata curah hujan.

### 4.4. Penanganan Data Hilang

Observasi curah hujan yang tidak tersedia diperlakukan sebagai nilai kosong (*missing value*).

Data tersebut tidak dianggap sebagai curah hujan nol dan dikeluarkan dari perhitungan yang membutuhkan nilai curah hujan valid.

## 5. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Pengembangan aplikasi web interaktif |
| Pandas | Pengolahan dan agregasi data |
| NumPy | Operasi numerik |
| Plotly | Pembuatan grafik dan peta interaktif |
| SciPy | Analisis statistik |
| GeoJSON | Representasi batas administratif wilayah |

## 6. Struktur Proyek

```text
West-Java-Rainfall-Explorer/
│
├── app.py
├── requirements.txt
├── README.md
│
├── assets/
│   └── west_java_mountain_banner.png
│
└── data/
    ├── west_java_rainfall_corrected_2021_2025.csv
    ├── west_java_station_completeness_2021_2025.csv
    ├── west_java_station_metadata.csv
    └── west_java_boundary.geojson
```

## 7. Panduan Instalasi dan Penggunaan

Aplikasi dapat dijalankan secara lokal melalui langkah berikut.

### Langkah 1. Mengunduh repositori

```bash
git clone https://github.com/dewaputufajar308/West-Java-Rainfall-Explorer.git
cd West-Java-Rainfall-Explorer
```

### Langkah 2. Menginstal dependensi

```bash
pip install -r requirements.txt
```

### Langkah 3. Menjalankan aplikasi

```bash
streamlit run app.py
```

Setelah berhasil dijalankan, aplikasi dapat diakses melalui alamat:

```text
http://localhost:8501
```

Pengguna juga dapat langsung membuka aplikasi melalui tautan deployment tanpa perlu melakukan instalasi:

https://west-java-rainfall-explorer-aine5motbmhy7qgkrjruxu.streamlit.app/

## 8. Deployment

Aplikasi ini di-deploy menggunakan **Streamlit Community Cloud** dan terhubung dengan repositori GitHub proyek.

Dengan deployment tersebut, aplikasi dapat diakses secara publik melalui peramban web tanpa mengharuskan pengguna menginstal Python atau menjalankan aplikasi secara lokal.

## 9. Keterbatasan Analisis

Beberapa hal yang perlu diperhatikan ketika menginterpretasikan hasil analisis:

- Analisis menggunakan data dari stasiun pengamatan terpilih dan bukan hasil interpolasi spasial seluruh wilayah.
- Rata-rata curah hujan wilayah menggunakan pembobotan yang sama untuk setiap stasiun terpilih.
- Pemilihan stasiun didasarkan pada ambang kelengkapan data minimal 80%.
- Data curah hujan yang hilang tidak dilakukan imputasi.
- Analisis elevasi menunjukkan hubungan statistik dan tidak membuktikan hubungan sebab-akibat.
- Cakupan geografis mengikuti geometri batas administratif yang digunakan dalam proyek.

## 10. Pengembang

**Dewa Putu Fajar Wijayakusuma**  
Telkom University

Proyek: **West Java Rainfall Explorer**

