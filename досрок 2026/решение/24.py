f = open('../24_28765.txt')
s = f.readline()
k = 0
N = 0
ind_BC = []
for i in range(len(s)):
    if s[i:i+2] == 'BC':
        ind_BC.append(i)

mas_c = []
for i in range(len(ind_BC) - 181):
    c = ind_BC[i + 181] - ind_BC[i]
    mas_c.append(c)
print(max(mas_c))