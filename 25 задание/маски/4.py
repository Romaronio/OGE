from fnmatch import fnmatch
from itertools import product

for x in range(0, 10 ** 10, 1917):
    if fnmatch(str(x), '3?12?14*5'):
        print(x, x // 1917)

print('------------------------------')

mas = []
for l in range(0, 3):
    for i in product('01234567890', repeat=l):
        mas.append(''.join(i))
res = []
for x in '0123456789':
    for y in '0123456789':
        for w in mas:
            if int(f'3{x}12{y}14{w}5') % 1917 == 0:
                res.append([int(f'3{x}12{y}14{w}5'), int(f'3{x}12{y}14{w}5') / 1917])

print(sorted(res))