from itertools import *
k = 0
for w in product(sorted('строка'), repeat=5):
	k += 1
	s = ''.join(w)
	if s[0] != 'а' and s[0] != 'л' and s.count('с') == 1 and k % 2 == 1:
		print(k, s)
