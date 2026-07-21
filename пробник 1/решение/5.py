for n in range(1, 1000):
	s = bin(n)[2:]
	if n % 7 == 0:
		s = s + '01'
	else:
		s = s + bin(n // 7)[2:]
	if n % 2 == 1 and int(s, 2) <= 1300:
		print(n)
