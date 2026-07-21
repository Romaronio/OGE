f = open('9.txt')
k = 0
for s in f:
    s = [int(s) for s in s.split()]
    povt = [i for i in s if s.count(i) == 2]
    nepovt = [i for i in s if s.count(i) == 1]
    if max(s) < sum(s) - max(s):
        if len(povt) == 2 and len(nepovt) == 2:
            k += 1
print(k)

