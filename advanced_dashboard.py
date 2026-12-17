import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Financial Dashboard", layout="wide")

st.title("💰 Financial Dashboard")

# Upload file
file = st.file_uploader("Upload CSV file", type=["csv"])

if file:
    df = pd.read_csv(file)

    # Convert date
    df["Date"] = pd.to_datetime(df["Date"])

    # Sidebar filters
    st.sidebar.header("Filters")
    category = st.sidebar.multiselect("Category", df["Category"].unique())
    type_filter = st.sidebar.multiselect("Type", df["Type"].unique())

    filtered_df = df.copy()

    if category:
        filtered_df = filtered_df[filtered_df["Category"].isin(category)]

    if type_filter:
        filtered_df = filtered_df[filtered_df["Type"].isin(type_filter)]

    # KPIs
    income = filtered_df[filtered_df["Type"] == "Income"]["Amount"].sum()
    expense = filtered_df[filtered_df["Type"] == "Expense"]["Amount"].sum()
    balance = income - expense

    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Income", income)
    col2.metric("💸 Expense", expense)
    col3.metric("📊 Balance", balance)

    st.divider()

    # Expense by category chart
    st.subheader("Expense by Category")
    expense_data = filtered_df[filtered_df["Type"] == "Expense"]

    fig1, ax1 = plt.subplots()
    expense_data.groupby("Category")["Amount"].sum().plot(kind="bar", ax=ax1)
    st.pyplot(fig1)

    # Income vs Expense trend
    st.subheader("Daily Trend")
    trend = filtered_df.groupby(["Date", "Type"])["Amount"].sum().unstack().fillna(0)

    fig2, ax2 = plt.subplots()
    trend.plot(ax=ax2)
    st.pyplot(fig2)

    st.subheader("Raw Data")
    st.dataframe(filtered_df)

else:
    st.info("Upload a CSV file to start")