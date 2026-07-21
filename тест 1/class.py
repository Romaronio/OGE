def three(n):
    s = ''
    while n > 0:
        s = str(n%3) + s
        n = n // 3
    return s[::-1]

for n in range(1, 100000):
    t = three(n)
    if n % 3 == 0:
        t = t + t[-2:]
    else:
        p = (t.count('1') + t.count('2') * 2) * 3
        r = three(p)
        t = t + r
    if int(t, 3) % 2 != 0 and int(t, 3) > 208:
        print(int(t, 3))
        break



#
# from math import *
# p = 1024 * 960
# i = log2(16384)
# V = p * i
# V400 = V * 400
# print(int(V400 / 2 ** 23))


# V = i * p
# V = S * t


# from itertools import *
# k = 0
# for i in product('0123456789ABCDEF', repeat=4):
#     s = ''.join(i)
#     if s.count('3') == 1:
#         if s[0] != s[1] and s[1] != s[2] and s[2] != s[3]:
#             k += 1
# print(k)


# f = open('9.txt')
# k = 0
# for s in f:
#     n = [int(i) for i in s.split()]
#     povt = [i for i in n if n.count(i) == 3]
#     nepovt = [i for i in n if n.count(i) == 1]
#     if len(povt) == 3 and len(nepovt) == 4:
#         if max(n) in nepovt:
#             k += 1
# print(k)


# mas = [1,2,3,'A',5,6,7,8,9]
# for i in mas:
#     print(i)

# mas = []
# for i in range(10):
#     if i % 2 == 0:
#         mas.append(i)
# print(mas)
#
#
# mas1 = [i for i in range(10) if i % 2 == 0]
# print(mas1)
















