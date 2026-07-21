for A in range(1, 1000):
    A_podoshel = True
    for x in range(1, 1000):
        if ((x & A == 0) <= ((x & 77 == 0) and (x & 44 == 0))) == False:
            A_podoshel = False
            break
    else:
        print(A)