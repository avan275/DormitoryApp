"""
Модуль: services.py
Назначение: Бизнес-логика приложения (валидация, обработка данных).
Автор: Чернышов С.А.
Дата: Декабрь 2026
"""
from models import Application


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

    new_app = Application(
        student_name=data["student_name"],
        room_type=data["room_type"]
    )
    return new_app