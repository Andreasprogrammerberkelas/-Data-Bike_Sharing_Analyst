
# ==========================================
# TAHAP STANDARISASI FORMAT TANGGAL
# Dataset: Bike Sharing Dataset
# Library: Pandas
# ==========================================

import pandas as pd

# 1. Membaca hasil dari tahap 02
df = pd.read_csv(
    "data/interim/hour_standardized.csv"
)

print("===== SEBELUM STANDARISASI TANGGAL =====")
print("Tipe data dteday:", df["dteday"].dtype)
print("Contoh tanggal:")
print(df["dteday"].head())

# 2. Mengubah kolom tanggal menjadi datetime
# errors='coerce' mengubah tanggal tidak valid
# menjadi NaT agar dapat diperiksa.
df["dteday"] = pd.to_datetime(
    df["dteday"],
    errors="coerce"
)

# 3. Menghitung tanggal yang tidak valid
jumlah_tanggal_invalid = df["dteday"].isna().sum()

print("\n===== VALIDASI TANGGAL =====")
print("Jumlah tanggal tidak valid:", jumlah_tanggal_invalid)

# 4. Menyeragamkan format tanggal
# Format YYYY-MM-DD, contoh: 2011-01-01
df["dteday"] = df["dteday"].dt.strftime("%Y-%m-%d")

# 5. Menampilkan hasil
print("\n===== SETELAH STANDARISASI =====")
print("Contoh tanggal:")
print(df["dteday"].head())

# 6. Menyimpan hasil ke CSV baru
df.to_csv(
    "data/interim/hour_date_clean.csv",
    index=False
)

print("\nFile berhasil disimpan!")
print("Lokasi: data/interim/hour_date_clean.csv")
