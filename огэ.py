s = 1
k = 0
while s != 0:
    s = int(input())
    if 9 < s < 100:
        if s % 8 == 0:
            k += s
print(k)