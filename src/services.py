"""
Модуль: services.py
Назначение: Бизнес-логика приложения.
"""

import auth
import repository


def validate_application(data: dict) -> list:
    errors = []
    if not data.get("student_name") or len(data["student_name"].strip()) < 3:
        errors.append("Ошибка: ФИО должно содержать минимум 3 символа.")
    if not data.get("room_type"):
        errors.append("Ошибка: Не выбран тип комнаты.")
    return errors


def create_application(data: dict):
    errors = validate_application(data)
    if errors:
        return errors
    new_id = repository.add_application(
        student_name=data["student_name"],
        room_type=data["room_type"]
    )
    return new_id


def get_applications_list():
    return repository.get_all_applications()


def remove_application(app_id):
    return repository.delete_application(app_id)


def change_password(user_login, old_password, new_password):
    conn = auth.get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE login = ?", (user_login,))
    row = cursor.fetchone()

    if not row or row['password_hash'] != auth.hash_password(old_password):
        conn.close()
        return "Неверный текущий пароль."

    if len(new_password) < 6:
        conn.close()
        return "Пароль должен быть не менее 6 символов."

    new_hash = auth.hash_password(new_password)
    cursor.execute("UPDATE users SET password_hash = ? WHERE login = ?", (new_hash, user_login))
    conn.commit()
    conn.close()
    return None