import streamlit as st
import numpy as np

st.set_page_config(page_title="Sales Calculator", page_icon="💰", layout="centered")
st.title("Project 2: Sales Calculator")
st.write("Enter sales for seven days. Values are in Indian rupees.")

defaults = [4200, 5600, 7100, 3800, 6200, 4900, 8000]
raw = st.text_input("Daily sales (7 comma-separated values)", ",".join(map(str, defaults)))
try:
    sales = np.array([float(v.strip()) for v in raw.split(",")])
    if len(sales) != 7 or np.any(sales < 0):
        st.error("Please enter exactly 7 non-negative sales values.")
    else:
        a, b, c = st.columns(3)
        a.metric("Total sales", f"₹{sales.sum():,.2f}")
        b.metric("Maximum sales", f"₹{sales.max():,.2f}")
        c.metric("Minimum sales", f"₹{sales.min():,.2f}")
        st.metric("Daily average", f"₹{sales.mean():,.2f}")
        st.subheader("Days with sales above ₹5,000")
        days = [f"Day {i+1}: ₹{value:,.2f}" for i, value in enumerate(sales) if value > 5000]
        st.write("\\n".join(days) if days else "No days crossed ₹5,000.")
        st.bar_chart({"Sales (₹)": sales})
except ValueError:
    st.error("Enter valid numbers separated by commas.")
