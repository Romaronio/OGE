kol_vo_sim = 115
kol_vo_nom = 65_536
ves = (13_824 * 2 ** 10) //  kol_vo_nom
print(ves)
print(216 * 15)
for i in range(1, 100):
    if (kol_vo_sim * i) // 8 >= ves:
        print(i, 2 ** 15)