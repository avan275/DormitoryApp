"""
Модуль: ui.py
Назначение: Графический интерфейс (Tkinter) для системы учёта заявок.
Автор: Чернышов С.А.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import services
import auth
import logging

class ApplicationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Учёт заявок в общежитии")
        self.root.geometry("700x500")
        self.current_user = None

        # Контейнер для экранов
        self.container = tk.Frame(self.root)
        self.container.pack(fill="both", expand=True)

        self.show_login_screen()

    def clear_screen(self):
        """Очищает контейнер перед показом нового экрана"""
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_login_screen(self):
        """Экран входа в систему"""
        self.current_user = None
        self.clear_screen()

        frame = tk.Frame(self.container, padx=50, pady=50)
        frame.pack(expand=True)

        tk.Label(frame, text="Вход в систему", font=("Arial", 20, "bold")).pack(pady=20)

        tk.Label(frame, text="Логин:").pack(anchor="w")
        self.entry_login = tk.Entry(frame, width=30)
        self.entry_login.pack(pady=5)

        tk.Label(frame, text="Пароль:").pack(anchor="w")
        self.entry_pass = tk.Entry(frame, width=30, show="*")
        self.entry_pass.pack(pady=5)

        tk.Button(frame, text="Войти", command=self.login, bg="#1976D2", fg="white", width=20).pack(pady=20)

        # Обработка нажатия Enter
        self.root.bind('<Return>', lambda event: self.login())

    def login(self):
        """Обработка входа"""
        login = self.entry_login.get()
        password = self.entry_pass.get()

        try:
            user = auth.authenticate(login, password)
            if user:
                self.current_user = user
                self.show_main_menu()
            else:
                if auth.failed_attempts >= auth.MAX_ATTEMPTS:
                    logging.error(f"Блокировка: превышено число попыток для {login}")
                    messagebox.showerror("Блокировка", "Слишком много неудачных попыток. Программа закрывается.")
                    self.root.destroy()
                else:
                    logging.error(f"Неудачная попытка входа: логин={login}")
                    messagebox.showerror("Ошибка", "Неверный логин или пароль.")
                    self.entry_login.delete(0, tk.END)
                    self.entry_pass.delete(0, tk.END)
        except auth.InvalidCredentialsError as e:
            # Ловим НАШЕ собственное исключение
            logging.error(f"Собственное исключение: {e}")
            messagebox.showerror("Блокировка", str(e))
            self.root.destroy()
        except Exception as e:
            logging.error(f"Системная ошибка при входе: {e}")
            messagebox.showerror("Ошибка", f"Произошла системная ошибка: {e}")


    def show_main_menu(self):
        """Главное меню после входа"""
        self.clear_screen()

        # Шапка
        header = tk.Frame(self.container, bg="#1976D2", height=50)
        header.pack(fill="x")

        tk.Label(header, text=f"Пользователь: {self.current_user.login} ({self.current_user.role})",
                 bg="#1976D2", fg="white", font=("Arial", 12)).pack(side="left", padx=10, pady=10)

        tk.Button(header, text="Выйти", command=self.show_login_screen).pack(side="right", padx=10, pady=10)

        # Основная область
        main_frame = tk.Frame(self.container, padx=20, pady=20)
        main_frame.pack(fill="both", expand=True)

        # Таблица заявок
        columns = ("id", "student", "room", "date", "status")
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings", height=15)

        self.tree.heading("id", text="ID")
        self.tree.heading("student", text="Студент")
        self.tree.heading("room", text="Комната")
        self.tree.heading("date", text="Дата")
        self.tree.heading("status", text="Статус")

        self.tree.column("id", width=50)
        self.tree.column("student", width=250)
        self.tree.column("room", width=150)
        self.tree.column("date", width=100)
        self.tree.column("status", width=120)

        self.tree.pack(fill="both", expand=True)

        # Кнопки действий
        btn_frame = tk.Frame(self.container)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Обновить список", command=self.load_applications).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Добавить заявку", command=self.add_application_window).pack(side="left", padx=5)

        # Кнопка удаления только для админа
        if self.current_user.role == 'admin':
            tk.Button(btn_frame, text="Удалить заявку", command=self.delete_application, bg="#D32F2F", fg="white").pack(side="left", padx=5)

        # Загружаем данные
        self.load_applications()

    def load_applications(self):
        """Загружает список заявок из БД"""
        # Очищаем таблицу
        for row in self.tree.get_children():
            self.tree.delete(row)

        apps = services.get_applications_list()
        for app in apps:
            self.tree.insert("", "end", values=(app['id'], app['student_name'], app['room_type'], app['app_date'], app['status']))

    def add_application_window(self):
        """Окно добавления новой заявки"""
        win = tk.Toplevel(self.root)
        win.title("Новая заявка")
        win.geometry("400x300")
        win.grab_set()

        tk.Label(win, text="ФИО студента:").pack(pady=5)
        entry_name = tk.Entry(win, width=40)
        entry_name.pack()

        tk.Label(win, text="Тип комнаты:").pack(pady=5)
        combo_room = ttk.Combobox(win, values=["1-местная", "2-местная", "3-местная"])
        combo_room.pack()

        def save():
            name = entry_name.get()
            room = combo_room.get()

            result = services.create_application({"student_name": name, "room_type": room})

            if isinstance(result, list):
                messagebox.showerror("Ошибка валидации", "\n".join(result))
            else:
                messagebox.showinfo("Успех", f"Заявка добавлена. ID: {result}")
                win.destroy()
                self.load_applications()

        tk.Button(win, text="Сохранить", command=save, bg="#1976D2", fg="white").pack(pady=20)

    def delete_application(self):
        """Удаление выбранной заявки"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите заявку для удаления.")
            return

        item = self.tree.item(selected[0])
        app_id = item['values'][0]

        confirm = messagebox.askyesno("Подтверждение", f"Вы уверены, что хотите удалить заявку ID {app_id}?")
        if confirm:
            try:
                # Пытаемся удалить (может вылететь ошибка, если ID не число)
                if services.remove_application(int(app_id)):
                    messagebox.showinfo("Успех", "Заявка удалена.")
                    self.load_applications()
                else:
                    messagebox.showerror("Ошибка", "Не удалось удалить заявку.")
            except ValueError as e:
                # Ловим ошибку преобразования в число
                messagebox.showerror("Ошибка", f"Некорректный ID: {e}")
            except Exception as e:
                # Ловим любые другие ошибки
                messagebox.showerror("Ошибка", f"Произошла ошибка: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = ApplicationApp(root)
    root.mainloop()