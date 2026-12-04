
# a. Membuat list (kursi 1-5 = index 0-4)
penumpang = ["William", "Kate", "Anderson", "Jame", "Mady"]
print("a:", penumpang)

# b. Menambah Jones di kursi 6 (paling belakang)
penumpang.append("Jones")
print("b:", penumpang)

# c. Mengganti Anderson (kursi 3 = index 2) dengan Grace
penumpang[2] = "Grace"
print("c:", penumpang)

# d. Cek apakah ada Thompson (membership)
print("d:", "Thompson" in penumpang)

# e. Mengurutkan list sesuai abjad
penumpang.sort()
print("e:", penumpang)

# f. Menampilkan 6 orang dengan perulangan
print("f:")
for orang in penumpang:
    print(orang)

# g. Mengosongkan list
penumpang.clear()
print("g:", penumpang)
