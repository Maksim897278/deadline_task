from datetime import datetime

def deadline_score(pass_date: str, deadline_date: str) -> int:
    """
    Определяет количество баллов за работу с учётом просрочки.

    pass_date: дата фактической сдачи работы.
    deadline_date: установленная дата дедлайна.

    Возвращает количество баллов от 0 до 5.
    """

    date_format = "%d.%m.%Y"

    pass_date = datetime.strptime(pass_date, date_format)
    deadline_date = datetime.strptime(deadline_date, date_format)

    if pass_date <= deadline_date:
        return 5

    days_late = (pass_date - deadline_date).days
    weeks_late = days_late // 7

    return max(0, 5 - weeks_late)


def main():
    deadline = input("Введите дату дедлайна (ДД.ММ.ГГГГ): ")

    try:
        # Проверяем корректность даты дедлайна
        datetime.strptime(deadline, "%d.%m.%Y")

        # Проверяем работу первой функции
        pass_date = input("Введите дату сдачи работы: ")

        score = deadline_score(pass_date, deadline)

        print(f"\nКоличество полученных баллов: {score}")

    except ValueError as error:
        print(f"Ошибка ввода: {error}")


if __name__ == "__main__":
    main()
