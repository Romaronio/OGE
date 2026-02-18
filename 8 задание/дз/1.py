from itertools import *
k = 0
for w in product(sorted('алгоритм'), repeat=5):
	k += 1
	s = ''.join(w)
	if s[0] != 'а' and s[0] != 'г' and s.count('р') >= 2 and k % 2 == 0:
		print(k, s)
		break