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
    
    if days_late <= 0:
        return 5
    elif days_late <= 7:
        return 4
    elif days_late <= 14:
        return 3
    elif days_late <= 21:
        return 2
    elif days_late <= 28:
        return 1
    else:
        return 0

def late_list(grades: dict, deadline_date: str) -> List[str]:
    """
    Возвращает фамилии студентов, сдавших работу позже дедлайна.

    grades: словарь, где ключи — фамилии, значения — даты сдачи.
    deadline_date: установленная дата дедлайна.

    Возвращает отсортированный по алфавиту список фамилий.
    """

    date_format = "%d.%m.%Y"
    deadline = datetime.strptime(deadline_date, date_format)

    late_students = []

    for surname, pass_date in grades.items():
        student_date = datetime.strptime(pass_date, date_format)

        if student_date > deadline:
            late_students.append(surname)

    late_students.sort()

    return late_students

def main():

    deadline = input("Введите дату дедлайна (ДД.ММ.ГГГГ): ")

    try:
        # Проверяем корректность даты дедлайна
        datetime.strptime(deadline, "%d.%m.%Y")

        # Проверяем работу первой функции
        pass_date = input("Введите дату сдачи работы: ")

        score = deadline_score(pass_date, deadline)

        print(f"\nКоличество полученных баллов: {score}")

        # Вводим данные о студентах
        grades = {}
        count = int(input("\nВведите количество студентов: "))

        for i in range(count):
            surname = input(f"Введите фамилию студента №{i + 1}: ")
            date = input("Введите дату сдачи работы: ")

            grades[surname] = date

        # Проверяем работу второй функции
        late_students = late_list(grades, deadline)

        print("\nСтуденты, сдавшие работу позже дедлайна:")

        if len(late_students) > 0:
            for surname in late_students:
                print(surname)
        else:
            print("Все студенты сдали работу вовремя.")

        print(f"\nВсего опоздавших студентов: {len(late_students)}")

    except ValueError as error:
        print(f"Ошибка ввода: {error}")


if __name__ == "__main__":
    main()
