nilai_ujian_uts = {"mady":8,"roger":5,"paul":5,"lucy":7}
print("1:", nilai_ujian_uts)
nilai_ujian_susulan = {"ken":8,"andrea":7,"smith":6}
print("2:",  nilai_ujian_susulan)
nilai_ujian_uts.update(nilai_ujian_susulan)
print("3:", nilai_ujian_uts)
nilai_remidi = {"roger":8,"paul":8,"smith":8}
print("4:", nilai_remidi)
print("5: mahasiswa dengan nilai >= 8")
for nama, nilai in nilai_ujian_uts.items():
    if nilai >= 8:
        print(nama, "=", nilai)