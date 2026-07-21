n = int(input('Введите кол-во человек'))
k = int(input('Введите кого исключить'))
mas = [i for i in range(n)]
while len(mas) > 1:
    for i in mas:
        if i % k == 0:
            mas.remove(i)
            mas = mas[i + 1:] + mas[:i - 1]
            print(mas)
