numeracia = {}
key = 0
while True:
    s = input('введите слово:')
    key += 1
    numeracia[key] = s
    for key, el in numeracia.items():
        print(key, el)