import pandas as pd

# Data awal
data = {
    'Nama': ['John', 'Jane', 'Bob', 'Alice'],
    'Usia': [25, 35, 30, 28],
    'Gaji': [50000, 60000, 70000, 55000]
}

df = pd.DataFrame(data)

print("Data Awal:")
print(df)

# -----------------------------------
# Pertanyaan 1
# Peningkatan gaji 5% untuk semua karyawan
# -----------------------------------

kenaikan_5_persen = lambda gaji: gaji * 1.05

for i in range(len(df)):
    df.loc[i, 'Gaji'] = kenaikan_5_persen(df.loc[i, 'Gaji'])

print("\nData Setelah Kenaikan Gaji 5%:")
print(df)

print("\nRingkasan:")
print("- Semua karyawan mendapatkan kenaikan gaji sebesar 5%.")

# -----------------------------------
# Pertanyaan 3
# Tambahan kenaikan 2% untuk usia > 30
# -----------------------------------

kenaikan_2_persen = lambda gaji: gaji * 1.02

for i in range(len(df)):
    if df.loc[i, 'Usia'] > 30:
        df.loc[i, 'Gaji'] = kenaikan_2_persen(df.loc[i, 'Gaji'])

print("\nData Setelah Kenaikan Tambahan 2% (Usia > 30):")
print(df)

print("\nRingkasan Akhir:")
print("- Semua karyawan mendapat kenaikan awal 5%.")
print("- Karyawan dengan usia di atas 30 tahun mendapat tambahan kenaikan 2%.")
