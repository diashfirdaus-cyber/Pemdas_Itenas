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

# 1. Kenaikan gaji 5%
kenaikan_5 = lambda gaji: gaji * 1.05
for index, row in df.iterrows():
    df.at[index, 'Gaji'] = kenaikan_5(row['Gaji'])
print("\nData setelah kenaikan gaji 5%:")
print(df)

# 2. Ringkasan perubahan
print("\nRingkasan:")
print("Semua karyawan mendapat kenaikan gaji sebesar 5%.")

# 3. Tambahan kenaikan 2% untuk usia > 30
kenaikan_2 = lambda gaji: gaji * 1.02
for index, row in df.iterrows():
    if row['Usia'] > 30:
        df.at[index, 'Gaji'] = kenaikan_2(row['Gaji'])

# 4. Tampilkan DataFrame yang sudah diperbarui setelah peningkatan gaji tambahan dan berikan ringkasan hasilnya.
print("\nData setelah tambahan kenaikan 2% untuk usia di atas 30 tahun:")
print(df)
print("\nRingkasan akhir:")
print("Karyawan dengan usia di atas 30 tahun mendapat tambahan kenaikan gaji 2%.")