from itertools import *
k = 0
for w in product(sorted('лайм'), repeat=5):
	k += 1
	s = ''.join(w)
	if s.count('м') == 0 and s.count('л') == 0 and 'йй' not in s:
		print(k, s)
