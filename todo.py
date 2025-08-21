import tkinter as tk
from tkinter import messagebox, filedialog
import os


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App")
        self.root.geometry("400x500")
        self.root.resizable(False, False)

        # Task list
        self.tasks = []

        # GUI Elements
        self.setup_gui()

        # Load tasks from file (if exists)
        self.load_tasks()

    def setup_gui(self):
        # Task Entry
        self.task_entry = tk.Entry(self.root, width=40, font=("Arial", 12))
        self.task_entry.pack(pady=10)

        # Buttons Frame
        buttons_frame = tk.Frame(self.root)
        buttons_frame.pack(pady=5)

        # Add Task Button
        add_button = tk.Button(buttons_frame, text="Add Task", command=self.add_task, bg="green", fg="white")
        add_button.grid(row=0, column=0, padx=5)

        # Delete Task Button
        delete_button = tk.Button(buttons_frame, text="Delete Task", command=self.delete_task, bg="red", fg="white")
        delete_button.grid(row=0, column=1, padx=5)

        # Save Tasks Button
        save_button = tk.Button(buttons_frame, text="Save Tasks", command=self.save_tasks, bg="blue", fg="white")
        save_button.grid(row=0, column=2, padx=5)

        # Task Listbox
        self.task_listbox = tk.Listbox(
            self.root,
            width=50,
            height=15,
            font=("Arial", 12),
            selectbackground="lightblue",
            selectmode=tk.SINGLE
        )
        self.task_listbox.pack(pady=10)

        # Bind double-click to mark as complete
        self.task_listbox.bind("<Double-Button-1>", self.mark_complete)

    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            self.tasks.append(task)
            self.update_listbox()
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter a task!")

    def delete_task(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
            del self.tasks[selected_index]
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to delete!")

    def mark_complete(self, event):
        try:
            selected_index = self.task_listbox.curselection()[0]
            task = self.tasks[selected_index]
            if not task.startswith("✓ "):
                self.tasks[selected_index] = f"✓ {task}"
            else:
                self.tasks[selected_index] = task[2:]
            self.update_listbox()
        except IndexError:
            pass

    def update_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            self.task_listbox.insert(tk.END, task)

    def save_tasks(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if file_path:
            with open(file_path, "w") as f:
                for task in self.tasks:
                    f.write(f"{task}\n")
            messagebox.showinfo("Success", "Tasks saved successfully!")

    def load_tasks(self):
        if os.path.exists("tasks.txt"):
            with open("tasks.txt", "r") as f:
                self.tasks = [line.strip() for line in f.readlines()]
            self.update_listbox()


# Run the App
if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()