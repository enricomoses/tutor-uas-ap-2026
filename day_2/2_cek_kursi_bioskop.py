kursi_terisi = ('A1', 'A3', 'B2', 'C4', 'D1')

try:
    kursi = input('Input kode terisi: ').strip().upper()

    if kursi not in kursi_terisi:
        print(f'Kursi {kursi} berhasil di-booking!')
    else:
        raise ValueError('Kursi sudah terisi!')

except ValueError as e:
    print(e)