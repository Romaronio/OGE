obj = {}
for i in range(20):
    s = input('введите слово:')
    obj[s] = len(s)
    for key, elem in obj.items():
        print(key, elem)