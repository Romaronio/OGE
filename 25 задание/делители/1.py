
for i in range(1, 18):
    mas = set()
    for j in range(1, int(i ** 0.5) + 1):
        if i % j == 0:
            mas.add(j)
            mas.add(i // j)
    print(i, mas)
    if len(mas) == 6:
        print(mas)





# 1 2 4 30869 61738 123476
# 1 2 4 30871 61742 12348
