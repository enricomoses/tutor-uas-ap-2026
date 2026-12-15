def hitung_harga_akhir(harga, diskon=10):
    return harga - (harga * diskon / 100)

print(hitung_harga_akhir(10000))
print(hitung_harga_akhir(10000, 90))