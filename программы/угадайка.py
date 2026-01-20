from random import *

def choose(zagadanoe_chislo):
	flag = True
	popitka = int(input('Введите кол-во попыток'))
	k = 0
	while flag:
		if popitka > k:
			chislo = int(input("Введите число: "))
			if chislo < zagadanoe_chislo:
				k += 1
				print('Вы не угдали загадоно число больше')
			elif chislo > zagadanoe_chislo:
				print('Вы не угдали загадоно число меньше')
				k += 1
			else:
				print('Вы угадали число')
				flag = False


zagadanoe_chislo = randint(0, 100)

choose(zagadanoe_chislo)