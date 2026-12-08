"""
Модуль: ui.py
Назначение: Пользовательский интерфейс (консольное меню).
Автор: Чернышов С.А.
Дата: Декабрь 2026
"""

import services

def show_menu():
    """Главное меню приложения"""
    while True:
        print("\n--- МЕНЮ УЧЁТА ЗАЯВОК ---")
        print("1. Показать все заявки")
        print("2. Добавить новую заявку")
        print("3. Удалить заявку")
        print("4. Выход")

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            print("\n--- СПИСОК ЗАЯВОК ---")
            apps = services.get_applications_list()
            if not apps:
                print("Заявок пока нет.")
            for app in apps:
                print(f"ID: {app['id']} | Студент: {app['student_name']} | Комната: {app['room_type']} | Статус: {app['status']} | Дата: {app['app_date']}")

        elif choice == "2":
            print("\n--- НОВАЯ ЗАЯВКА ---")
            name = input("Введите ФИО студента: ")
            room = input("Введите тип комнаты (1-местная, 2-местная): ")

            result = services.create_application({"student_name": name, "room_type": room})

            if isinstance(result, list):
                print("\nИСПРАВЬТЕ ОШИБКИ:")
                for err in result:
                    print(f"- {err}")
            else:
                print(f"\nУспех! Заявка добавлена в базу данных. Присвоен ID: {result}")

        elif choice == "3":
            print("\n--- УДАЛЕНИЕ ---")
            idx = input("Введите ID заявки для удаления: ")
            if idx.isdigit():
                confirm = input("Вы уверены? (да/нет): ")
                if confirm.lower() == "да":
                    if services.remove_application(int(idx)):
                        print("Заявка удалена из базы данных.")
                    else:
                        print("Заявка с таким ID не найдена.")
                else:
                    print("Удаление отменено.")
            else:
                print("Ошибка ввода: ID должен быть числом.")

        elif choice == "4":
            print("Выход из программы...")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")