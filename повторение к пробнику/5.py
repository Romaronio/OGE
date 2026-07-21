for n in range(3000):
    s = oct(n)[2:]
    if s[0] == '5':
        s = s.replace('1', '#')
        s = s.replace('2', '*')
        s = s.replace('#', '2')
        s = s.replace('*', '1')
        s = '11' + s
    else:
        s = s + '10'
        s = '2' + s[1:]
    if int(s, 8) < 1354:
        print(n)