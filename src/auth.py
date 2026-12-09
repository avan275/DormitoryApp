"""
Модуль: auth.py
Назначение: Аутентификация и авторизация пользователей.
Автор: Чернышов С.А.
"""

import hashlib
from database import get_connection
from models import User

# Собственное исключение для неверного входа
class InvalidCredentialsError(Exception):
    """Собственное исключение для неверных учетных данных"""
    pass

# Счетчик неудачных попыток
failed_attempts = 0
MAX_ATTEMPTS = 3


def hash_password(password: str) -> str:
    """Хэширует пароль в SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()


def authenticate(login: str, password: str) -> User or None:
    """Проверяет логин и пароль. Возвращает объект User или None."""
    global failed_attempts

    # Если попытки закончились — выбрасываем СВОЕ исключение
    if failed_attempts >= MAX_ATTEMPTS:
        raise InvalidCredentialsError("Слишком много неудачных попыток. Выход из программы.")

    if not login or not password:
        print("Ошибка: Введите логин и пароль.")
        return None

    if len(password) < 6:
        print("Неверный логин или пароль (пароль слишком короткий).")
        failed_attempts += 1
        return None

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE login = ?", (login,))
    row = cursor.fetchone()
    conn.close()

    if row:
        input_hash = hash_password(password)
        if input_hash == row['password_hash']:
            failed_attempts = 0  # Сбрасываем счетчик при успехе
            return User(row['id'], row['login'], row['role'])

    # Если не совпало — увеличиваем счетчик
    failed_attempts += 1
    print(f"Неверный логин или пароль. Попытка {failed_attempts} из {MAX_ATTEMPTS}")
    return None