# Bike Sharing Data Cleaning Project

## 1. Project Overview

Proyek ini bertujuan untuk melakukan pengolahan dan pembersihan data menggunakan Python dan Pandas pada dataset Bike Sharing.

Dataset berisi informasi penyewaan sepeda berdasarkan waktu, kondisi cuaca, dan karakteristik hari.

## 2. Dataset

**Dataset:** Bike Sharing Dataset  
**File sumber:** `hour.csv`  
**Jumlah data:** 17.379 baris  
**Jumlah kolom:** 17 kolom

Dataset diperoleh dari Kaggle:

https://www.kaggle.com/datasets/lakshmi25npathi/bike-sharing-dataset

## 3. Tools and Libraries

- Python
- Pandas
- Visual Studio Code

## 4. Project Workflow

Proses pengolahan data dilakukan melalui beberapa tahapan:

1. Environment Setup
2. Dataset Acquisition
3. Data Loading
4. Data Understanding
5. Data Quality Checking
6. Data Cleaning
7. Data Validation
8. Export Clean Dataset

## 5. Data Cleaning Process

Proses pembersihan data meliputi:

- Menghapus data duplikat.
- Mengubah format kolom tanggal menjadi datetime.
- Mengubah kolom kategorikal menjadi tipe category.
- Memeriksa missing values.
- Memvalidasi rentang nilai dan konsistensi data.

## 6. Validation Results

Hasil pemeriksaan dataset setelah proses cleaning:

| Pemeriksaan | Hasil |
|---|---:|
| Total baris | 17.379 |
| Total kolom | 17 |
| Missing values | 0 |
| Duplicate records | 0 |
| Ketidaksesuaian jumlah penyewaan | 0 |

## 7. Output

Dataset hasil pembersihan disimpan dalam:

`data/processed/hour_clean.csv`

## 8. How to Run

Aktifkan virtual environment, kemudian jalankan:

```bash
python "Data_set_Bike_analyst.py"
```

Pastikan dataset sumber tersedia di:

`data/raw/hour.csv`


## Data Cleaning Process

Proses Data Cleaning dilakukan menggunakan Python dan Pandas. Kode dipisahkan menjadi beberapa file berdasarkan tahapan pengerjaan.

### Menghapus Data Duplikat
File: `01_hapus_duplikat.py`

- Memeriksa data duplikat.
- Menghapus baris yang terduplikasi.
- Menyimpan hasil ke `data/interim/hour_no_duplicates.csv`.

### Standarisasi Teks
File: `02_standarisasi_teks.py`

- Memeriksa kolom bertipe teks.
- Menggunakan `str.strip()` untuk menghapus spasi berlebih.
- Menggunakan `str.title()` untuk menyeragamkan format huruf jika diperlukan.
- Menyimpan hasil ke `data/interim/hour_standardized.csv`.

### Standarisasi Tanggal
File: `03_standarisasi_tanggal.py`

- Memeriksa format tanggal pada kolom `dteday`.
- Mengubah dan memvalidasi format tanggal.
- Menyimpan hasil ke `data/interim/hour_date_clean.csv`.

### Validasi Data
File: `04_validasi_data.py`

Melakukan pemeriksaan:
- Missing values.
- Data duplikat.
- Tanggal tidak valid.
- Rentang nilai kategori.
- Konsistensi jumlah penyewaan (`cnt`).

Hasil pemeriksaan menunjukkan tidak ditemukan masalah pada pemeriksaan tersebut.

### Export Final Dataset
File: `05_export_final.py`

- Menyimpan hasil akhir Data Cleaning.
- Menggunakan `index=False`.
- Memeriksa kembali hasil ekspor.

File akhir: `data/processed/hour_final_clean.csv`

## Final Dataset Results

| Keterangan | Hasil |
|---|---:|
| Jumlah baris | 17.379 |
| Jumlah kolom | 17 |
| Missing values | 0 |
| Data duplikat | 0 |

Dataset final berhasil disimpan dan siap digunakan untuk proses analisis data selanjutnya.

## How to Run

Aktifkan virtual environment, kemudian jalankan setiap script dari folder utama proyek:

```bash
python scripts/cleaning/01_hapus_duplikat.py
python scripts/cleaning/02_standarisasi_teks.py
python scripts/cleaning/03_standarisasi_tanggal.py
python scripts/cleaning/04_validasi_data.py
python scripts/cleaning/05_export_final.py
```

