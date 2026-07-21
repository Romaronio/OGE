from itertools import *
k = 0
for i, w in enumerate(product(sorted('сдайегэ'), repeat=6), start=1):
	w = ''.join(w)
	if 'егэ' in w:
		k += i
print(k)