def g(s, p, end):
    if s >= 21:
        return p in end
    if p > max(end):
        return False
    if ((p + 1) % 2) == (end[0] % 2):
        return g(s + 1, p + 1, end) or g(s * 2, p + 1, end)
    else:
        return g(s + 1, p + 1, end) and g(s * 2, p + 1, end)

for s in range(1, 21):
    if g(s, 0, [3]) and not(g(s, 0, [1])):
        print(s)
        break

print('----------')
for s in range(1, 21):
    if g(s, 0, [2, 4]) and not(g(s, 0, [2])):
        print(s)

print('----------')
for s in range(1, 21):
    if not(g(s, 0, [1])) and not(g(s, 0, [1, 3])) and g(s, 0, [1, 3, 5]):
        print(s)






