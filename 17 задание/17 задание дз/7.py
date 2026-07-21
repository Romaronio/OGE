mas = [int(x) for x in open(r'C:\Users\spiri\Desktop\егэ материалы\17 задание\17 задание дз\7.txt')]
res = []
okan = [int(x) for x in mas if x % 10 == 5]
for i in range(len(mas) - 2):
	if (len(str(mas[i])) == 5 and len(str(mas[i + 1])) == 5 and len(str(mas[i + 2])) != 5) or (len(str(mas[i])) == 5 and len(str(mas[i + 1])) != 5 and len(str(mas[i + 2])) == 5) or (len(str(mas[i])) != 5 and len(str(mas[i + 1])) == 5 and len(str(mas[i + 2])) == 5):
		if mas[i] + mas[i + 1] + mas[i + 2] > max(okan):
			res.append(mas[i] + mas[i + 1] + mas[i + 2])
print(len(res), max(res))
