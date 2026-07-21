for A in range(1,10000):
    for x in range(1, 10000):
        if ((x & A == 0) <= ((x & 77 == 0) and (x & 44 == 0))) == False:
            break
    else:
        print(A)