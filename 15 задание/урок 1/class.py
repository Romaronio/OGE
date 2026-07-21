# for A in range(1, 1000):
#     flag = True
#     for x in range(1, 1000):
#         if (((x & 52 != 0) and (x & 48 == 0)) <= (not(x & A == 0))) == False:
#             flag = False
#             break
#     if flag == True:
#         print(A)
#         break


# for A in range(1, 1000):
#     A_podoshel = True
#     for x in range(1, 1000):
#         if ((x & A == 0) <= ((x & 77 == 0) and (x & 44 == 0))) == False:
#             A_podoshel = False
#             break
#     if A_podoshel == True:
#         print(A)


# x = 11
# if x == 10:
#     print(x)
# else:
#     print('x не равен 10')


# x = 10
# for i in range(x):
#     if i == 6:
#         break
# else:
#     print("Прошел весь цикл")





# for A in range(1, 1000):
#     for x in range(1, 1000):
#         if ((x & A == 0) <= ((x & 77 == 0) and (x & 44 == 0))) == False:
#             break
#     else:
#         print(A)



# def Del(n, m):
#     return n % m == 0
#
#
# for A in range(1, 1000):
#     for x in range(1, 1000):
#         if (Del(x, 21) <= ((not(Del(x, A))) <= (not(Del(x, 77))))) == False:
#             break
#     else:
#         print(A)


#
# def Del(n, m):
#     return n % m == 0
#
#
# for A in range(1, 1000):
#     for x in range(1, 1000):
#         if (Del(x, 128) <= ((not(Del(x, A))) <= (not(Del(x, 80))))) == False:
#             break
#     else:
#         print(A)




# for A in range(100,130):
#     flag = True
#     for x in range(1, 12):
#         for y in range(1,1000):
#             if ((x * y > A) or (x > y) or (11 > x)) == False:
#                 flag = False
#                 break
#     if flag == True:
#         print(A)




# for A in range(1, 1000):
#     flag = True
#     for x in range(32, 100):
#         for y in range(1,100):
#             if ((5 < y) or (x > 32) or (x + 2 * y < A)) == False:
#                 flag = False
#                 break
#     if flag == True:
#         print(A)
#         break



# for A in range(1, 1000):
#     for x in range(32, 100):
#         for y in range(1,100):
#             if ((5 < y) or (x > 32) or (x + 2 * y < A)) == False:
#                 break
#         if ((5 < y) or (x > 32) or (x + 2 * y < A)) == False:
#             break
#     else:
#         print(A)
#         break





# for A in range(1, 1000):
#     flag = True
#     for x in range(1, 1000):
#         for y in range(1, 1000):
#             if ((x >= 9) or (2 * x < y) or (x  * y < A)) == False:
#                 flag = False
#                 break
#     if flag == True:
#         print(A)



# def div(n, m):
#     return n // m
#
# for A in range(1, 1000):
#     for x in range(1, 1000):
#         if ((div(x, 50) > 3) or (not(div(x, 13) > 3)) or (div(x, A) > 6)) == False:
#             break
#     else:
#         print(A)



# def treug(x, y, z):
#     return (max(x, y, z) < sum([x, y, z]) - max(x, y, z))
#
#
# for A in range(1, 1000):
#     for x in range(1, 1000):
#         if (treug(A, 7, x) <= ((max(x + 5, 14) <= 27) == (not(treug(36, 21, x))))) == False:
#             break
#     else:
#         print(A)

#
# B = [i for i in range(22, 40 + 1)]
# C = [i for i in range(32, 50 + 1)]
# A = []
# for x in range(1, 1000):
#     if ((not(x in A)) <= ((x in B) == (x in C))) == False:
#         A.append(x)
# print(A, 50 - 22)


P = [i for i in range(66, 68)]
O = [i for i in range(32, 126)]
T = [i for i in range(30, 491)]
A = []
for x in range(1, 1000):
    if ((x not in A) <= ((x in P) or (x not in O) or (x not in T))) == False:
        A.append(x)
print(A, 125 - 32)
print(125 - 32)







