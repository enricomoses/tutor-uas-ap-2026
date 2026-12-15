try:
    total = float(input('Masukkan total: '))
    jumlah_orang = int(input('Masukkan jumlah orang: '))

    if total < 0:
        raise ValueError('Todal tagihan tidak boleh negatif!')

    if jumlah_orang < 1:
        raise ValueError('Jumlah orang minimal 1!')

    biaya_per_orang = total / jumlah_orang
    print(f'Biaya yang dibayarkan per orang Rp.{biaya_per_orang:.2f}')

except ValueError as e:
    print(f'Terjadi kesalahan input: {e}')
finally:
    print('Terima kasih telah menggunakan aplikasi split bill!')