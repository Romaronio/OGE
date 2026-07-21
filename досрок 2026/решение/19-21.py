def g(s1, s2, p, end):
    if s1 + s2 >= 65 and p in end:
        return True
    if s1 + s2 >= 65 and p not in end:
        return False

    if p > max(end):
        return False

    if (p + 1) % 2 == end[0] % 2:
        return g(s1 + 1, s2, p + 1, end) or g(s1, s2 + 1, p + 1, end) or g(s1 * 3, s2, p + 1, end) or g(s1, s2 * 3, p + 1, end)

    else:
        return g(s1 + 1, s2, p + 1, end) and g(s1, s2 + 1, p + 1, end) and g(s1 * 3, s2, p + 1, end) and g(s1, s2 * 3, p + 1, end)


# for s in range(1, 59):
#     if g(6, s, 0, [2]):
#         print(s)
#
#
# for s in range(1, 59):
#     if g(6, s, 0, [3]):
#         print(s)

for s in range(1, 59):
    if g(6, s, 0, [2, 4]) and not(g(6, s, 0, [2])):
        print(s)