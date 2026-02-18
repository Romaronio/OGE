from itertools import *
v = 0
k = 0
l = 0
for w in product(sorted('творилка'), repeat=6):
	l += 1
	s = ''.join(w)
	if s == 'виктор':
		v = l
	if s == 'кирилл':
		k = l
print(k + v)
