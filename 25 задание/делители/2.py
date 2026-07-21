def DEL(i):
    mas = []
    for j in range(2, int(i ** 0.5) + 1):
        if i % j == 0:
            mas.append(j)
            mas.append(i // j)
    return mas


for i in range(950_000, 960_000):
    if len(DEL(i)) != 0 and (max(DEL(i)) - min(DEL(i))) % 13 == 0:
        print(i , max(DEL(i)) - min(DEL(i)))

