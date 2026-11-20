# a. buat 2 set
hari1 = {"keju", "tepung", "garam", "gula", "coklat"}
hari2 = {"garam", "gula", "coklat", "kecap"}

# b. tambahkan "keju" pada pemebelian hari kedua
hari2.add("keju")

# c. barang yang sama (irisan)
print(hari1 & hari2)

# d.dibeli hari pertama, tidak di beli hari kedua
print(hari1 - hari2)

# e.hapus "garam" pada pembelian pertama
hari1.remove("garam")

# f.dibeli hari kedua, tidak dibeli hari pertama
print(hari1 - hari2)

# g.barang yang tidak sama 
print(hari1 ^ hari2)

# h.tampilkan belanjaan hari pertama 
print(hari1)

# i.tampilka belanjaaan hari kedua
print(hari2)
