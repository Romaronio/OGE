def game(s, p, end):
    if s >= 36:
        return p in end
    if p > max(end):
        return False
    h = [game(s + 1, p + 1, end), game(s + 2, p + 1, end), game(s * 2, p + 1, end)]
    if ((p + 1) % 2) == (end[0] % 2):
        return h[0] or h[1] or h[2]
    if ((p + 1) % 2) != (end[0] % 2):
        return h[0] or h[1] or h[2]

for s in range(1, 36):
    if game(s, 0, [2]):
        print('19', s)
        print('---------')

for s in range(1, 36):
    if game(s, 0, [3]):
        print('20', s)
print('---------')

for s in range(1, 36):
    if game(s, 0, [2, 4]):
        print('20', s)
print('---------')


