from itertools import *
for i, w in enumerate(product(sorted('лайм'), repeat=5), start=1):
	w = ''.join(w)
	if w.count('м') == 0 and w.count('л') == 0 and 'йй' not in w:
		print(i, w)