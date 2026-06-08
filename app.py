import streamlit as st
import pandas as pd
import mysql.connector

st.set_page_config(page_title="Sales Dashboard", layout="wide")

# ----------------------------
# DATA LOADING OPTIONS
# ----------------------------

st.sidebar.title("📥 Data Source")

option = st.sidebar.radio(
    "Choose data source",
    ("MySQL Database", "Upload CSV", "Upload Excel")
)

df = pd.DataFrame()

# ----------------------------
# MYSQL DATA
# ----------------------------
if option == "MySQL Database":
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="dd647@D5",
        database="sales_db"
    )

    query = "SELECT * FROM sales"
    df = pd.read_sql(query, conn)

# ----------------------------
# CSV UPLOAD
# ----------------------------
elif option == "Upload CSV":
    file = st.file_uploader("Upload CSV File", type=["csv"])
    if file:
        df = pd.read_csv(file)

# ----------------------------
# EXCEL UPLOAD
# ----------------------------
elif option == "Upload Excel":
    file = st.file_uploader("Upload Excel File", type=["xlsx"])
    if file:
        df = pd.read_excel(file)

# ----------------------------
# CHECK DATA
# ----------------------------
if df.empty:
    st.warning("Please load data to continue")
    st.stop()

# ----------------------------
# SIDEBAR FILTERS (SLICERS)
# ----------------------------
st.sidebar.subheader("🔍 Filters")

if "Category" in df.columns:
    category = st.sidebar.multiselect(
        "Category",
        df["Category"].unique(),
        default=df["Category"].unique()
    )
    df = df[df["Category"].isin(category)]

if "Product" in df.columns:
    product = st.sidebar.multiselect(
        "Product",
        df["Product"].unique(),
        default=df["Product"].unique()
    )
    df = df[df["Product"].isin(product)]

# ----------------------------
# KPI CALCULATIONS
# ----------------------------
total_sales = df["Sales"].sum() if "Sales" in df else 0
total_revenue = df["Revenue"].sum() if "Revenue" in df else 0
units_sold = df["Quantity"].sum() if "Quantity" in df else 0

# ----------------------------
# KPI DISPLAY
# ----------------------------
st.title("📊 Sales Revenue Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", total_sales)
col2.metric("Total Revenue", total_revenue)
col3.metric("Units Sold", units_sold)

st.divider()

# ----------------------------
# DATA TABLE
# ----------------------------
st.subheader("📋 Sales Data Table")
st.dataframe(df)

# ----------------------------
# CHARTS
# ----------------------------
if "Product" in df and "Revenue" in df:
    st.subheader("🏆 Top Products")

    top_products = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)

    st.bar_chart(top_products)

if "Date" in df.columns:
    st.subheader("📈 Revenue Trend")

    df["Date"] = pd.to_datetime(df["Date"])
    trend = df.groupby("Date")["Revenue"].sum()

    st.line_chart(trend)

if "Category" in df and "Revenue" in df:
    st.subheader("🥧 Revenue Share")

    pie = df.groupby("Category")["Revenue"].sum()

    st.bar_chart(pie)

# ----------------------------
# INSIGHTS
# ----------------------------
st.subheader("💡 Business Insights")

if total_revenue > 200000:
    st.success("Strong revenue performance 📈")
else:
    st.info("Revenue can be improved 📊")

st.write("Top product contributes most to revenue. Focus marketing on high-performing categories.")