def Del(n, m):
    return n % m == 0

for A in range(1, 1000):
    for x in range(1, 1000):
        if (Del(x, 21) <= ((not(Del(x, A))) <= (not(Del(x, 77))))) == False:
            break
    else:
        print(A)

