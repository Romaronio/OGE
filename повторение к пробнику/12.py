s = 7 * 5 ** 123 + 6 * 5 ** 111 - 5 * 25 ** 50 + 4 * 125 ** 30 - 3 * 5 ** 10
def five(s):
    t = ''
    while s > 0:
        t = str(s % 5) + t
        s = s // 5
    return t

print(five(s).count('4'))
