from itertools import *
def simple(x):
    Del = []
    for i in range(2, int(x ** 0.5) + 1):
        if x % i == 0:
            Del.append(i)
            Del.append(x // i)
    if len(Del) == 0:
        return True
    else:
        return False

mas = []
for i in range(2_400_000, 2_401_000):
    Del = set()
    for x in range(1, int(i ** 0.5) + 1):
        if i % x == 0:
            Del.add(x)
            Del.add(i // x)

    for y in permutations(Del, 3):
        s = sorted(y)
        if s[0] * s[1] * s[2] == i and (simple(s[0]) + simple(s[1]) + simple(s[2])) == 3:
            if ('4' in str(s[0]) or '7' in str(s[0])) and ('4' in str(s[1]) or '7' in str(s[1])) and ('4' in str(s[2]) or '7' in str(s[2])):
                if i not in mas:
                    mas.append(i)
                    mas.append(max(s))
print(mas)