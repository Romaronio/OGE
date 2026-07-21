def prost(j):
    mas = []
    for x in range(2, int(j**0.5)+1):
        if j % x == 0:
            mas.append(x)
    if len(mas) == 0:
        return True
    if len(mas) != 0:
        return False

# def prost(j):
#     Flag = True
#     for x in range(2, int(j**0.5)+1):
#         if j % x == 0:
#             Flag = False
#     return Flag

for i in range(1_000_000, 1_010_000):
    mas = []
    for j in range(2, int(i ** 0.5) + 1):
        if i % j == 0:
            mas.append(j)
            mas.append(i // j)
    if len(mas) != 0 and prost(max(mas)) == True:
        print(i, max(mas))
