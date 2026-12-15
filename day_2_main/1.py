while True:
    try:
        angka = int(input('Masukkan angka: '))
        if angka < 0:
            raise ValueError('angka negatif')
    except ValueError as e:
        print('Input salah:', e)
    else:
        print('Input berhasil')
        break

print('Masuk ke kode ini hanya jika input nya sudah benar')
