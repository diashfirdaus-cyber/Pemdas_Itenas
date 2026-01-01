import pandas as pd

# Data awal karyawan
data = {
    'Nama': ['John', 'Jane', 'Bob', 'Alice'],
    'Usia': [25, 35, 30, 28],
    'Gaji': [50000, 60000, 70000, 55000]
}

df = pd.DataFrame(data)

print("Data sebelum kenaikan gaji:")
print(df)
print()

# =====================
# Kenaikan gaji 5%
# =====================
tambah_5 = lambda gaji: gaji + (gaji * 0.05)

for i in range(len(df)):
    df.at[i, 'Gaji'] = tambah_5(df.at[i, 'Gaji'])

print("Data setelah kenaikan gaji 5%:")
print(df)
print("Keterangan: Semua karyawan mendapat kenaikan gaji 5%")
print()

# =====================
# Tambahan 2% untuk usia > 30
# =====================
tambah_2 = lambda gaji: gaji + (gaji * 0.02)

for i in range(len(df)):
    if df.at[i, 'Usia'] > 30:
        df.at[i, 'Gaji'] = tambah_2(df.at[i, 'Gaji'])

print("Data setelah tambahan kenaikan gaji 2% (usia > 30):")
print(df)
print("Keterangan:")
print("- Semua karyawan mendapat kenaikan 5%")
print("- Karyawan dengan usia di atas 30 tahun mendapat tambahan 2%")
