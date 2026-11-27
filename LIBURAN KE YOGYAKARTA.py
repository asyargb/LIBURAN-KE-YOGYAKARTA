# ==========================================================
# LATIHAN LIST PYTHON - LIBURAN KE YOGYAKARTA
# Rute: Jakarta -> Ciamis -> Kebumen -> Yogyakarta
# ==========================================================

# a. Buat list sesuai nomor tempat duduk
#    Index 0 = nomor 1, index 1 = nomor 2, dst.
penumpang = ["William", "Kate", "Anderson", "Jame", "Mady"]

print("=== a. Buat List ===")
print("List penumpang:", penumpang)
for i in range(len(penumpang)):
    print(f"Nomor {i+1} (index {i}) : {penumpang[i]}")

# b. Jones ditambahkan di posisi terakhir (nomor 6)
penumpang.append("Jones")

print("\n=== b. Tambah Jones (nomor 6) ===")
print("List penumpang:", penumpang)

# c. Anderson (nomor 3 / index 2) turun di Ciamis, diganti Grace
penumpang[2] = "Grace"
# Alternatif: penumpang[penumpang.index("Anderson")] = "Grace"

print("\n=== c. Ganti Anderson dengan Grace ===")
print("List penumpang:", penumpang)

# d. Pemeriksaan tiket di Kebumen: apakah ada "Thompson"?
#    Menggunakan operator membership: in
print("\n=== d. Cek Membership 'Thompson' ===")
ada_thompson = "Thompson" in penumpang
print("Apakah ada Thompson di list?", ada_thompson)   # False

# e. Urutkan list sesuai abjad (A-Z)
penumpang.sort()

print("\n=== e. Urutkan Sesuai Abjad ===")
print("List penumpang:", penumpang)

# f. Sampai di Yogyakarta, tampilkan 6 orang dengan perulangan
print("\n=== f. Penumpang yang Sampai di Yogyakarta ===")

# Menggunakan for
print("Menggunakan for:")
for orang in penumpang:
    print("-", orang)

# Menggunakan while
print("Menggunakan while:")
i = 0
while i < len(penumpang):
    print("-", penumpang[i])
    i += 1

# g. Kereta kembali ke Jakarta, kosongkan seluruh list
penumpang.clear()

print("\n=== g. Kosongkan List ===")
print("List penumpang:", penumpang)