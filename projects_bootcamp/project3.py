import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Performance Dashboard", page_icon="🎓", layout="wide")
st.title("Project 3: Student Performance Dashboard")

data = {
    "Student Name": ["Aarav", "Diya", "Kabir", "Meera", "Rohan", "Sana", "Vivaan", "Anaya"],
    "Python Marks": [88, 76, 91, 69, 82, 95, 58, 84],
    "NumPy Marks": [82, 80, 94, 72, 79, 92, 61, 86],
    "Pandas Marks": [90, 78, 89, 65, 85, 96, 55, 88],
    "Attendance": [92, 81, 96, 70, 88, 98, 68, 74],
}
df = pd.DataFrame(data)
st.caption("Edit the sample records in the table or replace them in the source code.")
edited = st.data_editor(df, use_container_width=True, num_rows="dynamic")
subjects = ["Python Marks", "NumPy Marks", "Pandas Marks"]
for col in subjects + ["Attendance"]:
    edited[col] = pd.to_numeric(edited[col], errors="coerce")
edited["Total Marks"] = edited[subjects].sum(axis=1)
edited["Average Marks"] = edited[subjects].mean(axis=1).round(2)
edited["Result"] = edited[subjects].ge(40).all(axis=1).map({True: "Pass", False: "Fail"})
if not edited.empty:
    st.subheader("Summary")
    x, y, z = st.columns(3)
    x.metric("Class average", f"{edited['Average Marks'].mean():.2f}")
    topper = edited.loc[edited["Total Marks"].idxmax()]
    y.metric("Topper", str(topper["Student Name"]))
    z.metric("Top score", f"{topper['Total Marks']:.0f}/300")
    st.subheader("Complete performance")
    st.dataframe(edited, use_container_width=True)
    st.subheader("Students scoring above 80 (average)")
    st.dataframe(edited[edited["Average Marks"] > 80], use_container_width=True)
    st.subheader("Attendance below 75%")
    st.dataframe(edited[edited["Attendance"] < 75], use_container_width=True)
    st.bar_chart(edited.set_index("Student Name")["Average Marks"])
