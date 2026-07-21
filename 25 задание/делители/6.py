def prost(x):
    Del = []
    for i in range(2, int(x ** 0.5) + 1):
        if x % i == 0:
            Del.append(i)
            Del.append(x // i)
    if len(Del) == 0:
        return True
    else:
        return False


for i in range(1_000_000, 1_001_000):
    Del = set()
    for x in range(2, int(i ** 0.5) + 1):
        if i % x == 0 and prost(x) and prost(i / x):
            Del.add(x)
            Del.add(i // x)
    if len(Del) > 0:
        print(i, max(Del))