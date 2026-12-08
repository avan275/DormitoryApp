"""
Модуль: services.py
Назначение: Бизнес-логика приложения (валидация, обработка данных).
Автор: Чернышов С.А.
Дата: Декабрь 2026
"""

import repository

def validate_application(data: dict) -> list:
    """Проверяет данные заявки. Возвращает список ошибок."""
    errors = []

    if not data.get("student_name") or len(data["student_name"].strip()) < 3:
        errors.append("Ошибка: ФИО должно содержать минимум 3 символа.")

    if not data.get("room_type"):
        errors.append("Ошибка: Не выбран тип комнаты.")

    return errors

def create_application(data: dict):
    """Создает заявку, если данные валидны. Возвращает ID или список ошибок."""
    errors = validate_application(data)
    if errors:
        return errors

    # Сохраняем в БД через репозиторий
    new_id = repository.add_application(
        student_name=data["student_name"],
        room_type=data["room_type"]
    )
    return new_id

def get_applications_list():
    """Возвращает список заявок для интерфейса"""
    return repository.get_all_applications()

def remove_application(app_id):
    """Удаляет заявку через репозиторий"""
    return repository.delete_application(app_id)