
import pandas as pd

# 1. Membaca dataset
df = pd.read_csv("data/raw/hour.csv")

print("DATA SEBELUM CLEANING")
print("Jumlah baris dan kolom:", df.shape)

# 2. Menghapus data duplikat
df = df.drop_duplicates()

# 3. Mengubah kolom tanggal menjadi format datetime
df["dteday"] = pd.to_datetime(df["dteday"])

# 4. Memastikan kolom kategori menggunakan tipe data yang sesuai
kolom_kategori = [
    "season", "yr", "mnth", "hr",
    "holiday", "weekday", "workingday", "weathersit"
]

for kolom in kolom_kategori:
    df[kolom] = df[kolom].astype("category")

# 5. Memeriksa kembali hasil cleaning
print("\nDATA SETELAH CLEANING")
print("Jumlah baris dan kolom:", df.shape)

print("\nJumlah missing values:")
print(df.isna().sum())

print("\nJumlah data duplikat:")
print(df.duplicated().sum())

print("\nTipe data setelah cleaning:")
print(df.dtypes)

print("\nLima data teratas:")
print(df.head())


# ==========================================
# Tahap Validasi Data
# ==========================================

print("\n===== HASIL VALIDASI DATA =====")

# 1. Memeriksa missing values
print("\n1. Missing Values:")
print(df.isna().sum())

# 2. Memeriksa data duplikat
print("\n2. Data Duplikat:")
print(df.duplicated().sum())

# 3. Memeriksa rentang nilai kategori
print("\n3. Validasi Rentang Nilai:")

print("Season tidak valid:",
      (~df["season"].isin([1, 2, 3, 4])).sum())

print("Bulan tidak valid:",
      (~df["mnth"].isin(range(1, 13))).sum())

print("Jam tidak valid:",
      (~df["hr"].isin(range(0, 24))).sum())

print("Weather tidak valid:",
      (~df["weathersit"].isin([1, 2, 3, 4])).sum())

print("Jumlah penyewaan negatif:",
      (df["cnt"] < 0).sum())

# 4. Memeriksa konsistensi jumlah penyewaan
print("\n4. Konsistensi Jumlah Penyewaan:")

kesalahan_cnt = (
    df["cnt"] != df["casual"] + df["registered"]
).sum()

print("Jumlah ketidaksesuaian cnt:", kesalahan_cnt)

# 5. Memeriksa format tanggal
print("\n5. Validasi Tanggal:")
print("Tipe data tanggal:", df["dteday"].dtype)
print("Tanggal kosong:", df["dteday"].isna().sum())

# 6. Kesimpulan validasi
print("\n===== VALIDASI SELESAI =====")


# ==========================================
# TAHAP EXPORT CLEAN DATASET
# ==========================================

from pathlib import Path

print("\n===== TAHAP 08: EXPORT DATA =====")

# 1. Membuat folder processed jika belum tersedia
folder_output = Path("data/processed")
folder_output.mkdir(parents=True, exist_ok=True)

# 2. Menentukan lokasi penyimpanan
file_output = folder_output / "hour_clean.csv"

# 3. Menyimpan dataset yang sudah dibersihkan
df.to_csv(file_output, index=False)

print("Dataset berhasil disimpan!")
print("Lokasi file:", file_output)

# 4. Membaca kembali dataset hasil export
df_clean = pd.read_csv(file_output, parse_dates=["dteday"])

# 5. Memeriksa hasil export
print("\n===== PEMERIKSAAN HASIL EXPORT =====")

print("Jumlah baris dan kolom:", df_clean.shape)

print("Jumlah missing values:",
      df_clean.isna().sum().sum())

print("Jumlah data duplikat:",
      df_clean.duplicated().sum())

print("Apakah jumlah data sama:",
      df.shape == df_clean.shape)

print("\nLima data teratas:")
print(df_clean.head())

print("\n===== EXPORT SELESAI =====")






