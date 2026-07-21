for A in range(1, 1000):
    A_podoshel = True
    for x in range(1, 1000):
        if (((x & 52 != 0) and (x & 48 == 0)) <= (not(x & A == 0))) == False:
            A_podoshel = False
            break
    else:
        print(A)