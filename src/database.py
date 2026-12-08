"""
Модуль: database.py
Назначение: Подключение к базе данных SQLite и создание таблиц.
Автор: Чернышов С.А.
Дата: Декабрь 2026
"""
"""
Модуль: database.py
Назначение: Подключение к базе данных SQLite и создание таблиц.
Автор: Чернышов С.А.
Дата: Декабрь 2026
"""

import sqlite3

DB_NAME = "dormitory.db"


def get_connection():
    """Функция подключения к БД SQLite"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Функция создания таблицы сущности (SQL-скрипт)"""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            room_type TEXT NOT NULL,
            app_date DATE NOT NULL DEFAULT (DATE('now')),
            status TEXT NOT NULL DEFAULT 'В очереди',
            CHECK (length(student_name) >= 3)
        )
    ''')

    conn.commit()
    conn.close()
    print("База данных инициализирована, таблица applications создана.")