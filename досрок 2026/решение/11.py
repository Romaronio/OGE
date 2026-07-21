from math import *
kol_sim = 289
i = ceil(log2(1025))
print(i)
V = ceil((kol_sim * i) / 8)

print((V * 524_288) / 2 ** 20)