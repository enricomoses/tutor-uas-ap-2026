denah = [
    ['X', 'X', 'X'],
    ['X', 'O', 'X'],
    ['X', 'X', 'X'],
]

for i in range(len(denah)):
    kosong = False

    for j in range(len(denah[i])):
        if denah[i][j] == 'O':
            kosong = True
            break

    if kosong:
        print(f'Baris {i+1} Terdapat kursi kosong')
    else:
        print(f'Baris {i+1} Penuh')
