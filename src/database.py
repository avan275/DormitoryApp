"""
Модуль: database.py
Назначение: Подключение к базе данных SQLite и создание таблиц.
Автор: Чернышов С.А.
Дата: Декабрь 2026
"""

import sqlite3
import hashlib

DB_NAME = "dormitory.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Таблица заявок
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

    # Таблица пользователей
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            login TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user'
        )
    ''')

    # Создаем администратора и пользователя по умолчанию
    cursor.execute("SELECT * FROM users WHERE login = 'admin'")
    if not cursor.fetchone():
        admin_hash = hashlib.sha256("admin123".encode()).hexdigest()
        cursor.execute("INSERT INTO users (login, password_hash, role) VALUES (?, ?, ?)", ('admin', admin_hash, 'admin'))

        user_hash = hashlib.sha256("user123".encode()).hexdigest()
        cursor.execute("INSERT INTO users (login, password_hash, role) VALUES (?, ?, ?)", ('user', user_hash, 'user'))

    conn.commit()
    conn.close()
    print("База данных инициализирована (таблицы applications и users).")