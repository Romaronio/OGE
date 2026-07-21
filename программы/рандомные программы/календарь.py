def is_leap_year(year):
    """Проверяет, является ли год високосным"""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def get_day_of_week(date_str):
    """Определяет день недели по дате в формате ДД.ММ.ГГГГ"""

    try:
        # Разделяем дату на компоненты
        day, month, year = map(int, date_str.split('.'))

        # Проверяем корректность даты
        if month < 1 or month > 12:
            return "Ошибка: месяц должен быть от 1 до 12"

        # Количество дней в месяцах
        days_in_month = [31, 29 if is_leap_year(year) else 28, 31, 30, 31, 30,
                         31, 31, 30, 31, 30, 31]

        if day < 1 or day > days_in_month[month - 1]:
            return f"Ошибка: в {month} месяце {year} года не может быть {day} дней"

        # Массив для определения дня недели (алгоритм Зеллера)
        if month < 3:
            month += 12
            year -= 1

        century = year // 100
        year_of_century = year % 100

        # Формула Зеллера для расчета дня недели
        day_of_week = (day + 13 * (month + 1) // 5 + year_of_century +
                       year_of_century // 4 + century // 4 - 2 * century) % 7

        # Преобразуем числовой результат в название дня недели
        days = ["Воскресенье", "Понедельник", "Вторник", "Среда",
                "Четверг", "Пятница", "Суббота"]

        return days[day_of_week]

    except ValueError:
        return "Ошибка: неверный формат даты. Используйте ДД.ММ.ГГГГ"
    except Exception as e:
        return f"Произошла ошибка: {e}"


def main():
    """Основная функция программы"""
    print("=== Календарь ===")
    print("Определение дня недели по дате")
    print("Формат ввода: ДД.ММ.ГГГГ (например: 15.03.2024)")
    print("Для выхода введите 'выход'")

    while True:
        date_input = input("\nВведите дату: ").strip()

        if date_input.lower() in ['выход', 'exit', 'quit']:
            print("До свидания!")
            break

        if not date_input:
            continue

        result = get_day_of_week(date_input)
        print(f"Результат: {result}")


# Альтернативная версия с использованием datetime (более простая)
def get_day_of_week_simple(date_str):
    """Определяет день недели с использованием модуля datetime"""
    from datetime import datetime

    try:
        date_obj = datetime.strptime(date_str, '%d.%m.%Y')
        days = ["Понедельник", "Вторник", "Среда", "Четверг",
                "Пятница", "Суббота", "Воскресенье"]
        return days[date_obj.weekday()]
    except ValueError:
        return "Ошибка: неверный формат даты или некорректная дата"


if __name__ == "__main__":
    # Можно выбрать любую версию:

    # Версия с ручной реализацией (показывает работу с високосными годами)
    main()

    # Или использовать упрощенную версию:
    # date_input = input("Введите дату в формате ДД.ММ.ГГГГ: ")
    # print(f"День недели: {get_day_of_week_simple(date_input)}")
