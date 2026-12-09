
# ==========================================
# ANALISIS DATA BIKE SHARING
# TAHAP PERSIAPAN DATA
# ==========================================

import pandas as pd
import os

# 1. Membaca dataset yang sudah dibersihkan
df = pd.read_csv("data/processed/hour_final_clean.csv")

# 2. Menampilkan ukuran dataset
print("===== UKURAN DATASET =====")
print("Jumlah baris dan kolom:", df.shape)

# 3. Menampilkan lima data pertama
print("\n===== LIMA DATA PERTAMA =====")
print(df.head())

# 4. Memeriksa tipe data setiap kolom
print("\n===== INFORMASI DATASET =====")
df.info()

# 5. Membuat folder untuk menyimpan hasil analisis
os.makedirs("Hasil_analisis/hasil_csv", exist_ok=True)

print("\nPersiapan data selesai.")


# ==========================================
# TAHAP PEMETAAN KOLOM
# ==========================================

print("\n===== PEMETAAN KOLOM DATASET =====")

# 1. Mengelompokkan kolom berdasarkan fungsinya

pemetaan_kolom = {
    "Waktu": [
        "dteday",
        "yr",
        "mnth",
        "hr"
    ],

    "Angka": [
        "temp",
        "atemp",
        "hum",
        "windspeed",
        "casual",
        "registered",
        "cnt"
    ],

    "Kategori": [
        "season",
        "holiday",
        "weekday",
        "workingday",
        "weathersit"
    ],

    "Identitas": [
        "instant"
    ]
}

# 2. Menampilkan hasil pemetaan kolom
for kategori, daftar_kolom in pemetaan_kolom.items():
    print(f"\n{kategori}:")
    
    for kolom in daftar_kolom:
        print("-", kolom)

# 3. Mengubah hasil pemetaan menjadi tabel
hasil_pemetaan = []

for kategori, daftar_kolom in pemetaan_kolom.items():
    for kolom in daftar_kolom:

        hasil_pemetaan.append({
            "Kolom": kolom,
            "Kategori": kategori
        })

df_pemetaan = pd.DataFrame(hasil_pemetaan)

# 4. Menyimpan tabel pemetaan ke CSV
df_pemetaan.to_csv(
    "Hasil_analisis/hasil_csv/01_pemetaan_kolom.csv",
    index=False
)

print("\n===== PEMETAAN SELESAI =====")
print("Jumlah kolom yang dipetakan:", len(df_pemetaan))
print("File berhasil disimpan:")
print("Hasil_analisis/hasil_csv/01_pemetaan_kolom.csv")


# ==========================================
# TAHAP MEMBUAT KOLOM TURUNAN
# ==========================================

print("\n===== PEMBUATAN KOLOM TURUNAN =====")

# 1. Mengubah dteday menjadi format tanggal
df["dteday"] = pd.to_datetime(df["dteday"])

# 2. Membuat kolom tahun berdasarkan tanggal
df["tahun"] = df["dteday"].dt.year

# 3. Membuat kolom bulan berdasarkan tanggal
df["bulan"] = df["dteday"].dt.month

# 4. Membuat kolom kuartal berdasarkan tanggal
df["kuartal"] = df["dteday"].dt.quarter

# 5. Menampilkan hasil kolom turunan
print("\nContoh hasil kolom turunan:")
print(df[["dteday", "tahun", "bulan", "kuartal"]].head(10))

# 6. Menampilkan informasi tahun yang tersedia
print("\nTahun yang tersedia:")
print(sorted(df["tahun"].unique()))

# 7. Menyimpan hasil ke CSV
df.to_csv(
    "Hasil_analisis/hasil_csv/02_data_kolom_turunan.csv",
    index=False
)

print("\nKolom turunan berhasil dibuat.")
print("File disimpan di:")
print("Hasil_analisis/hasil_csv/02_data_kolom_turunan.csv")


# ==========================================
# TAHAP PERHITUNGAN KPI
# ==========================================

print("\n===== PERHITUNGAN KPI =====")

# 1. Menghitung total seluruh penyewaan
total_rental = df["cnt"].sum()

# 2. Menghitung rata-rata penyewaan per jam
average_rental = df["cnt"].mean()

# 3. Menghitung total pengguna casual
total_casual = df["casual"].sum()

# 4. Menghitung total pengguna registered
total_registered = df["registered"].sum()

# 5. Menghitung penyewaan tertinggi dalam satu jam
peak_rental = df["cnt"].max()

# 6. Membuat tabel hasil KPI
hasil_kpi = pd.DataFrame({
    "KPI": [
        "Total Rental",
        "Average Rental",
        "Total Casual",
        "Total Registered",
        "Peak Rental"
    ],

    "Nilai": [
        total_rental,
        round(average_rental, 2),
        total_casual,
        total_registered,
        peak_rental
    ]
})

# 7. Menampilkan hasil KPI
print(hasil_kpi)

# 8. Menyimpan hasil KPI ke CSV
hasil_kpi.to_csv(
    "Hasil_analisis/hasil_csv/03_ringkasan_kpi.csv",
    index=False
)

print("\nPerhitungan KPI selesai.")
print("File disimpan di:")
print("Hasil_analisis/hasil_csv/03_ringkasan_kpi.csv")


# ==================================================
# TAHAP PENGELOMPOKAN DATA (GROUPING)
# ==================================================

print("\n===== ANALISIS GROUPING =====")

# Membuat folder untuk menyimpan hasil grouping
import os

