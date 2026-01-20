print('для решения квадратного уравнения ax^2+bx+c=0:')
print('1)введите значение a:')
a=int(input())
print('2)введите значение b:')
b=int(input())
print('3)введите значение c:')
c=int(input())
D= b**2 - 4*a*c
x1=(-b+D**0.5)/(2*a)
x2=(-b-D**0.5)/(2*a)
if D<0:
    print('уравнение не имеет решений')
elif D == 0:
    print('x=', x1)
else:
    print('x1=', x1, ';','x2=',x2)