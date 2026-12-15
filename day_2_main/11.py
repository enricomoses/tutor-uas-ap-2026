data = [
    ("Andi", {"algoritma": 85, "struktur data": 78, "basis data": 90}),
    ("Budi", {"algoritma": 75, "struktur data": 82, "basis data": 70}),
    ("Citra", {"algoritma": 92, "struktur data": 88, "basis data": 95})
]

dictRata = {}

for x in data:
    rata_rata = ((x[1]["algoritma"]) + (x[1]["struktur data"]) + (x[1]["basis data"])) / 3
    print(f"Rata-rata {x[0]}: {rata_rata:.2f}")
    dictRata[x[0]] = round(rata_rata, 2)

tertinggi = 0
for nama, nilai in dictRata.items():
    if nilai > tertinggi:
        tertinggi = nilai
        namaTertinggi = nama

print(f"Mahasiswa dengan nilai tertinggi: {namaTertinggi} ({tertinggi})")