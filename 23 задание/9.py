def f(start, end):
    if start > end:
        return 0
    if start == end:
        return 1
    if start < end and start % 2 == 0:
        return f(start + 1, end) + (f(int(start * 1.5), end))
    if start < end:
        return f(start + 1, end)
print(f(1, 20))