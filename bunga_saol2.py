import math

print("=== Program Lingkaran ===")
print("1. Hitung keliling lingkaran")
print("2. Hitung luas lingkaran")

pilihan = int(input("Masukkan pilihan (1/2): "))
r = float(input("Masukkan jari-jari: "))

if pilihan == 1:
    keliling = 2 * math.pi * r
    print("Keliling lingkaran:", keliling)
elif pilihan == 2:
    luas = math.pi * r * r
    print("Luas lingkaran:", luas)
else:
    print("Pilihan tidak valid. Masukkan 1 atau 2.")
    