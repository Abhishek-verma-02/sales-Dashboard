
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales & Revenue Dashboard", layout="wide")

st.title("📊 Sales & Revenue Analysis Dashboard")

# Load Data
df = pd.read_csv("sales_data.csv")

# Convert date column
df['Date'] = pd.to_datetime(df['Date'])

# Sidebar Filters
st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=df['Region'].unique(),
    default=df['Region'].unique()
)

product = st.sidebar.multiselect(
    "Select Product",
    options=df['Product'].unique(),
    default=df['Product'].unique()
)

filtered_df = df[
    (df['Region'].isin(region)) &
    (df['Product'].isin(product))
]

# KPI Section
total_revenue = filtered_df['Revenue'].sum()
total_sales = filtered_df['Quantity'].sum()
avg_order_value = filtered_df['Revenue'].mean()

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Sales", f"{total_sales}")
col3.metric("Average Order Value", f"₹{avg_order_value:,.0f}")

st.markdown("---")

# Revenue Trend
revenue_trend = filtered_df.groupby('Date')['Revenue'].sum().reset_index()

fig1 = px.line(
    revenue_trend,
    x='Date',
    y='Revenue',
    title='Revenue Trend Over Time'
)

st.plotly_chart(fig1, use_container_width=True)

# Product Performance
product_sales = filtered_df.groupby('Product')['Revenue'].sum().reset_index()

fig2 = px.bar(
    product_sales,
    x='Product',
    y='Revenue',
    title='Revenue by Product',
    text_auto=True
)

st.plotly_chart(fig2, use_container_width=True)

# Region Analysis
region_sales = filtered_df.groupby('Region')['Revenue'].sum().reset_index()

fig3 = px.pie(
    region_sales,
    names='Region',
    values='Revenue',
    title='Revenue Distribution by Region'
)

st.plotly_chart(fig3, use_container_width=True)

# Data Table
st.subheader("Filtered Data")
st.dataframe(filtered_df)
