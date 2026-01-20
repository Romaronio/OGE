from itertools import *
k = 0
res = 0
sin = ['sin' for i in range(7)]
kra = ['kra' for i in range(3)]
zel = ['zel' for i in range(5)]
P = zel + kra + sin
for i in permutations(P, r=2):
    res += 1
    if ('sin', 'kra') == i or ('kra', 'sin') == i:
        k += 1

print(k / res)