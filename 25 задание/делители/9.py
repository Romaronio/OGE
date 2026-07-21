for i in range(800_000, 810_000):
    mas = []
    for j in range(2, int(i ** 0.5) + 1):
        if i % j == 0:
            mas.append(j)
            mas.append(i // j)
    if len(mas) != 0:
        mas = sorted(mas)
        F = mas[-2] * mas[0]
        if F % (mas[0] + mas[1]) == 0:
            print(i, F)


# 800010 533340
# 800030 320012
# 800040 533360
# 800070 533380
# 800100 533400
