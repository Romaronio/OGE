def dim(n, m):
    return n // m

for A in range(1, 1000):
    for x in range(1, 1000):
        if ((dim(x, 50) > 3) or (not(dim(x, 13) > 3)) or (dim(x, A) > 6)) == False:
            break
    else:
        print(A)