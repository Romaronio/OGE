from itertools import *
Kub_1 = 0
Kub_2 = 0
k = 0
for i in product([1,2,3,4,5,6], repeat=2):
    if i == (5, 6) or i == (6, 5):
        Kub_1 += 1
        k += 1

for i in product([5, 5, 5, 6, 6, 6], repeat=2):
    if i == (5, 6) or i == (6, 5):
        Kub_2 += 1
        k += 1
print(Kub_1, Kub_2 / k)