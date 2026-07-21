
x = input('введите числа через запятую:')
def kolvo(x):
    x = x.split(',')
    kolich = 0
    for i in range(100):
        i = str(i)
        for elem in x:
             if elem == i:
                kolich += 1
    return kolich
print(kolvo(x))
