
# ==========================================
# TAHAP EXPORT FINAL DATASET
# Dataset: Bike Sharing Dataset
# Library: Pandas
# ==========================================

import pandas as pd

# 1. Membaca hasil cleaning tahap 03
df = pd.read_csv(
    "data/interim/hour_date_clean.csv"
)

print("===== PROSES EXPORT FINAL DATASET =====")

# 2. Menampilkan ukuran dataset
print("Jumlah baris dan kolom:", df.shape)

# 3. Memeriksa kualitas data sebelum export
jumlah_missing = df.isna().sum().sum()
jumlah_duplikat = df.duplicated().sum()

print("Missing values:", jumlah_missing)
print("Data duplikat:", jumlah_duplikat)

# 4. Memastikan data memenuhi pemeriksaan utama
if jumlah_missing == 0 and jumlah_duplikat == 0:

    # 5. Menyimpan dataset final
    # index=False mencegah indeks menjadi kolom tambahan.
    df.to_csv(
        "data/processed/hour_final_clean.csv",
        index=False
    )

    print("\nDataset final berhasil disimpan!")
    print("Lokasi: data/processed/hour_final_clean.csv")

else:
    print("\nExport dibatalkan.")
    print("Periksa kembali kualitas dataset.")

# 6. Membaca ulang file untuk memeriksa hasil export
df_final = pd.read_csv(
    "data/processed/hour_final_clean.csv"
)

print("\n===== PEMERIKSAAN HASIL EXPORT =====")
print("Ukuran dataset final:", df_final.shape)
print("Missing values:", df_final.isna().sum().sum())
print("Data duplikat:", df_final.duplicated().sum())

print("\nLima data teratas:")
print(df_final.head())

print("\n===== EXPORT SELESAI =====")
