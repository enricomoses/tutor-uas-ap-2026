def hitung_harga_akhir(harga, diskon=10):
    potongan = harga * diskon / 100
    harga_akhir = harga - potongan

    return harga_akhir


print(hitung_harga_akhir(100000))
print(hitung_harga_akhir(100000, 20))