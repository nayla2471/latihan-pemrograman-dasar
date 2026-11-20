status_member = input("apakah pelanggan anggota (y/n)? ")
metode_bayar = input("pembayaran menggunakan (qris/debit/tunai)? ")

if status_member == "y":
    if metode_bayar == "qris":
        print("Selamat! Anda mendapatkan Diskon Member Premium sebesa 20%")
    elif metode_bayar == "debit":
        print("Selamat! Anda mendapatkan Diskon Member Premium sebesa 15%")
    else:
        print("Selamat! Anda mendapatkan Diskon Member Premium sebesa 10%")
else:
    print("Transaksi Berhasil! (tidak mendapatkan diskon member)")
