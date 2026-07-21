text = input("Enter a string: ")
maximum = 0
def count_mas_text(mas, slovo):
    return mas.count(slovo) 

mas = text.split()
for slovo in mas:
    if count_mas_text(mas, slovo) > maximum:
        maximum = count_mas_text(mas, slovo)
        print(len(mas), slovo, maximum)