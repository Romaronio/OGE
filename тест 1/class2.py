# def three(n):
#     s = ''
#     while n > 0:
#         s = str(n % 3) + s
#         n = n // 3
#     return s
#
#
#
# for n in range(1, 100):
#     s = three(n)
#     if n % 3 == 0:
#         s += three(n)[-2:]
#     else:
#         s += three((s.count('1') + s.count('2') * 2) * 3)
#     if int(s, 3) > 208:
#         print(n, int(s, 3))





from math import *
# p = 1024 * 960
# i = log2(16384)
# V = p * i
# V400 = (V * 400) / 2 ** 23
# print(V400)
#

p1 = 1280 * 3750
i1 = 16
p2 = 1200 * 800
i2 = log2(4096)
v1 = 12800000
v2 = 320_000
ob1 = p1 * i1
ob2 = p2 * i2
t1 = ob1 / v1
t2 = ob2 / v2
print(t1, t2)
# V = S * t









