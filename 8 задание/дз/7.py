from itertools import *
k = 0
n = 0
for w in product(sorted('мужчина'), repeat=6):
	k += 1
	s = ''.join(w)
	if s[0] != 'ж' and s.count('ч') < 2 and k % 2 == 0:
		n += 1
		print(k, n, s)
print(n)