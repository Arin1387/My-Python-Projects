import tkinter as tk
from tkinter import ttk, messagebox

from student import calculate_bmi, validate_student
from database import add_student, get_students, delete_student, search_student
from student_stats import calculate_statistics


def start_gui():
    root = tk.Tk()
    root.title("Student Management System")
    root.geometry("850x600")

    form = tk.Frame(root)
    form.pack(pady=10)

    labels = ["First Name", "Family Name", "Weight (kg)", "Height (cm)", "Birth Year"]
    entries = []

    for i, label in enumerate(labels):
        tk.Label(form, text=label).grid(row=i, column=0, padx=5, pady=5)
        entry = tk.Entry(form)
        entry.grid(row=i, column=1, padx=5, pady=5)
        entries.append(entry)

    search_entry = tk.Entry(root)
    search_entry.pack(pady=5)

    columns = ("ID", "Name", "Family", "Weight", "Height", "Birth Year", "BMI")
    table = ttk.Treeview(root, columns=columns, show="headings", height=12)

    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=105, anchor="center")

    table.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh(data=None):
        table.delete(*table.get_children())
        for student in (get_students() if data is None else data):
            table.insert("", "end", values=student)

    def register():
        try:
            name, family = entries[0].get().strip(), entries[1].get().strip()
            weight, height = float(entries[2].get()), float(entries[3].get())
            year = int(entries[4].get())

            if not validate_student(name, family, weight, height, year):
                raise ValueError

            bmi = calculate_bmi(weight, height)
            add_student(name, family, weight, height, year, bmi)

            for entry in entries:
                entry.delete(0, tk.END)

            refresh()
            messagebox.showinfo("Success", "Student registered.")

        except ValueError:
            messagebox.showerror("Error", "Please enter valid information.")

    def remove():
        selected = table.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a student first.")
            return

        student_id = table.item(selected[0])["values"][0]
        delete_student(student_id)
        refresh()

    def search():
        refresh(search_student(search_entry.get().strip()))

    def statistics():
        stats = calculate_statistics()
        if stats is None:
            messagebox.showinfo("Statistics", "No students registered.")
            return

        message = "\n".join(
            f"{key.replace('_', ' ').title()}: {value}"
            for key, value in stats.items()
        )
        messagebox.showinfo("Statistics", message)

    buttons = tk.Frame(root)
    buttons.pack(pady=10)

    actions = [
        ("Register", register),
        ("Delete", remove),
        ("Search", search),
        ("Show All", refresh),
        ("Statistics", statistics)
    ]

    for i, (label, action) in enumerate(actions):
        tk.Button(buttons, text=label, command=action, width=15).grid(
            row=0, column=i, padx=4
        )

    refresh()
    root.mainloop()