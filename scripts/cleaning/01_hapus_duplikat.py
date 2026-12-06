
# ==========================================
# TAHAP MENGHAPUS DATA DUPLIKAT
# Dataset: Bike Sharing Dataset
# Library: Pandas
# ==========================================

import pandas as pd

# 1. Membaca dataset mentah
# Dataset asli berada di folder data/raw
df = pd.read_csv("data/raw/hour.csv")

print("===== DATA SEBELUM CLEANING =====")
print("Jumlah baris dan kolom:", df.shape)

# 2. Memeriksa jumlah baris duplikat
# duplicated() mendeteksi baris yang memiliki
# isi sama dengan baris sebelumnya.
jumlah_duplikat = df.duplicated().sum()

print("Jumlah data duplikat:", jumlah_duplikat)

# 3. Menghapus baris duplikat
# keep='first' mempertahankan kemunculan pertama.
df_clean = df.drop_duplicates(keep="first")

# 4. Menghitung jumlah data yang dihapus
jumlah_dihapus = len(df) - len(df_clean)

# 5. Menampilkan hasil setelah cleaning
print("\n===== DATA SETELAH CLEANING =====")
print("Jumlah baris dan kolom:", df_clean.shape)
print("Jumlah data yang dihapus:", jumlah_dihapus)
print("Sisa data duplikat:", df_clean.duplicated().sum())

# 6. Menyimpan hasil ke CSV baru
# index=False mencegah indeks DataFrame
# tersimpan sebagai kolom tambahan.
df_clean.to_csv(
    "data/interim/hour_no_duplicates.csv",
    index=False
)

print("\nFile berhasil disimpan!")
print("Lokasi: data/interim/hour_no_duplicates.csv")
