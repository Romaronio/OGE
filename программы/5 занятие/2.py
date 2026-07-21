def simple_todo_list():
    task = []
    while True:
        print('')
        print("Выберите задачу")
        print("1 вывести задачи")
        print("2 создать задачу")
        print("3 удалить задачу")
        print("4 очистить список")
        choose=int(input('выберите опцию:'))
        if choose == 1:
            def printing(task):
                if len(task) == 0:
                    print('список задач пуст')
                else:
                    k=0
                    for elem in task:
                        k+=1
                        print(k,elem)

            printing(task)

        elif choose == 2:
            def adding(task):
                zadacha=input('введите задачу:')
                task.append(zadacha)
                print('задача добавлена')
            adding(task)

        elif choose == 3:
            def removing(task):
                print(f'введите номер задачи от 1 до {len(task)}: ')
                nomer=int(input())
                toremove = task[nomer-1]
                task.remove(task[nomer - 1])
                print(f'задача {toremove} удалена')
            removing(task)
        elif choose == 4:
            def global_clearing(task):
                print('вы точно хотите очистить список (если да, то введите: yes, если нет, то введите: no)')
                vibor=input()
                if vibor == 'yes':
                    print(f'список из {len(task)} очищен')
                    task.clear()
                    print('список очищен')
                else:
                    print('все осталось')
            global_clearing(task)
simple_todo_list()