from datetime import datetime
from application.salary import *
from application.db.people import *


def main():

    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Текущая дата и время (dirty import): {current_date}")
    print("-" * 50)

    print("Вызов функций через * import:")
    calculate_salary()
    print("-" * 30)
    get_employees()


if __name__ == '__main__':
    main()