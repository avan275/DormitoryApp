"""
Модуль: main.py
Назначение: Точка входа в приложение. Инициализация БД и запуск GUI.
Автор: Чернышов С.А.
Дата: Декабрь 2026
"""

import tkinter as tk
import logging
from ui import ApplicationApp
from database import init_db

# Настройка логирования в файл
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

if __name__ == "__main__":
    print("Запуск приложения...")
    logging.info("Запуск приложения")
    init_db()  # Создаем таблицы в БД

    root = tk.Tk()
    app = ApplicationApp(root)
    root.mainloop()