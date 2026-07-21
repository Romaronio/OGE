# for i in range(8_996_452, 9_000_000):
#     mas = []
#     for j in range(1, int(i ** 0.5) + 1):
#         if i % j == 0:
#             mas.append(j)
#             mas.append(i // j)




def prost(j):
    mas = []
    for x in range(2, int(j ** 0.5) + 1):
        if j % x == 0:
            mas.append(x)
    if len(mas) == 0:
        return True
    if len(mas) != 0:
        return False

for i in range(8_996_452, 9_020_000):
    mas = []
    for j in range(1, int(i ** 0.5) + 1):
        if i % j == 0 and prost(j) and prost(i // j) and str(j).count('3') == 2 and str((i // j)).count('3') == 2:
            mas.append(j)
            mas.append(i // j)
    if len(mas) != 0:
        print(i, max(mas))


# 9001609 24133
# 9002887 38639
# 9006149 38653
# 9012167 3853
# 9012373 23531
