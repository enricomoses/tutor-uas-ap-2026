# def bubble_sort(data):
#     n = len(data)
#
#     for i in range(n - 1):
#         for j in range(n - 1 - i):
#             if data[j] > data[j + 1]:
#                 temp = data[j]
#                 data[j] = data[j + 1]
#                 data[j + 1] = temp
#
#     return data

def bubble_sort(data):
    hasil = data.copy()
    n = len(hasil)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if hasil[j] > hasil[j + 1]:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                swapped = True

        if not swapped:
            break

    return hasil


nilai_uts = [90, 86, 89, 92, 100]
nilai_uas = [40, 50, 55, 60, 20]

while True:
    print("===MENU===")
    print("1. Sort Uas")
    print("2. Sort Uts")
    print("3. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        print("Hasil Sort UAS:", bubble_sort(nilai_uas))

    elif pilihan == "2":
        print("Hasil Sort UTS:", bubble_sort(nilai_uts))

    elif pilihan == "3":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")