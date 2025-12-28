import pandas as pd

data = {'Nama': ['John', 'Jane', 'Bob', 'Alice'],
        'Usia': [25, 35, 30, 28],
        'Gaji': [50000, 60000, 70000, 55000]}

df = pd.DataFrame(data)

df_awal = df.copy()

# Pertanyaan 1:
# Gunakan loop for dan fungsi lambda untuk menghitung gaji setiap karyawan setelah diberikan peningkatan sebesar 5% dari gaji saat ini.
peningkatan_gaji = lambda gaji: gaji * 1.05
for i in range(len(df)):
        df.at[i, 'Gaji'] = peningkatan_gaji(df.at[i, 'Gaji'])

# Pertanyaan 2:
# Setelah perubahan dilakukan, tampilkan DataFrame yang sudah diperbarui dan berikan ringkasan perubahan yang telah terjadi.
print("\nPertanyaan 2 :")
print("DataFrame setelah diperbaru :")
print(df)
print("\nRingkasan perubahan yang telah terjadi:")
for i in range(len(df)):
        nama = df_awal.at[i, 'Nama']
        gaji_lama = df_awal.at[i, 'Gaji']
        gaji_baru = df.at[i, 'Gaji']
        peningkatan = gaji_baru - gaji_lama
        print(f"{nama}: Gaji lama = {gaji_lama}, Gaji baru = {gaji_baru}, Peningkatan = {peningkatan}")

# Pertanyaan 3:
# Gunakan loop for lagi untuk mengevaluasi karyawan yang usianya di atas 30 tahun. Jika usia karyawan di atas 30, berikan peningkatan tambahan sebesar 2% dari gaji saat ini menggunakan fungsi lambda.
print("\nPertanyaan 3 :")
df_setelah_naik = df.copy()
tambah_2_persen = lambda gaji: gaji * 1.02
karyawan_diatas_30=[]
for i in range(len(df)):
        if df.at[i, 'Usia'] > 30:
                karyawan_diatas_30.append(i)
                gaji_sebelum = df.at[i, 'Gaji']
                df.at[i, 'Gaji'] = tambah_2_persen(gaji_sebelum)
                peningkatan_tambahan = df.at[i, 'Gaji'] - gaji_sebelum
                print(f"{df.at[i, 'Nama']} {df.at[i, 'Usia']} Tahun mendapatkan peningkatan tambahan sebesar {peningkatan_tambahan} menjadi {df.at[i, 'Gaji']}")

# Pertanyaan 4:
# Tampilkan DataFrame yang sudah diperbarui setelah peningkatan gaji tambahan dan berikan ringkasan hasilnya.
print("\nPertanyaan 4 :")
print("DataFrame setelah diperbaru :")
print(df)
print("\nRingkasan perubahan yang telah terjadi:")
for i in karyawan_diatas_30:
        nama = df_setelah_naik.at[i, 'Nama']
        gaji_lama = df_setelah_naik.at[i, 'Gaji']
        gaji_baru = df.at[i, 'Gaji']
        peningkatan = gaji_baru - gaji_lama
        print(f"{nama}: Gaji lama = {gaji_lama}, Gaji baru = {gaji_baru}, Peningkatan = {peningkatan}")

# ---------------------------- #
# Buat Branch Baru pada repository github berikut dengan format KELAS_NRP_NAMA
# https://github.com/diashfirdaus-cyber/Pemdas_Itenas.git
# ---------------------------- #

# Catatan:
# Gunakan loop for dan fungsi lambda untuk mengimplementasikan operasi yang diminta.
# Pastikan untuk menyimpan hasil perubahan pada DataFrame.
# Tampilkan hasil dan ringkasan dengan jelas.
# Jangan lupa untuk menyesuaikan persentase peningkatan gaji sesuai dengan cerita.