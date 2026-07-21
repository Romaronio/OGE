def treug(x, y, z):
    return (max(x, y, z) < (sum([x, y, z]) - max(x, y, z)))

for A in range(1, 100):
    flag = True
    for x in range(1, 100):
        if (treug(A, 7, x) <= ((max(x + 5, 14) <= 27) == (not(treug(36, 21, x))))) == False:
            flag = False
            break
    if flag == True:
        print(A)