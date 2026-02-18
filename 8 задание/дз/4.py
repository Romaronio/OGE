from itertools import *
k = 0
for w in product('котбус', repeat=8):
	s = ''.join(w)
	if 'кот' in s and s[0] not in 'оу':
		k += 1
print(k)