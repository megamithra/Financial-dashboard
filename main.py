import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("finance.csv")

income = data[data["Type"] == "Income"]["Amount"].sum()
expense = data[data["Type"] == "Expense"]["Amount"].sum()

plt.bar(["Income", "Expense"], [income, expense])

plt.title("Income vs Expense")
plt.ylabel("Amount")

plt.show()