"""
Модуль: ui.py
Назначение: Пользовательский интерфейс (консольное меню).
Автор: Чернышов С.А.
Дата: Декабрь 2026
"""
import services

fake_db = []


def show_menu():
    while True:
        print("\n--- МЕНЮ УЧЁТА ЗАЯВОК ---")
        print("1. Показать все заявки")
        print("2. Добавить новую заявку")
        print("3. Удалить заявку")
        print("4. Выход")

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            print("\n--- СПИСОК ЗАЯВОК ---")
            if not fake_db:
                print("Заявок пока нет.")
            for i, app in enumerate(fake_db, 1):
                print(f"{i}. {app}")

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
                fake_db.append(result)
                print(f"\nУспех! Заявка от {name} добавлена.")

        elif choice == "3":
            print("\n--- УДАЛЕНИЕ ---")
            idx = input("Введите номер заявки для удаления: ")
            if idx.isdigit() and 0 < int(idx) <= len(fake_db):
                confirm = input("Вы уверены? (да/нет): ")
                if confirm.lower() == "да":
                    del fake_db[int(idx) - 1]
                    print("Заявка удалена.")
                else:
                    print("Удаление отменено.")
            else:
                print("Заявка с таким номером не найдена.")

        elif choice == "4":
            print("Выход из программы...")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")