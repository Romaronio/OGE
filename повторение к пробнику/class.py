# print('X Y Z W')
# for x in range(2):
#     for y in range(2):
#         for z in range(2):
#             for w in range(2):
#                 if (not(not(z <= y) or (x == w) or x)) == 1:
#                     print(x, y, z, w)
#
#
# # 0 0 0 1
# # 0 1 0 1
# # 0 1 1 1
import ipaddress
# for n in range(3000):
#     s = oct(n)[2:]
#     s2 = ''
#     if s[0] == '5':
#         # for p in s:
#         #     if p == '1':
#         #         s2 += '2'
#         #     elif p == '2':
#         #         s2 += '1'
#         #     else:
#         #         s2 += p
#         s = s.replace('1', '*')
#         s = s.replace('2', '#')
#         s = s.replace('*', '2')
#         s = s.replace('#', '1')
#         s = '11' + s
#     if s[0] != '5':
#         s = s + '10'
#         s = '2' + s[1:]
#     if int(s, 8) < 1354:
#         print(n)




# from turtle import *
# screensize(5000, 5000)
# tracer(0)
# k = 15
# left(90)
#
# for i in range(8):
#     fd(16 * k)
#     rt(90)
#     fd(22 * k)
#     rt(90)
# pu()
# fd(5 * k)
# rt(90)
# fd(5 * k)
# lt(90)
# pd()
# for i in range(8):
#     fd(52 * k)
#     rt(90)
#     fd(77 * k)
#     rt(90)
#
# pu()
# for x in range(-40, 40):
#     for y in range(-40, 40):
#         goto(x * k, y * k)
#         dot(2)
# done()




# p = 2560 * 1440
# i = 22
#
# p2 = 1920 * 1080
# i2 = 20
#
# V1 = p * i
# V2 = p2 * i2
# print((V1 - V2) * 130 / 2 ** 13)


# from itertools import *
# k = 0
# for w in product(sorted('цитрус'), repeat=5):
#     k += 1
#     s = ''.join(w)
#     if s.count('и') == 2 and 'цц' not in s:
#         print(k)


# f = open('9.txt')
# k = 0
# for s in f:
#     s = [int(i) for i in s.split()]
#     povt = [i for i in s if s.count(i) == 2]
#     nepovt = [i for i in s if s.count(i) == 1]
#     if max(s) < (sum(s) - max(s)):
#         if len(povt) == 2:
#             k += 1
# print(k)




# from ipaddress import *
# k = 0
# net = ip_network('122.159.136.144/255.255.255.248', 0)
# for ip in net:
#     if bin(int(ip))[2:].count('1') % 4 != 0:
#         k += 1
# print(k)



# def five(s):
#     p = ''
#     while s != 0:
#         p = str((s % 5)) + p
#         s = s // 5
#     return p
#
# s = 7 * 5 ** 123 + 6 * 5 ** 111 - 5 * 25 ** 50 + 4 * 125 ** 30 - 3 * 5 ** 10
#
# print(five(s).count('4'))



# F = [0] * 10000
# for n in range(9999, 0, -1):
#     if n > 7000:
#         F[n] = n + 4
#     if n < 7000:
#         F[n] = 3 * n + 5 + F[n + 3]
#
# print(F[707] - F[716])





# def g(s1, s2, p, end):
#     if s1 + s2 >= 100 and p in end:
#         return True
#     if s1 + s2 >= 100 and p not in end:
#         return False
#     if p > max(end):
#         return False
#
#     if (p + 1) % 2 == end[0] % 2:
#         return g(s1 + 3, s2, p + 1, end) or g(s1 * 2, s2, p + 1, end) or g(s1, s2 + 3, p + 1, end) or g(s1, s2 * 2, p + 1, end)
#     else:
#         return g(s1 + 3, s2, p + 1, end) and g(s1 * 2, s2, p + 1, end) and g(s1, s2 + 3, p + 1, end) and g(s1, s2 * 2, p + 1, end)

# for s in range(1, 100):
#     if g(17, s, 0, [2]):
#         print(s) 40


# for s in range(1, 100):
#     if g(17, s, 0, [3]):
#         print(s) 20 29

# for s in range(1, 100):
#     if g(17, s, 0, [2, 4]) and not(g(17, s, 0, [2])):
#         print(s)

# def f(start, end):
#     if start < end or start == 7:
#         return 0
#     if start == end:
#         return 1
#     if start > end:
#         return f(start - 1, end) + f(start - 4, end) + f(start // 3, end)
# print(f(19, 13) * f(13, 2))


from sys import *
setrecursionlimit(10000)
def f(start, end):
    if start > end:
        return 0
    if start == end:
        return 1
    if start < end:
        return f(start + 6, end) + f(start * 2, end)

print((f(1, 10) * f(10, 100)))










