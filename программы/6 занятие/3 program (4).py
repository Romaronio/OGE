sum = {}
massiv1 = []
massiv2 = []
a = 1
b = 1
for i in range(5):
    s = input(f'введите {a} элемент первого массива:')
    a += 1
    massiv1.append(s)
for i in range(5):
    sl = input(f'введите {b} элемент второго массива:')
    b += 1
    massiv2.append(sl)
for i in range(5):
    sum[massiv1[i]] = massiv2[i]
for key, el in sum.items():
    print(key, el)