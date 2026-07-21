for A in range(100, 130):
    flag = True
    for x in range(1, 12):
        for y in range(1, 1000):
            if ((x * y > A) or (x > y) or (11 > x)) == False:
                flag = False
                break
    if flag == True:
        print(A)

