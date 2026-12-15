data = [
    ('Andi', {'algoritma': 85, 'struktur data': 78, 'basis data': 90}),
    ('Budi', {'algoritma': 75, 'struktur data': 82, 'basis data': 70}),
    ('Citra', {'algoritma': 92, 'struktur data': 88, 'basis data': 95}),
]

rata_nilai = {}

for x in data:
    nama = x[0]
    nilai = x[1]

    total = 0
    count = 0

    for matkul in nilai:
        total += nilai[matkul]
        count += 1

    avg = total / count
    rata_nilai[nama] = round(avg, 2)

nilai_max = 0
nama_max = ''

for nama_nilai in rata_nilai.items():
    print(f'{nama_nilai[0]}: {nama_nilai[1]:.2f}')

    if nama_nilai[1] > nilai_max:
        nilai_max = nama_nilai[1]
        nama_max = nama_nilai[0]

print(f'Mahasiswa dengan nilai tertinggi: {nama_max} - ({nilai_max:.2f})')
