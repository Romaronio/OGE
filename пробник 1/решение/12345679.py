for n in range(1000):
	print(n)
	r = bin(n)[2:]
	if n % 3 == 0:
		r = r + r[-2:]
	else:
		r = r + bin((n % 3) * 3)[2:]
	if int(r, 2) >= 195:
		print(int(r, 2))