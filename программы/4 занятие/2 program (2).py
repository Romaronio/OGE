stroka = input("введите строку:")
def bukvi(stroka):
    maximum = 0
    bukva = ''
    for elem in stroka:
        if elem != " ":
            if maximum < stroka.count(elem):
                maximum = stroka.count(elem)
                bukva = elem
    return (bukva)
print("буква ", bukvi(stroka), "повторяется наибольшее количество раз")