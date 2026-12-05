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
