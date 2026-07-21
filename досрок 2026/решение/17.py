f = open('17_28762.txt')
mas = [int(s) for s in f]
min_krat_23 = min([int(s) for s in mas if int(s) % 23 == 0])
kol_vo_par = []
for i in range(len(mas) - 1):
    if mas[i] % min_krat_23 == 0 or mas[i + 1] % min_krat_23 == 0:
        kol_vo_par.append(mas[i] + mas[i + 1])


print(len(kol_vo_par), max(kol_vo_par))