try:
    umur = int(input('Umur: '))

    if umur < 0:
        raise ValueError('Umur tdk bole negatif')
    if umur > 100:
        raise ValueError('Umur tdk bole diatas 100')

    print('umur:',umur)
except ValueError as e:
    print('err:', e)