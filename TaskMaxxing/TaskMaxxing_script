import tkinter as tk
from tkinter import messagebox, ttk

class Task:
    def __init__(self, name, priority, status):
        self.name = name
        self.priority = priority
        self.status = status

class NoBedrotMaxxingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("NoBedRotMaxxing")
        self.root.geometry("680x440")
        self.root.resizable(False, False)

        self.tasks = []

        self.task_name_var = tk.StringVar()
        self.priority_var = tk.StringVar()

        self.create_ui()

    def create_ui(self):
        # Task Name
        tk.Label(self.root, text="Task Name:").grid(row=0, column=0, sticky="w", padx=10, pady=5)
        task_name_entry = tk.Entry(self.root, textvariable=self.task_name_var, width=30)
        task_name_entry.grid(row=0, column=1, padx=10, pady=5)

        # Priority
        tk.Label(self.root, text="Priority:").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        priority_values = ["Low", "Medium", "High"]
        priority_dropdown = ttk.Combobox(self.root, textvariable=self.priority_var, values=priority_values, state="readonly")
        priority_dropdown.grid(row=1, column=1, padx=10, pady=5, sticky="ew")

        # Add Task Button
        add_task_button = tk.Button(self.root, text="Add Task", command=self.add_task)
        add_task_button.grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky="ew")

        # Treeview (using explicit columns and headings)
        self.task_list_treeview = ttk.Treeview(self.root, columns=("Task Name", "Priority", "Accomplished"), show="headings", height=8)
        self.task_list_treeview.grid(row=3, column=0, columnspan=2, padx=10, pady=5)
        
        self.task_list_treeview.heading("Task Name", text="Task Name")
        self.task_list_treeview.heading("Priority", text="Priority")
        self.task_list_treeview.heading("Accomplished", text="Accomplished")
        
        self.task_list_treeview.column("Task Name", width=250)
        self.task_list_treeview.column("Priority", width=150, anchor="center")
        self.task_list_treeview.column("Accomplished", width=150, anchor="center")

        # Action Buttons Frame
        button_frame = tk.Frame(self.root)
        button_frame.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

        delete_task_button = tk.Button(button_frame, text="Delete Task", command=self.delete_task)
        delete_task_button.pack(side=tk.LEFT, padx=5)

        toggle_status_button = tk.Button(button_frame, text="Complete", command=self.status_task)
        toggle_status_button.pack(side=tk.LEFT, padx=5)

    def add_task(self):
        name = self.task_name_var.get().strip()
        priority = self.priority_var.get()
        status = False  # New tasks start as unaccomplished by default

        if name and priority:
            task = Task(name, priority, status)
            self.tasks.append(task)
            
            status_text = "Yes" if task.status else "No"
            self.task_list_treeview.insert("", tk.END, values=(task.name, task.priority, status_text))
            
            # Reset inputs
            self.task_name_var.set("")
            self.priority_var.set("")
        else:
            messagebox.showerror("Error", "Please fill in all fields.")

    def delete_task(self):
        selected_item = self.task_list_treeview.selection()
        if selected_item:
            item_values = self.task_list_treeview.item(selected_item, "values")
            task_name = item_values[0]
            for task in self.tasks:
                if task.name == task_name:
                    self.tasks.remove(task)
                    self.task_list_treeview.delete(selected_item)
                    break
        else:
            messagebox.showwarning("Warning", "Please select a task to delete.")

    def status_task(self):
        selected_item = self.task_list_treeview.selection()
        if selected_item:
            item_values = self.task_list_treeview.item(selected_item, "values")
            task_name = item_values[0]
            for task in self.tasks:
                if task.name == task_name:
                    task.status = not task.status  # Toggle boolean status
                    status_text = "Yes" if task.status else "No"
                    self.task_list_treeview.item(selected_item, values=(task.name, task.priority, status_text))
                    break
        else:
            messagebox.showwarning("Warning", "Please select a task to toggle its status.")

if __name__ == "__main__":
    root = tk.Tk()
    app = NoBedrotMaxxingApp(root)
    root.mainloop()
