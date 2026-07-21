k_sim_ser = 123
kol_vo_ind = 65_536
for i in range(1, 100):
    if k_sim_ser * i * kol_vo_ind > 13.5 * 2 ** 23:
        print(i)