os.makedirs("Hasil_analisis/hasil_csv", exist_ok=True)


# Fungsi untuk melakukan grouping dan menghitung ringkasan
def analisis_grouping(kolom, nama_file):

    hasil = df.groupby(kolom).agg(
        Total_Rental=("cnt", "sum"),
        Rata_Rata_Rental=("cnt", "mean"),
        Jumlah_Data=("cnt", "count")
    ).reset_index()

    # Mengurutkan berdasarkan total rental terbesar
    hasil = hasil.sort_values(
        by="Total_Rental",
        ascending=False
    )

    # Menyimpan hasil ke CSV
    hasil.to_csv(
        f"Hasil_analisis/hasil_csv/{nama_file}.csv",
        index=False
    )

    print(f"\n===== GROUPING BERDASARKAN {kolom.upper()} =====")
    print(hasil)

    print(f"File berhasil disimpan: {nama_file}.csv")


# 1. Grouping berdasarkan musim
analisis_grouping("season", "04_grouping_season")

# 2. Grouping berdasarkan cuaca
analisis_grouping("weathersit", "05_grouping_weather")

# 3. Grouping berdasarkan hari
analisis_grouping("weekday", "06_grouping_weekday")

# 4. Grouping berdasarkan hari kerja
analisis_grouping("workingday", "07_grouping_workingday")


print("\n===== GROUPING SELESAI =====")


# =====================================================
# TAHAP ANALISIS TREN DAN PERINGKAT
# =====================================================

import os

# Membuat folder untuk menyimpan hasil analisis
folder_hasil = "Hasil_analisis/hasil_csv"
os.makedirs(folder_hasil, exist_ok=True)

# -----------------------------------------------------
# 1. MEMBUAT KOLOM TAHUN, BULAN, DAN KUARTAL
# -----------------------------------------------------

# Mengubah dteday menjadi format datetime
df["dteday"] = pd.to_datetime(df["dteday"])

# Mengambil informasi tahun, bulan, dan kuartal
df["Tahun"] = df["dteday"].dt.year
df["Bulan"] = df["dteday"].dt.month
df["Kuartal"] = df["dteday"].dt.quarter

# -----------------------------------------------------
# 2. ANALISIS TREN PENYEWAAN PER BULAN
# -----------------------------------------------------

tren_bulanan = (
    df.groupby(["Tahun", "Bulan"], as_index=False)
    .agg(
        Total_Rental=("cnt", "sum"),
        Rata_Rata_Rental=("cnt", "mean")
    )
)

# Menyimpan hasil tren bulanan
tren_bulanan.to_csv(
    f"{folder_hasil}/08_tren_bulanan.csv",
    index=False
)

print("\n===== TREN PENYEWAAN PER BULAN =====")
print(tren_bulanan.head(12))


# -----------------------------------------------------
# 3. ANALISIS PERTUMBUHAN PENYEWAAN PER TAHUN
# -----------------------------------------------------

tren_tahunan = (
    df.groupby("Tahun", as_index=False)
    .agg(Total_Rental=("cnt", "sum"))
)

# Menghitung persentase pertumbuhan dibanding tahun sebelumnya
tren_tahunan["Pertumbuhan_Persen"] = (
    tren_tahunan["Total_Rental"].pct_change() * 100
)

tren_tahunan.to_csv(
    f"{folder_hasil}/09_pertumbuhan_tahunan.csv",
    index=False
)

print("\n===== PERTUMBUHAN PENYEWAAN PER TAHUN =====")
print(tren_tahunan)


# -----------------------------------------------------
# 4. MENENTUKAN BULAN DENGAN PENYEWAAN TERTINGGI
# -----------------------------------------------------

peringkat_bulan = tren_bulanan.sort_values(
    by="Total_Rental",
    ascending=False
)

peringkat_bulan.to_csv(
    f"{folder_hasil}/10_peringkat_bulan.csv",
    index=False
)

print("\n===== 5 BULAN DENGAN PENYEWAAN TERTINGGI =====")
print(peringkat_bulan.head(5))


# -----------------------------------------------------
# 5. MENENTUKAN JAM DENGAN PENYEWAAN TERTINGGI
# -----------------------------------------------------

peringkat_jam = (
    df.groupby("hr", as_index=False)
    .agg(Total_Rental=("cnt", "sum"))
    .sort_values(by="Total_Rental", ascending=False)
)

peringkat_jam.to_csv(
    f"{folder_hasil}/11_peringkat_jam.csv",
    index=False
)

print("\n===== JAM DENGAN PENYEWAAN TERTINGGI =====")
print(peringkat_jam.head(5))


# -----------------------------------------------------
# 6. MENGHITUNG PORSI PENYEWAAN CASUAL DAN REGISTERED
# -----------------------------------------------------

total_casual = df["casual"].sum()
total_registered = df["registered"].sum()
total_semua = total_casual + total_registered

porsi_penyewa = pd.DataFrame({
    "Jenis_Penyewa": ["Casual", "Registered"],
    "Total_Rental": [total_casual, total_registered],
    "Persentase": [
        total_casual / total_semua * 100,
        total_registered / total_semua * 100
    ]
})

porsi_penyewa.to_csv(
    f"{folder_hasil}/12_porsi_penyewa.csv",
    index=False
)

print("\n===== PORSI JENIS PENYEWA =====")
print(porsi_penyewa)


print("\n===== ANALISIS TREN DAN PERINGKAT SELESAI =====")
print("Seluruh hasil analisis berhasil disimpan.")



