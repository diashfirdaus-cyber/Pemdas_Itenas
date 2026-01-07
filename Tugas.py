import pandas as pd

data = {'Nama': ['John', 'Jane', 'Bob', 'Alice'],
        'Usia': [25, 35, 30, 28],
        'Gaji': [50000, 60000, 70000, 55000]}

df = pd.DataFrame(data)

# Pertanyaan 1:

# Gunakan loop for dan fungsi lambda untuk menghitung gaji setiap karyawan setelah diberikan peningkatan sebesar 5% dari gaji saat ini.

kenaikan_5_persen = lambda gaji: gaji * 1.05

for i in range(len(df)):
    df.at[i, 'Gaji'] = kenaikan_5_persen(df.at[i, 'Gaji'])


# Pertanyaan 2:

# Setelah perubahan dilakukan, tampilkan DataFrame yang sudah diperbarui dan berikan ringkasan perubahan yang telah terjadi.

print("DataFrame setelah kenaikan gaji 5%:")
print(df)

print("\nRingkasan:")
print("Semua karyawan mendapatkan kenaikan gaji sebesar 5% dari gaji awal.")


# Pertanyaan 3:

# Gunakan loop for lagi untuk mengevaluasi karyawan yang usianya di atas 30 tahun. Jika usia karyawan di atas 30, berikan peningkatan tambahan sebesar 2% dari gaji saat ini menggunakan fungsi lambda.

kenaikan_2_persen = lambda gaji: gaji * 1.02

for i in range(len(df)):
    if df.at[i, 'Usia'] > 30:
        df.at[i, 'Gaji'] = kenaikan_2_persen(df.at[i, 'Gaji'])


# Pertanyaan 4:

# Tampilkan DataFrame yang sudah diperbarui setelah peningkatan gaji tambahan dan berikan ringkasan hasilnya.


print("\nDataFrame setelah kenaikan tambahan 2% untuk usia > 30:")
print(df)

print("\nRingkasan Akhir:")
print("- Semua karyawan mendapat kenaikan 5%")
print("- Karyawan dengan usia di atas 30 tahun mendapat tambahan kenaikan 2%")

# ---------------------------- #
# Buat Branch Baru pada repository github berikut dengan format KELAS_NRP_NAMA
# https://github.com/diashfirdaus-cyber/Pemdas_Itenas.git
# ---------------------------- #

# Catatan:

# Gunakan loop for dan fungsi lambda untuk mengimplementasikan operasi yang diminta.
# Pastikan untuk menyimpan hasil perubahan pada DataFrame.
# Tampilkan hasil dan ringkasan dengan jelas.
# Jangan lupa untuk menyesuaikan persentase peningkatan gaji sesuai dengan cerita.