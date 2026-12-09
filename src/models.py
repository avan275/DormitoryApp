"""
Модуль: models.py
Назначение: Описание классов сущностей (структуры данных).
Автор: Чернышов С.А.
Дата: Декабрь 2026
"""

class Application:
    def __init__(self, app_id, student_name, room_type, app_date, status="В очереди"):
        self.app_id = app_id
        self.student_name = student_name
        self.room_type = room_type
        self.app_date = app_date
        self.status = status

    def __str__(self):
        return f"Заявка №{self.app_id} | {self.student_name} | {self.room_type} | {self.status} | {self.app_date}"


class User:
    def __init__(self, user_id, login, role):
        self.id = user_id
        self.login = login
        self.role = role

    def __str__(self):
        return f"User: {self.login} | Role: {self.role}"