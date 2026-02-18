from itertools import *
k = 0 
summ = 0
for w in product(sorted('сдайегэ'), repeat=6):
	k += 1
	s = ''.join(w)
	if 'егэ' in s:
		summ += k
print(summ)