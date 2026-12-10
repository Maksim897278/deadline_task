def main():

    try:
        # Проверяем корректность даты дедлайна
        datetime.strptime(deadline, "%d.%m.%Y")

        # Проверяем работу первой функции
        pass_date = input("Введите дату сдачи работы: ")

    except ValueError as error:
        print(f"Ошибка ввода: {error}")


if __name__ == "__main__":
    main()
