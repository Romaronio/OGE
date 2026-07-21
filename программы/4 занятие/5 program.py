from re import split

stroka = input("введите строку:")
def maxx(stroka):
    mas_stroka = stroka.split(' ')
    maximum = 0
    slovo = ''
    for elem in mas_stroka:
        if maximum < mas_stroka.count(elem):
            maximum = mas_stroka.count(elem)
            slovo = elem
    return slovo, maximum
print(maxx(stroka))