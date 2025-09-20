from tabulate import tabulate
from datetime import datetime


def generate_salary_report():
    """Генерация отчета по зарплате"""

    # Пример данных (БД)
    report_data = [
        ["Павлов Д.С.", "Ведущий ихтиолог", 170000, datetime(2025, 9, 13)],
        ["Решетников Ю.С.", "Главный научный сотрудник", 190000, datetime(2025, 9, 13)],
        ["Котляр О.А.", "Старший научный сотрудник", 160000, datetime(2025, 9, 13)],
        ["Привезенцев Ю.А.", "Научный сотрудник", 140000, datetime(2025, 9, 13)],
        ["Смирнов А.И.", "Младший научный сотрудник", 120000, datetime(2025, 9, 13)],
    ]

    headers = ["Сотрудник", "Должность", "Зарплата", "Дата выплаты"]

    print("\nОтчет по заработной плате:")
    print(tabulate(report_data, headers=headers, tablefmt="grid"))

    return report_data