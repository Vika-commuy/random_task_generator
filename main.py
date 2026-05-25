self.history.append(chosen.copy())
        self.save_history()
        self.update_history_display()

    def add_task(self):
        task_text = self.new_task_entry.get().strip()
        task_type = self.new_type_combo.get()

        if not task_text:
            messagebox.showerror("Ошибка", "Название задачи не может быть пустым!")
            return

        for task in self.tasks:
            if task["text"].lower() == task_text.lower():
                messagebox.showwarning("Предупреждение", "Такая задача уже существует!")
                return

        new_task = {"text": task_text, "type": task_type}
        self.tasks.append(new_task)
        self.new_task_entry.delete(0, tk.END)

        messagebox.showinfo("Успех", f"Задача '{task_text}' добавлена в список!")

    def update_history_display(self):
        self.history_listbox.delete(0, tk.END)
        filter_type = self.filter_var.get()

        if not self.history:
            self.history_listbox.insert(tk.END, "История пуста. Сгенерируйте первую задачу!")
            return

        for idx, task in enumerate(self.history, start=1):
            if filter_type == "все" or task["type"] == filter_type:
                self.history_listbox.insert(tk.END, f"{idx:3}. {task['text']} [{task['type']}]")

    def clear_history(self):
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите очистить всю историю?"):
            self.history = []
            self.save_history()
            self.update_history_display()
            messagebox.showinfo("История очищена", "Вся история успешно удалена!")

    def save_history(self):
        try:
            with open(HISTORY_FILE, "w", encoding="utf-8") as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Ошибка сохранения истории: {e}")

    def load_history(self):
        if os.path.exists(HISTORY_FILE):
            try:
                with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                    self.history = json.load(f)
            except Exception as e:
                print(f"Ошибка загрузки истории: {e}")
                self.history = []
        else:
            self.history = []

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskGeneratorApp(root)
    root.mainloop()