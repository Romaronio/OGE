from itertools import *
k = 0
for w in product('дгиашэ', repeat=5):
	s = ''.join(w)
	if s[0] not in 'иаэ' and s[-1] not in 'дгш':
		k += 1
print(k)