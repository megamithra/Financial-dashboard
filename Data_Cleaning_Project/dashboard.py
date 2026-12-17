import streamlit as st
import pandas as pd

# Page Settings
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load Data
df = pd.read_csv("cleaned_data.csv")

# Title
st.title("📊 Sales Dashboard")

# City Filter
city = st.selectbox(
    "Select City",
    ["All"] + list(df["City"].unique())
)

if city != "All":
    df = df[df["City"] == city]

# KPI Cards
st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Orders", len(df))

with col2:
    st.metric("Total Sales", f"₹{df['Price'].sum():,.0f}")

with col3:
    st.metric("Average Sales", f"₹{df['Price'].mean():,.2f}")

# Product Sales Chart
st.subheader("📦 Product Sales")

product_sales = df.groupby("Product")["Price"].sum()
st.bar_chart(product_sales)

# City Sales Chart
st.subheader("🏙️ City Sales")

city_sales = df.groupby("City")["Price"].sum()
st.bar_chart(city_sales)

# Business Insights
st.subheader("💡 Business Insights")

st.write(
    "🏆 Top Product:",
    df.groupby("Product")["Price"].sum().idxmax()
)

st.write(
    "🏆 Top City:",
    df.groupby("City")["Price"].sum().idxmax()
)

# Dataset View
st.subheader("📋 Cleaned Dataset")

st.dataframe(df)

# Download Button
st.download_button(
    label="📥 Download Cleaned Data",
    data=df.to_csv(index=False),
    file_name="cleaned_data.csv",
    mime="text/csv"
)