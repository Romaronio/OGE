from fnmatch import *
# print(10 ** 10 / 98)
for x in range(0, 10**10, 9874):
     if fnmatch(str(x), '89*6?7?9?'):
        print(x, x // 9874)

print('-------------------------------------------------------------')

from itertools import *
mas = []
for l in range(0, 3):
    for i in product('0123456789', repeat=l):
        i = ''.join(i)
        mas.append(i)
print(mas)
res = []
for x in '0123456789':
    for y in '0123456789':
        for z in '0123456789':
            for w in mas:
                if int(f'89{w}6{x}7{y}9{z}') % 9874 == 0:
                    res.append(int(int(f'89{w}6{x}7{y}9{z}')))

print(sorted(res))





