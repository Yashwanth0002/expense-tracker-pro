import customtkinter as ctk
import sqlite3
from tkinter import ttk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Database
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
id INTEGER PRIMARY KEY,
name TEXT,
amount REAL,
category TEXT
)
""")
conn.commit()


def add_expense():
    name = name_entry.get()
    amount = amount_entry.get()
    category = category_box.get()

    if name == "" or amount == "":
        return

    cursor.execute(
        "INSERT INTO expenses(name,amount,category) VALUES(?,?,?)",
        (name, amount, category)
    )
    conn.commit()

    load_expenses()

    name_entry.delete(0, "end")
    amount_entry.delete(0, "end")


def delete_expense():
    selected = table.selection()

    if not selected:
        return

    item = table.item(selected)
    expense_id = item["values"][0]

    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()

    load_expenses()


def load_expenses():
    for row in table.get_children():
        table.delete(row)

    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    total = 0

    for r in rows:
        table.insert("", "end", values=r)
        total += r[2]

    total_label.configure(text=f"Total Spent: ₹{total}")


# UI
app = ctk.CTk()
app.title("Expense Tracker Pro")
app.geometry("800x550")

title = ctk.CTkLabel(app, text="Expense Tracker", font=("Arial", 26))
title.pack(pady=10)

frame = ctk.CTkFrame(app)
frame.pack(pady=10)

name_entry = ctk.CTkEntry(frame, placeholder_text="Expense Name")
name_entry.grid(row=0, column=0, padx=10, pady=10)

amount_entry = ctk.CTkEntry(frame, placeholder_text="Amount")
amount_entry.grid(row=0, column=1, padx=10)

category_box = ctk.CTkComboBox(
    frame,
    values=["Food", "Transport", "Shopping", "Bills", "Other"]
)
category_box.grid(row=0, column=2, padx=10)

add_button = ctk.CTkButton(frame, text="Add Expense", command=add_expense)
add_button.grid(row=0, column=3, padx=10)

# Table
columns = ("ID", "Name", "Amount", "Category")

table = ttk.Treeview(app, columns=columns, show="headings")
for col in columns:
    table.heading(col, text=col)

table.pack(fill="both", expand=True, padx=20, pady=20)

delete_btn = ctk.CTkButton(app, text="Delete Selected", command=delete_expense)
delete_btn.pack(pady=5)

total_label = ctk.CTkLabel(app, text="Total Spent: ₹0", font=("Arial", 18))
total_label.pack(pady=10)

load_expenses()

app.mainloop()