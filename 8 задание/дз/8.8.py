from itertools import *
for i, w in enumerate(product(sorted('минус'), repeat=4)):
	w = ''.join(w)
	if w.count('м') + w.count('н') + w.count('с') >= w.count('и') + w.count('у'):
		print(i, w)