
# ==========================================
# TAHAP VALIDASI HASIL DATA CLEANING
# Dataset: Bike Sharing Dataset
# Library: Pandas
# ==========================================

import pandas as pd

# 1. Membaca hasil dari tahap 03
df = pd.read_csv(
    "data/interim/hour_date_clean.csv"
)

print("===== VALIDASI HASIL DATA CLEANING =====")

# 2. Memeriksa jumlah baris dan kolom
print("\n1. Dimensi Dataset:")
print("Jumlah baris dan kolom:", df.shape)

# 3. Memeriksa missing values
print("\n2. Pemeriksaan Missing Values:")
jumlah_missing = df.isna().sum().sum()
print("Jumlah missing values:", jumlah_missing)

# 4. Memeriksa data duplikat
print("\n3. Pemeriksaan Duplikat:")
jumlah_duplikat = df.duplicated().sum()
print("Jumlah data duplikat:", jumlah_duplikat)

# 5. Memvalidasi format tanggal
print("\n4. Validasi Tanggal:")
tanggal = pd.to_datetime(
    df["dteday"],
    format="%Y-%m-%d",
    errors="coerce"
)

print("Jumlah tanggal tidak valid:", tanggal.isna().sum())

# 6. Memeriksa rentang nilai kategori
print("\n5. Validasi Rentang Nilai:")

print(
    "Season tidak valid:",
    (~df["season"].between(1, 4)).sum()
)

print(
    "Bulan tidak valid:",
    (~df["mnth"].between(1, 12)).sum()
)

print(
    "Jam tidak valid:",
    (~df["hr"].between(0, 23)).sum()
)

print(
    "Weather tidak valid:",
    (~df["weathersit"].between(1, 4)).sum()
)

# 7. Memeriksa konsistensi jumlah penyewaan
print("\n6. Konsistensi Jumlah Penyewaan:")

jumlah_tidak_sesuai = (
    df["cnt"] != df["casual"] + df["registered"]
).sum()

print(
    "Jumlah ketidaksesuaian cnt:",
    jumlah_tidak_sesuai
)

# 8. Kesimpulan validasi
print("\n===== VALIDASI SELESAI =====")

if (
    jumlah_missing == 0
    and jumlah_duplikat == 0
    and tanggal.isna().sum() == 0
    and jumlah_tidak_sesuai == 0
):
    print("Pemeriksaan utama berhasil.")
else:
    print("Ditemukan masalah yang perlu diperiksa.")
