matriks = [
    [1, 5],
    [7, 3],
    [3, 5]
]

total_setiap_pelanggan = []

for baris in matriks:
    total_setiap_pelanggan.append(sum(baris))

print(max(total_setiap_pelanggan))