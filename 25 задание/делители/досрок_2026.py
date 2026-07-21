
for i in range(700_000, 705_000):
    Del = []
    for x in range(2, int(i ** 0.5) + 1):
        if i % x == 0:
            Del.append(x)
            Del.append(i//x)
    R = 10000000000
    for z in Del:
        if str(z)[-1] == '7' and z != 7 and z < R:
            R = z
    if R != 10000000000:
        print(i, R)
