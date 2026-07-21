def DEL(n, m):
    return n % m == 0

for A in range(1, 10000):
    A_podoshel = True
    for x in range(1, 10000):
        if (DEL(x, 21) <= ((not(DEL(x, A))) <= (not(DEL(x, 77))))) == False:
            A_podoshel = False
            break
    else:
        print(A)