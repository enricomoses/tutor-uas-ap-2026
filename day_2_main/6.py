try:
    total_pembayaran = float(input('total: '))
    jumlah_orang = int(input('jumlah_orang: '))

    if total_pembayaran < 0:
        raise ValueError('Total tagihan tidak boleh negatif!')
    if jumlah_orang < 1:
        raise ValueError('Jumlah orang minimal 1!')

    biaya_per_orang = total_pembayaran / jumlah_orang
    print('biaya per orang:',biaya_per_orang)
except ValueError as e:
    print(f'Terjadi kesalahan input: {e}')
finally:
    print('Terima kasih')