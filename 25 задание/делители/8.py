for i in range(100_000, 1_000_000):
    if "0" not in str(i):
        for x in range(1, 13):
            y = i - (3 ** x)
            if y % 2 == 1 and y % 113 == 0 and y > 0:
                print(i, y, x)



