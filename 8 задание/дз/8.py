from itertools import *
k = 0
for w in product(sorted('минус'), repeat=4):
	k += 1
	s = ''.join(w)
	for i in 'минус':
		if i in 'мнс':
			s = s.replace(i, 's')
		else:
			s = s.replace(i, 'g')
	if s.count('s') >= s.count('g'):
		print(k, s)