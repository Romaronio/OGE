str = ''
x = int(input('введите количество единиц:'))
for i in range(x):
    str += '1'
    while '11111' in str or '888' in str:
        if '11111' in str:
            str = str.replace ('11111', '88')
        else:
            str = str.replace('888', '8')
print(str)
