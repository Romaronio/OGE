contakt = {}

def telefon():
    while True:
        print('')
        print("Выберите кому позвонить")
        print('1 псмотреть контакты')
        print("2 позвонить контакту")
        print('3 добавить контакт')
        print("3 удалить контакт")
        choose = int(input('выберите опцию:'))

        if choose == 1:
            see_contact()
        elif choose == 2:
            call()
        elif choose == 3:
            add_contact()
        elif choose == 4:
            del_contact()

def see_contact():
    for el, value in contakt.items():
        print(el, value)
        print(contakt)

def call():
    call_contact = input('Введите контакт которому надо позвонить')
    print(f'Вызывыем контакт {call_contact} по номеру {contakt[call_contact]}')
    print('вызов завершен')
def add_contact():
    nomer = input('Введите номер телефона')
    name = input('Введите имя контакта')
    if '+' == nomer[0]:
        for i in nomer[1:]:
            if i in '0123456789' and len(nomer) == 12:
                contakt[name] = nomer
    else:
        print('Введите контакт в нужном формате')

def del_contact():
    contact_del = input('Введите контакт который надо удалить')
    del contakt[contact_del]

telefon()