# Contoh Dictionary
mahasiswa = {
    "nama": "Nurhikma Amelia",
    "umur": 19,
    "jurusan": "Sistem Informasi",
    "nilai": [85, 90, 88]
}

# Menampilkan isi dictionary
print("Data Mahasiswa:")
for key, value in mahasiswa.items():
    print(f"{key} : {value}")

# Menambah data
mahasiswa["alamat"] = "Enrekang"

# Mengubah data
mahasiswa["umur"] = 19

# Menghapus data
del mahasiswa["nilai"]

print("\nData setelah diubah:")
for key, value in mahasiswa.items():
    print(f"{key} : {value}")
