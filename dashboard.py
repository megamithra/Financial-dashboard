import pandas as pd
from tkinter import *

data = pd.read_csv("finance.csv")

income = data[data["Type"] == "Income"]["Amount"].sum()
expense = data[data["Type"] == "Expense"]["Amount"].sum()
savings = income - expense

root = Tk()

root.title("Financial Dashboard")
root.geometry("400x300")

Label(root,
      text="Financial Data Analysis Dashboard",
      font=("Arial", 14, "bold")).pack(pady=10)

Label(root,
      text=f"Total Income : ₹{income}",
      font=("Arial", 12)).pack(pady=5)

Label(root,
      text=f"Total Expense : ₹{expense}",
      font=("Arial", 12)).pack(pady=5)

Label(root,
      text=f"Savings : ₹{savings}",
      font=("Arial", 12)).pack(pady=5)

root.mainloop()