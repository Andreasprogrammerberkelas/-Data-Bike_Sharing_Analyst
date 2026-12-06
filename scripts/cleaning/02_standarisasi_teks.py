
# ==========================================
# TAHAP STANDARISASI TEKS
# Dataset: Bike Sharing Dataset
# Library: Pandas
# ==========================================

import pandas as pd

# 1. Membaca hasil tahap 01
df = pd.read_csv(
    "data/interim/hour_no_duplicates.csv"
)

print("===== SEBELUM STANDARISASI TEKS =====")
print("Jumlah baris dan kolom:", df.shape)

# 2. Mendeteksi kolom yang bertipe teks
kolom_teks = df.select_dtypes(
    include=["object", "string"]
).columns

print("\nKolom bertipe teks:", list(kolom_teks))

# 3. Melakukan standarisasi teks
# strip() menghapus spasi di awal dan akhir.
# title() membuat huruf awal setiap kata menjadi kapital.
for kolom in kolom_teks:
    df[kolom] = (
        df[kolom]
        .str.strip()
        .str.title()
    )

# 4. Menampilkan hasil standarisasi
print("\n===== HASIL STANDARISASI =====")

if len(kolom_teks) == 0:
    print("Tidak ditemukan kolom teks.")
    print("Dataset tidak memerlukan perubahan teks.")
else:
    for kolom in kolom_teks:
        print("Kolom berhasil distandarisasi:", kolom)

# 5. Menyimpan hasil ke CSV baru
df.to_csv(
    "data/interim/hour_standardized.csv",
    index=False
)

print("\nFile berhasil disimpan!")
print("Lokasi: data/interim/hour_standardized.csv")
