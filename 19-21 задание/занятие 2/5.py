def g(s1, s2, p, end):
    if s1 + s2 >= 207:
        return p in end
    if p > max(end):
        return False
    if ((p + 1) % 2) == (end[0] % 2):
        return g(s1 + 1, s2, p + 1, end) or g(s1, s2 + 1, p + 1, end) or g(s1 * 2, s2, p + 1, end) or g(s1, s2 * 2, p + 1, end)
    else:
        return g(s1 + 1, s2, p + 1, end) and g(s1, s2 + 1, p + 1, end) and g(s1 * 2, s2, p + 1, end) and g(s1, s2 * 2, p + 1, end)

for s2 in range(1, 207):
    if g(17, s2, 0, [1]):
        print(s2)
        break
print('----------')
for s2 in range(1, 207):
    if g(17, s2, 0, [3]) and not(g(17, s2, 0, [1])):
        print(s2)

print('----------')
for s2 in range(1, 207):
    if g(17, s2, 0, [2, 4]) and not(g(17, s2, 0, [2])):
        print(s2)