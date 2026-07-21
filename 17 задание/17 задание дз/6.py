mas = [int(x) for x in open(r'C:\Users\spiri\Desktop\егэ материалы\17 задание\17 задание дз\6.txt')]
res = []
okan = [i for i in mas if abs(i % 100) == 50]
for i in range(len(mas) - 2):
	if 10000 <= abs(mas[i]) <= 99999 and 10000 <= abs(mas[i + 1]) <= 99999 and 10000 <= abs(mas[i + 2]) <= 99999:
		if mas[i] != mas[i + 1] and mas[i + 1] != mas[i + 2] and mas[i] != mas[i + 2]:
			if mas[i] + mas[i + 1] + mas[i + 2] <= max(okan):
				res.append(mas[i] + mas[i + 1] + mas[i + 2])
print(len(res), max(res))


