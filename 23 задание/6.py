def f(start, end):
    if start < end or start == 20:
        return 0
    if start == end:
        return 1
    if start > end:
        return f(start - 2, end) + f(start - 3, end) + f(int(start ** 0.5), end)
print(f(26, 3))