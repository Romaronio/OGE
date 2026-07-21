print('M E O W')
for m in range(2):
	for e in range(2):
		for o in range(2):
			for w in range(2):
				if ((m <= e) or (o == e) and w) == 0:
					print(m, e, o, w)