for A in range(1, 1000):
    flag = True
    for x in range(1, 100):
        for y in range(1, 100):
            if ((x >= 9) or (2 * x < y) or (x * y < A)) == False:
                flag = False
                break
    if flag == True:
        print(A)