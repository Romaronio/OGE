from math import *
p1 = 1280 * 3750
i1 = 16
s1 = 12800000
p2 = 1200 * 800
i2 = log2(4096)
s2 = 320000

V1 = p1 * i1
V2 = p2 * i2

print(V1 / s1, V2 / s2)