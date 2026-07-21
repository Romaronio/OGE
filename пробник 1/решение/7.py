from itertools import *
k = 0
for i in product(sorted('котена'), repeat=7):
	k += 1
	s = ''.join(i)
	if k % 2 == 1:
		print(k, i)
