from itertools import *
for i, w in enumerate(product(sorted('цитрус'), repeat=5), start=1):
    s = ''.join(w)
    if s.count('и') == 2 and 'цц' not in s:
        print(i, s)