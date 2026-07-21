def Del(n, m):
    return n % m == 0

for A in range(1, 1000):
    flag = True
    for x in range(1, 1000):
        if (Del(x, 25) <= ((not(Del(x, A))) <= (not(Del(x, 60))))) == False:
            flag = False
            break
    if flag == True:
        print(A)