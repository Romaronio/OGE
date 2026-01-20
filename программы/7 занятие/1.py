# N = int(input())
# k = 0
# summ = 0
# if N >= 3 and N <= 10000:
# 	for i in range(N):
#           a = int(input())
#           if a <= 30000:
#               if a % 7 == 5:
#                   k += 1
#                   summ += a
# if k == 0:
#     print('NO')
# else:
#     print(summ//k)

a = int(input())
def seven(a):
	mass = []
	while a != 0:
		mass.append(a%7)
		a = a// 7
	return(mass[::-1])
print(seven(a))