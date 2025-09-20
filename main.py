from datetime import datetime
from application.salary import calculate_salary
from application.db.people import get_employees
from application.report import generate_salary_report


def main():

    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Текущая дата и время: {current_date}")
    print("-" * 40)

    print("Вызов функции calculate_salary:")
    calculate_salary()
    print("-" * 40)

    print("Вызов функции get_employees:")
    get_employees()
    print("-" * 40)

    print("Генерация отчета:")
    generate_salary_report()
    print("-" * 40)

    print("Программа завершена успешно!")


if __name__ == '__main__':
    main()