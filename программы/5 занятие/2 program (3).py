a = input('введите первый список:')
b = input('введите второй список:')
def peresechenie(a,b):
    mass = a
    massiv = b
    c = []
    k = 0
    for i in mass:
        for el in massiv:
            if i == el:
                c.append(el)
                k += 1
    print(f'в списках {k} общих элементов: {c}')
peresechenie(a,b)
