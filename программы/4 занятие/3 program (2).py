stroka = input("введите строку:")
def kolich(stroka):
    kolvo = 0
    for elem in stroka:
        if elem == "а":
            kolvo += 1
    return kolvo
print('в строке', kolich(stroka), 'букв "а"')