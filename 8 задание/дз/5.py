from itertools import *
k = 0
for w in product(sorted('кодим'), repeat=5):
	k += 1
	s = ''.join(w)
	for i in 'кодим':
		s = s.replace('мм', '*')
	if '*' not in s and s.count('м') == 2:
		print(k, s)