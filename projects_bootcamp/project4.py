import streamlit as st
import pandas as pd

st.set_page_config(page_title="Retail Sales Analysis", page_icon="🛍️", layout="wide")
st.title("Project 4: Retail Sales Analysis")
st.write("Explore a sample retail dataset. Revenue = price × quantity.")

df = pd.DataFrame({
    "Product": ["Laptop", "Mouse", "Keyboard", "Phone", "Headphones", "Tablet", "Mouse", "Laptop", "Charger", "Keyboard"],
    "Category": ["Electronics", "Accessories", "Accessories", "Electronics", "Accessories", "Electronics", "Accessories", "Electronics", "Accessories", "Accessories"],
    "Price": [55000, 700, 1500, 22000, 2500, 18000, 750, 54000, 900, 1600],
    "Quantity": [3, 25, 12, 5, 10, 4, 18, 2, 30, 8],
    "City": ["Delhi", "Bareilly", "Lucknow", "Delhi", "Bareilly", "Lucknow", "Delhi", "Bareilly", "Lucknow", "Delhi"],
})
edited = st.data_editor(df, use_container_width=True, num_rows="dynamic")
edited["Price"] = pd.to_numeric(edited["Price"], errors="coerce").fillna(0)
edited["Quantity"] = pd.to_numeric(edited["Quantity"], errors="coerce").fillna(0)
edited["Revenue"] = edited["Price"] * edited["Quantity"]

st.metric("Total revenue", f"₹{edited['Revenue'].sum():,.2f}")
if not edited.empty:
    product_revenue = edited.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
    city_sales = edited.groupby("City")["Revenue"].sum().sort_values(ascending=False)
    category_sales = edited.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
    left, right = st.columns(2)
    with left:
        st.subheader("Sales by city")
        st.bar_chart(city_sales)
    with right:
        st.subheader("Revenue by category")
        st.bar_chart(category_sales)
    st.metric("Highest-selling product (by units)", edited.groupby("Product")["Quantity"].sum().idxmax())
    st.metric("Most profitable category (by revenue)", category_sales.idxmax())
    st.subheader("Products sorted by revenue")
    st.dataframe(edited.sort_values("Revenue", ascending=False), use_container_width=True)
