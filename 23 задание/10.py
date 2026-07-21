def f(start, end, k):
    if start % 2 == 0: k += 1
    if start > end:
        return 0
    if start == end: return k == 6
    if start < end:
        return f(start + 1, end, k) + f(start + 3, end, k) + f(start + 5, end, k)
print(f(3, 25, 0))
    