"""
Модуль: repository.py
Назначение: Функции доступа к данным (CRUD операции).
Автор: Чернышов С.А.
Дата: Декабрь 2026
"""

from database import get_connection

def get_all_applications():
    """Возвращает список всех заявок из БД"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM applications ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def add_application(student_name, room_type):
    """Добавляет новую заявку в БД и возвращает её ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO applications (student_name, room_type) VALUES (?, ?)",
        (student_name, room_type)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id

def delete_application(app_id):
    """Удаляет заявку по ID. Возвращает True, если удалено."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM applications WHERE id = ?", (app_id,))
    conn.commit()
    deleted_rows = cursor.rowcount
    conn.close()
    return deleted_rows > 0