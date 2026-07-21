from itertools import *

mas = [''.join(s) for i, s in enumerate(product("АЕЛПРЬ", repeat=5), start=1)]

for i, w in enumerate(mas, start=1):
    if w[0] != 'Ь' and w[0] != 'Р' and w.count('Л') >= 2 and i % 2 == 0:
        print(i)



