def f(start, end, k):
    if start == 30 or start == 42:
        k += 1
    if start < end:
        return 0
    if start == end:
        return k == 1 or k == 2
    if start > end:
        return f(start - 3, end, k) + f(start - 4, end, k) + f(start // 2, end, k)
print(f(78, 2, 0))