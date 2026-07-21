Kol_vo_kanalov = 4
t = 100
B = 24_000
V = 18 * 2 ** 23
i = int(V / (Kol_vo_kanalov * B * t))
print(i)