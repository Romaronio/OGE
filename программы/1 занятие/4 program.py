print('введите количество бит:')
bit = int(input())
print('введите необходимую единицу измерения (байт,килобайт,мегабайт,гигабайт,терабайт):')
name = input()
x = bit / 8
if name == 'байт' or name == 'килобайт' or name == 'мегабайт' or name == 'гигабайт' or name == 'терабайт':
    if name=='байт':
        n = 0
    elif name=='килобайт':
        n = 1
    elif name=='мегабайт':
        n = 2
    elif name=='гигабайт':
        n = 3
    elif name=='терабайт':
        n = 4
    for _ in range(n):
        x = x / 1024
    print(x, name)
else:
   print('неверно введена единица измерения')