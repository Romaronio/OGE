from str    ing import *
stroka = input('введите строку:')
def analiz(stroka):
    c = 0
    b = 0
    p = 0
    mass = []
    for el in range(10):
        mass.append(str(el))
    bukvi = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюяАБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЭЬЭЮЯ' + ascii_letters
    for i in stroka:
        if i == ' ':
            p += 1
        for elem in bukvi:
            if i == elem:
                b += 1
        for cif in mass:
            if i == cif:
                c += 1
    print(f'в строке {b} букв {c} цифр и {p} пробелов')
analiz(stroka)