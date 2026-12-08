import tkinter as tk
from tkinter import messagebox
import threading

from api_service import (
    get_users,
    ApiHttpError,
    ApiNetworkError
)


class UserDirectoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Довідник користувачів")
        self.root.geometry("650x480")
        self.root.resizable(False, False)

        self.users = []

        # Заголовок
        title = tk.Label(
            root,
            text="Довідник користувачів",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=15)

        # Кнопка завантаження
        self.load_button = tk.Button(
            root,
            text="Завантажити користувачів",
            font=("Arial", 11),
            command=self.load_users
        )
        self.load_button.pack(pady=5)

        # Лічильник
        self.count_label = tk.Label(
            root,
            text="Отримано користувачів: 0",
            font=("Arial", 10)
        )
        self.count_label.pack(pady=5)

        # Основна область
        content = tk.Frame(root)
        content.pack(pady=15, padx=20, fill="both", expand=True)

        # Список користувачів
        list_frame = tk.Frame(content)
        list_frame.pack(side="left", padx=10)

        tk.Label(
            list_frame,
            text="Список користувачів",
            font=("Arial", 11, "bold")
        ).pack(pady=5)

        self.user_list = tk.Listbox(
            list_frame,
            width=28,
            height=14,
            font=("Arial", 10)
        )
        self.user_list.pack()

        self.user_list.bind(
            "<<ListboxSelect>>",
            self.show_user
        )

        # Інформація про користувача
        info_frame = tk.LabelFrame(
            content,
            text="Дані користувача",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=15
        )
        info_frame.pack(side="right", fill="both", expand=True)

        tk.Label(info_frame, text="Ім'я:").pack(anchor="w")

        self.name_label = tk.Label(
            info_frame,
            text="-",
            font=("Arial", 10),
            wraplength=230
        )
        self.name_label.pack(anchor="w", pady=5)

        tk.Label(info_frame, text="Email:").pack(anchor="w")

        self.email_label = tk.Label(
            info_frame,
            text="-",
            font=("Arial", 10),
            wraplength=230
        )
        self.email_label.pack(anchor="w", pady=5)

        tk.Label(info_frame, text="Місто:").pack(anchor="w")

        self.city_label = tk.Label(
            info_frame,
            text="-",
            font=("Arial", 10)
        )
        self.city_label.pack(anchor="w", pady=5)

        # Статус програми
        self.status_label = tk.Label(
            root,
            text="Очікування завантаження...",
            font=("Arial", 9),
            fg="gray"
        )
        self.status_label.pack(pady=10)

    # Початок завантаження
    def load_users(self):
        self.load_button.config(state="disabled")

        self.status_label.config(
            text="Статус: Завантаження...",
            fg="blue"
        )

        self.users = []
        self.user_list.delete(0, tk.END)

        self.count_label.config(
            text="Отримано користувачів: 0"
        )

        self.name_label.config(text="-")
        self.email_label.config(text="-")
        self.city_label.config(text="-")

        thread = threading.Thread(
            target=self.download_users,
            daemon=True
        )
        thread.start()

    # Завантаження у фоновому потоці
    def download_users(self):
        try:
            users = get_users()

            self.root.after(
                0,
                lambda: self.on_success(users)
            )

        except (ApiHttpError, ApiNetworkError) as error:
            error_message = str(error)

            self.root.after(
                0,
                lambda msg=error_message: self.on_error(msg)
            )

        except Exception:
            self.root.after(
                0,
                lambda: self.on_error(
                    "Виникла непередбачена помилка під час завантаження."
                )
            )

    # Успішне завантаження
    def on_success(self, users):
        self.users = users

        self.user_list.delete(0, tk.END)

        for user in self.users:
            self.user_list.insert(tk.END, user.name)

        self.count_label.config(
            text=f"Отримано користувачів: {len(self.users)}"
        )

        self.status_label.config(
            text="Статус: Дані успішно завантажено.",
            fg="green"
        )

        self.load_button.config(state="normal")

        if self.users:
            self.user_list.selection_set(0)
            self.show_user()

    # Обробка помилок
    def on_error(self, error):
        self.load_button.config(state="normal")

        self.status_label.config(
            text="Статус: Помилка завантаження.",
            fg="red"
        )

        messagebox.showerror(
            "Помилка завантаження",
            error
        )

    # Відображення вибраного користувача
    def show_user(self, event=None):
        selection = self.user_list.curselection()

        if not selection:
            return

        index = selection[0]
        user = self.users[index]

        self.name_label.config(text=user.name)
        self.email_label.config(text=user.email)
        self.city_label.config(text=user.city)


# Запуск програми
if __name__ == "__main__":
    root = tk.Tk()
    app = UserDirectoryApp(root)
    root.mainloop()
