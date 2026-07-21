for i in range(1_350_050, 1_355_000):
    mas = []
    for j in range(1, int(i ** 0.5) + 1):
        if i % j == 0 and str(j)[-2:] == '11' and j != 11:
            mas.append(j)
        if i % j == 0 and str(i // j)[-2:] == '11' and j != 11:
            mas.append(i // j)
    if len(mas) != 0:
        print(i, min(mas))




# 1350051 311
# 1350055 270011
# 1350062 511
# 1350063 40911
# 1350066 225011
