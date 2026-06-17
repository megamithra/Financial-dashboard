import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Financial Dashboard",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Financial Data Analysis Dashboard")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
else:
    data = pd.read_csv("finance.csv")

st.sidebar.header("Filters")

transaction_type = st.sidebar.selectbox(
    "Select Type",
    ["All", "Income", "Expense"]
)

if transaction_type != "All":
    filtered_data = data[data["Type"] == transaction_type]
else:
    filtered_data = data

income = data[data["Type"] == "Income"]["Amount"].sum()
expense = data[data["Type"] == "Expense"]["Amount"].sum()
savings = income - expense

col1, col2, col3 = st.columns(3)

col1.metric("Income", f"₹{income}")
col2.metric("Expense", f"₹{expense}")
col3.metric("Savings", f"₹{savings}")

st.subheader("Transaction Data")
st.dataframe(filtered_data)

expense_data = data[data["Type"] == "Expense"]
category_total = expense_data.groupby("Category")["Amount"].sum()

st.subheader("Expense Distribution")

fig1, ax1 = plt.subplots()
ax1.pie(
    category_total,
    labels=category_total.index,
    autopct="%1.1f%%"
)

st.pyplot(fig1)

st.subheader("Income vs Expense")

fig2, ax2 = plt.subplots()
ax2.bar(
    ["Income", "Expense"],
    [income, expense]
)

st.pyplot(fig2)