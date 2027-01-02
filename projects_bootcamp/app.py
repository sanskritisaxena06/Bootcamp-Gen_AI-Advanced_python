import streamlit as st

st.set_page_config(page_title="Student Projects Hub", page_icon="📚")
st.title("📚 Student Python Projects")
st.write("Seven independent Streamlit projects are included in this folder.")
st.info("Run any project directly from the terminal, for example: streamlit run project1.py")
projects = {
    "Project 1 — Student Marks Analyzer": "project1.py",
    "Project 2 — Sales Calculator": "project2.py",
    "Project 3 — Student Performance Dashboard": "project3.py",
    "Project 4 — Retail Sales Analysis": "project4.py",
    "Project 5 — College FAQ Chatbot": "project5.py",
    "Project 6 — AI Study Assistant (Groq API)": "project6.py",
    "Project 7 — Customer Support Chatbot": "project7.py",
}
for name, filename in projects.items():
    st.write(f"**{name}** — `{filename}`")
st.caption("Each project is a separate script and can be launched independently.")
