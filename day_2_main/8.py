kursi_terisi = ('A1', 'A3', 'B2', 'C4', 'D1')

try:
    kursi = input('Input kode kursi: ')
    if kursi in kursi_terisi:
        raise ValueError('kursi terisi')
    else:
        print(f'Kursi {kursi} brhasil terbook')
except ValueError as e:
    print(e)
