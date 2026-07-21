f = open('9.txt')
k = 0
for s in f:
    mas = [int(s) for s in s.split()]
    if max(mas) < (sum(mas) - max(mas)):
        if mas[0] + mas[1] != mas[2] + mas[3] and mas[0] + mas[3] != mas[1] + mas[2] and mas[0] + mas[2] != mas[1] + mas[3]:
            k += 1

print(k)