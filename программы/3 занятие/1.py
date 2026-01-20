x = input("Enter a stroka ")
y = input("Enter a stroka ")
z = input("Enter a stroka ")

def slovo(x,y,z):
    m = max(x,y,z, key=len)
    return m

print(slovo(x,y,z))

