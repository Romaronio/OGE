# def f(start, end):
#     if start > end:
#         return 0
#     if start == end:
#         return 1
#     if start < end:
#         return f(start + 1, end) + f(start * 2, end)
#
# print(f(2, 6))


# def f(start, end):
#     if start < end:
#         return 0
#     if start == end:
#         return 1
#     if start > end:
#         return f(start - 1, end) + f(start // 2, end)
# print(f(40, 16) * f(16, 6))

# def f(start, end):
#     if start < end or start == 7:
#         return 0
#     if start == end:
#         return 1
#     if start > end:
#         return f(start - 1, end) + f(start - 4, end) + f(start // 3, end)
# print(f(19, 13) * f(13, 2))


#
# def f(start, end):
#     if start < end:
#         return 0
#     if start == end:
#         return 1
#     if start > end:
#         return f(start - 2, end) + f(start // 2, end)
# print(f(48, 16) * f(16, 2))




# def f(start, end):
#     if start > end or start == 27:
#         return 0
#     if start == end:
#         return 1
#     if start < end:
#         return f(start + 3, end) + f(start + 5, end) + f(start, 2, end)
#
# print(f(3, 16) * f(16, 51))



# f(int(str(start) + '1'))
# def f(start, end):
#     if start > end:
#         return 0
#     if start == end:
#         return 1
#     if start < end:
#         return f(start + 2, end) + f(start + 3, end) + f(start * 10 + 1, end)
# print(f(3, 12) * f(12, 25))



# def f(start, end):
#     if start < end or start == 20:
#         return 0
#     if start == end:
#         return 1
#     if start > end:
#         return f(start - 2, end) + f(start - 3, end) + f(int(start ** 0.5), end)
# print(f(26, 3))

# from math import *
# print(1.4)
# print(float(1.4))
# print(int(1.9))
# print(ceil(1.9))
# print(round(1.3))
# a = 1.7
# if a >= 1.5:
#     print(ceil(a))
# if a < 1.5:
#     print(int(a))



# def f(start, end):
#     if start > end or start == 10:
#         return 0
#     if start == end:
#         return 1
#     if start < end:
#         return f(start + 1, end) + f(start + 2, end) + f(start * 2, end)
# print(f(3, 7) * f(7, 20))


# def f(start, end):
#     if start > end:
#         return 0
#     if start == end:
#         return 1
#     if start < end and start == 6:
#         return f(start + 2, end) + f(start + 5, end)
#     if start < end and start != 6:
#         return f(start + 2, end) + f(start + 5, end) + f(start ** 2, end)
# print(f(4, 36))

# def f(start, end):
#     if start > end:
#         return 0
#     if start == end:
#         return 1
#     if start < end and start % 2 == 0:
#         return f(start + 1, end) + f(start * 1.5, end)
#     if start < end and start % 2 == 1:
#         return f(start + 1, end)
# print(f(1, 20))


# def f(start, end, k):
#     if start % 2 == 0:
#         k += 1
#     if start > end:
#         return 0
#     if start == end:
#         return k == 6
#     if start < end and k < 6:
#         return f(start + 1, end, k) + f(start + 3, end, k) + f(start + 5, end, k)
#
# print(f(3, 25, 0))


#
# def f(x):
#     if x % 2 == 0:
#         return x % 2 == 1
# print(f(10))

# x = 1
# if x == True:
#     print(x)








