data = [
    ('Andi', {'algoritma': 85, 'struktur data': 78, 'basis data': 90}),
    ('Budi', {'algoritma': 75, 'struktur data': 82, 'basis data': 70}),
    ('Citra', {'algoritma': 92, 'struktur data': 88, 'basis data': 95}),
]

rata_nilai = {}

for nama, nilai in data:
    rata_rata = sum(nilai.values()) / len(nilai)
    rata_nilai[nama] = round(rata_rata, 2)

for nama, rata_rata in rata_nilai.items():
    print(f'{nama}: {rata_rata:.2f}')

nama_tertinggi = max(rata_nilai)
nilai_tertinggi = rata_nilai[nama_tertinggi]

print(f'Mahasiswa dengan nilai tertinggi: {nama_tertinggi}: {nilai_tertinggi:.2f}')
