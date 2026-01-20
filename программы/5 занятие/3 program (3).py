p = input('введите предложение: ')
def perevorot(p):
    s = p.split( )
    np = []
    for i in range(len(s)):
       np.append(s[len(s) - 1])
       s.remove(s[len(s) - 1])
    print(np)
perevorot(p)