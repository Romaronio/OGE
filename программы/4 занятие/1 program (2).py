x = int(input("введите число градусов цельсия:"))
def farengeyti(x):
    f = x * 1.8 + 32
    return f
print(x, "градусов цельсия =", farengeyti(x), "градусов фаренгейта")