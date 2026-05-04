import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

class TrainingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Training Planner - Денис Чумаков")
        self.root.geometry("600x400")
        self.file_name = "data.json"
        
        # Данные
        self.trainings = self.load_data()

        # Форма ввода
        frame = tk.Frame(root, padx=10, pady=10)
        frame.pack(fill="x")

        tk.Label(frame, text="Дата (ДД.ММ.ГГГГ):").grid(row=0, column=0)
        self.date_entry = tk.Entry(frame)
        self.date_entry.grid(row=0, column=1)

        tk.Label(frame, text="Тип:").grid(row=0, column=2)
        self.type_entry = tk.Entry(frame)
        self.type_entry.grid(row=0, column=3)

        tk.Label(frame, text="Мин:").grid(row=1, column=0)
        self.dur_entry = tk.Entry(frame)
        self.dur_entry.grid(row=1, column=1)

        tk.Button(frame, text="Добавить тренировку", command=self.add_item).grid(row=1, column=2, columnspan=2, sticky="we")

        # Поиск/Фильтр
        filter_frame = tk.Frame(root, padx=10)
        filter_frame.pack(fill="x")
        tk.Label(filter_frame, text="Фильтр (тип/дата):").pack(side="left")
        self.search_entry = tk.Entry(filter_frame)
        self.search_entry.pack(side="left", fill="x", expand=True)
        self.search_entry.bind("<KeyRelease>", lambda e: self.update_table())

        # Таблица
        self.tree = ttk.Treeview(root, columns=("D", "T", "L"), show="headings")
        self.tree.heading("D", text="Дата")
        self.tree.heading("T", text="Тип")
        self.tree.heading("L", text="Длительность")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.update_table()

    def load_data(self):
        if os.path.exists(self.file_name):
            with open(self.file_name, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def save_data(self):
        with open(self.file_name, "w", encoding="utf-8") as f:
            json.dump(self.trainings, f, ensure_ascii=False, indent=4)

    def add_item(self):
        d, t, l = self.date_entry.get(), self.type_entry.get(), self.dur_entry.get()
        try:
            datetime.strptime(d, "%d.%m.%Y")
            if int(l) <= 0: raise ValueError
            self.trainings.append({"date": d, "type": t, "duration": l})
            self.save_data()
            self.update_table()
        except:
            messagebox.showerror("Ошибка", "Проверьте дату (ДД.ММ.ГГГГ) и длительность (>0)")

    def update_table(self):
        self.tree.delete(*self.tree.get_children())
        query = self.search_entry.get().lower()
        for item in self.trainings:
            if query in item["type"].lower() or query in item["date"]:
                self.tree.insert("", "end", values=(item["date"], item["type"], item["duration"]))

if __name__ == "__main__":
    root = tk.Tk()
    app = TrainingApp(root)
    root.mainloop()
