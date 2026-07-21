# from fnmatch import fnmatch
# for x in range(0, 10 ** 12, 84318):
#     s = fnmatch(str(x), '5*7?')
#     if s and len([i for i in str(x) if str(x).count(i) == 1]) == len(str(x)):
#         print(x, x // 84318)


from itertools import *
mas = []
for l in range(0, 10):
    for i in permutations('0123456789', r=l):
        mas.append(''.join(i))

print(mas)