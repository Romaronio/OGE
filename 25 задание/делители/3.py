# for i in range(8_996_452, 9_000_000):
#     mas = []
#     for j in range(1, int(i ** 0.5) + 1):
#         if i % j == 0:
#             mas.append(j)
#             mas.append(i // j)



for i in range(18):
    mas = []
    for j in range(1, int(i ** 0.5) + 1):
        if i % j == 0:
            mas.append(j)
            mas.append(i // j)
    print(i, mas)