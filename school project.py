import tkinter as tk
from tkinter import messagebox

# -------------------- Data Storage --------------------
expenses = []

# -------------------- Functions --------------------
def add_expense():
    try:
        amount = float(entry_amount.get())
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number")
        return

    category = entry_category.get()
    month = entry_month.get()
    note = entry_note.get()

    if category == "" or month == "":
        messagebox.showerror("Error", "Category and Month cannot be empty")
        return

    expense = {
        "amount": amount,
        "category": category,
        "month": month,
        "note": note
    }

    expenses.append(expense)
    messagebox.showinfo("Success", "Expense added successfully")

    entry_amount.delete(0, tk.END)
    entry_category.delete(0, tk.END)
    entry_month.delete(0, tk.END)
    entry_note.delete(0, tk.END)


def show_total():
    total = 0
    for e in expenses:
        total += e["amount"]

    messagebox.showinfo("Total Expense", f"Total expense = {total}")


def category_summary():
    summary = {}

    for e in expenses:
        cat = e["category"]
        summary[cat] = summary.get(cat, 0) + e["amount"]

    if not summary:
        messagebox.showinfo("Info", "No expenses recorded")
        return

    result = ""
    for cat, amt in summary.items():
        result += f"{cat} : {amt}\n"

    messagebox.showinfo("Category-wise Expense", result)


def monthly_summary():
    month = entry_month.get()
    total = 0

    for e in expenses:
        if e["month"].lower() == month.lower():
            total += e["amount"]

    messagebox.showinfo("Monthly Summary", f"Total expense in {month} = {total}")

# -------------------- UI --------------------
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("350x300")

tk.Label(root, text="Amount").grid(row=0, column=0, pady=5)
tk.Label(root, text="Category").grid(row=1, column=0, pady=5)
tk.Label(root, text="Month").grid(row=2, column=0, pady=5)
tk.Label(root, text="Note").grid(row=3, column=0, pady=5)

entry_amount = tk.Entry(root)
entry_category = tk.Entry(root)
entry_month = tk.Entry(root)
entry_note = tk.Entry(root)

entry_amount.grid(row=0, column=1)
entry_category.grid(row=1, column=1)
entry_month.grid(row=2, column=1)
entry_note.grid(row=3, column=1)

tk.Button(root, text="Add Expense", command=add_expense).grid(row=4, column=1, pady=5)
tk.Button(root, text="Total Expense", command=show_total).grid(row=5, column=1, pady=5)
tk.Button(root, text="Category Summary", command=category_summary).grid(row=6, column=1, pady=5)
tk.Button(root, text="Monthly Summary", command=monthly_summary).grid(row=7, column=1, pady=5)

root.mainloop()
