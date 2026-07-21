def simple(x):
    Flag = True
    for i in range(2, int(x ** 0.5) + 1):
        if x % i == 0:
            Flag = False
    return Flag

for i in range(5_400_000, 5_407_000):
    Del = []
    for x in range(2, int(i ** 0.5) + 1):
        if i % x == 0:
            if simple(x):
                Del.append(x)
            if simple(i // x):
                Del.append(i // x)
    if len(Del) > 0:
        M = max(Del) + min(Del)
    else:
        M = 0
    if str(M) == str(M)[::-1] and M > 60_000:
        print(i, M)

