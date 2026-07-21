f = open('5.txt')
mas = []
for s in f:
	mas.append(int(s))
res = []
for i in range(len(mas) - 1):
	for x in range(1000):
		if mas[i] ** 0.5 == x or mas[i + 1] ** 0.5 == x:
			res.append(mas[i] + mas[i + 1])
print(max(res), len(res))
