import streamlit as st
import numpy as np

st.set_page_config(page_title="Student Marks Analyzer", page_icon="📊", layout="centered")
st.title("Project 1: Student Marks Analyzer")
st.write("Analyze marks of 10 students using NumPy.")

default_marks = [78, 85, 92, 67, 74, 88, 56, 95, 81, 72]
marks_text = st.text_input("Enter 10 marks separated by commas", ",".join(map(str, default_marks)))
try:
    marks = np.array([float(x.strip()) for x in marks_text.split(",")])
    if len(marks) != 10 or np.any((marks < 0) | (marks > 100)):
        st.error("Please enter exactly 10 marks, each between 0 and 100.")
    else:
        c1, c2 = st.columns(2)
        c1.metric("Average marks", f"{np.mean(marks):.2f}")
        c2.metric("Standard deviation", f"{np.std(marks):.2f}")
        c3, c4 = st.columns(2)
        c3.metric("Highest marks", f"{np.max(marks):g}")
        c4.metric("Lowest marks", f"{np.min(marks):g}")
        st.metric("Students scoring above 75", int(np.sum(marks > 75)))
        st.bar_chart({"Marks": marks})
except ValueError:
    st.error("Enter valid numbers separated by commas.")
