matriks = [
    [1, 5],
    [7, 3],
    [3, 5]
]

maksimum = 0

for i in range(len(matriks)):
    total = 0

    for j in range(len(matriks[i])):
        total += matriks[i][j]

    if total > maksimum:
        maksimum = total

print(maksimum)