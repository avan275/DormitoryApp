"""
Модуль: main.py
Назначение: Точка входа в приложение. Инициализация БД и запуск меню.
Автор: Чернышов С.А.
Дата: Декабрь 2026
"""
from ui import show_menu
from database import init_db

if __name__ == "__main__":
    print("Запуск приложения...")
    init_db()
    show_menu()