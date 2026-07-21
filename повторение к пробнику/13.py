F = [0] * 8000
for n in range(7999, 0, -1):
    if n > 7000:
        F[n] = n + 4
    if n <= 7000:
        F[n] = 3 * n + 5 + F[n + 3]
print(F[707] - F[716])
