def g(s, p, end):
    if s <= 15:
        return p in end
    if p > max(end):
        return False
    h = [g(s - 3, p + 1, end), g(s - 8, p + 1, end), g(s // 3, p + 1, end)]
    return any(h) if ((p + 1) % 2) == (end[0] % 2) else all(h)

print([s for s in range(300, 15, -1) if g(s, 0, [2])])
print([s for s in range(300, 15, -1) if not(g(s, 0, [1])) and g(s, 0, [3])])
print([s for s in range(300, 15, -1) if not(g(s, 0, [2])) and g(s, 0, [2, 4])])