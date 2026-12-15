try:
    x = int(input('Berat: '))
    if x < 0:
        raise TypeError
    print('Berat bdn:', x)
except ValueError:
    print('brt bdn hrs berupa angka')
except TypeError:
    print('brt bdn tdk bole negatif')