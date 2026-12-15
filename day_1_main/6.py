denah = [
    ['X', 'X', 'X'],
    ['X', 'O', 'X'],
    ['X', 'X', 'X'],
]


# for i in range(len(denah)):
#     kosong = False
#     for j in range(len(denah[i])):
#         if denah[i][j] == 'O':
#             kosong = True
#             break
#
#     if kosong:
#         print(f'Baris {i+1} terdapat kursi kosong')
#     else:
#         print(f'Baris {i+1} Penuh')

for i in range(len(denah)):
    if 'O' in denah[i]:
        print(f'Baris {i+1} terdapat kursi kosong')
    else:
        print(f'Baris {i+1} Penuh')