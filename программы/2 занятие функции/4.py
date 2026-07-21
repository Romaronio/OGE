text = input('Введите числа через запятую: ')
mas = text.split(',')
print(len(mas))
count = 0
for i in mas:
    if len(i) != 0:
        count += 1
print(count)
