import tkinter as tk
from tkinter import messagebox

expenses = []

def add_expense():
    try:
        amount = float(amount_entry.get())
        desc = desc_entry.get()
        expenses.append((amount, desc))
        update_list()
        amount_entry.delete(0, tk.END)
        desc_entry.delete(0, tk.END)
    except ValueError:
        messagebox.showerror("Error", "Invalid Amount")

def update_list():
    listbox.delete(0, tk.END)
    total = 0
    for amt, desc in expenses:
        listbox.insert(tk.END, f"{desc} - ₹{amt}")
        total += amt
    total_label.config(text=f"Total Spent: ₹{total}")

# Window
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x400")

tk.Label(root, text="Amount:").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Description:").pack()
desc_entry = tk.Entry(root)
desc_entry.pack()

tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)

listbox = tk.Listbox(root, width=40, height=10)
listbox.pack(pady=10)

total_label = tk.Label(root, text="Total Spent: ₹0", font=("Arial", 12, "bold"))
total_label.pack()

root.mainloop()
