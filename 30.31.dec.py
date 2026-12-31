
# # Chatbot 
# # if elif and else
# # Front - question and answers database

# # API 
# # Application programming interface
# # API is the bridge between two application that allow to communicate knowing each 
# # other internal code

# # Customer
# # Waiter 
# # Chef


# # API
# # Client ----> Request Response ----> Server(API) ---> DB

# # API METHODS
# # GET , POST, PUT, DELETE

# # Customer -(prompt) ---> AI Model ---> DATABASE

# # Customer(prompt)(Front END)    -------->  BACKEND   --------> DATABASE
# # Customer(prompt)(Front END)     <-------  BACKEND   <-------- DATABASE                                             
















# # pip install groq python-dotenv




# # Present Chat Bot

# # I want to clear the data (Chat history, clear the conversation)
# # Chat with different roles (Teacher, Python/AI/ML/GenAI epert, general Assistant)
# # There is no limit conversation history 
# # Ask a question, summarize text, generate code, explain code
# # save a conversation in a text file 






# import os
# from dotenv import load_dotenv
# from groq import Groq

# # 1. Load API key from .env file
# load_dotenv()

# # 2. Create Groq client
# client = Groq(api_key=os.getenv("GROQ_API_KEY"))
# # if not client:
# #     raise ValueError('Groq API Key Not Found')

# # 3. Store conversation history


# messages = [{"role": "system",
#         "content": "You are a helpful AI assistant. Answer in simple language."}]

# print("================================")
# print("       MY AI CHATBOT")
# print("================================")
# print("Type 'exit' to stop the chatbot.\n")
# print("Select the role of chatbot.\n")
# print("Press 1. Teacher Role \n")
# print("Press 2. General Assistant Role \n")
# print("Press 3. Developer Role \n")
# print("Press 4. Carrer Advisor Role \n")

# choice = input("Enter your choice : ")

# if choice == '1':
#     role =" You are a experienced teacher"

# elif choice == '2':
#     role =" You are a helpful Ai Assistant"

# elif choice == '3':
#     role =" You are expert in developing the models"

# elif choice == '4':
#     role =" You are a professional in providing the carrer advise"

# else:
#     role = "You are a helpful AI assistant"

# message = [{"role": 'system','content' :role}]

# # 4. Start chatbot
# while True:

#     # Take user input
#     user_input = input("You: ")

#     # Exit condition
#     if user_input.lower() == "exit":
#         print("Chatbot: Goodbye!")
#         break

#     # Add user question to history
#     messages.append({"role": "user","content": user_input})

#     # Clear conversation history
#     if user_input.lower() == "clear":
                
#         messages = [{"role": "system",
#                      "content": "You are a helpful AI assistant."}]
            
#         print("Chatbot: Conversation cleared!\n")
#         continue

#     try:
#         # 5. Send request to Groq
#         response = client.chat.completions.create(model="openai/gpt-oss-20b",
#             messages=messages)

#         # 6. Extract AI response
#         ai_response = response.choices[0].message.content

#         # 7. Display response
#         print("\nChatbot:", ai_response, "\n")

#         # 8. Save AI response in history
#         messages.append({
#             "role": "assistant",
#             "content": ai_response})
        

    
#     except Exception as e:
#         print("Error:", e)


# st.title('My Dashboard')
# st.header('Student Information')
# st.subheader('Welcome to Generative AI Class')
# st.write('Today we will be learning Streamlit')
# st.text('This is the first text i am writing')
# st.success('Application Started Successfully')

# 

import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# ==================================================
# 2. DASHBOARD TITLE
# ==================================================

st.title("🎓 Student Performance Analytics Dashboard")

st.write(
    "Welcome to the Student Dashboard. "
    "Analyse student performance using numerical "
    "results, tables and interactive graphs."
)

st.divider()

# ==================================================
# 3. CREATE STUDENT DATASET
# ==================================================

data = {

    "Name": [
        "Amit", "Rahul", "Priya", "Neha",
        "Rohit", "Simran", "Karan", "Anjali",
        "Vikas", "Pooja"
    ],

    "Roll_No": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110
    ],

    "Course": [
        "BCA", "MCA", "BCA", "MCA",
        "BTech", "BCA", "BTech", "MCA",
        "BCA", "BTech"
    ],

    "Python": [
        85, 70, 95, 80, 65,
        90, 75, 88, 60, 92
    ],

    "AI": [
        90, 75, 88, 85, 70,
        95, 80, 92, 65, 89
    ],

    "SQL": [
        80, 65, 90, 75, 60,
        85, 70, 95, 55, 88
    ],

    "Attendance": [
        90, 75, 95, 85, 70,
        92, 80, 88, 65, 96
    ]
}

df = pd.DataFrame(data)

# ==================================================
# 4. CALCULATE STUDENT RESULTS
# ==================================================

subjects = ["Python", "AI", "SQL"]

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = (
    df["Total"] / (len(subjects) * 100)
) * 100

df["Average"] = df[subjects].mean(axis=1)

# Pass if all subjects have at least 40 marks
df["Result"] = df[subjects].ge(40).all(axis=1).map(
    {True: "Pass", False: "Fail"}
)

# Assign grades
def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"

    elif percentage >= 80:
        return "A"

    elif percentage >= 70:
        return "B"

    elif percentage >= 60:
        return "C"

    elif percentage >= 40:
        return "D"

    else:
        return "F"


df["Grade"] = df["Percentage"].apply(calculate_grade)

# ==================================================
# 5. SIDEBAR MENU
# ==================================================

st.sidebar.title("🎓 Dashboard Menu")

page = st.sidebar.selectbox(
    "Select Dashboard Page",
    [
        "Home",
        "Student Records",
        "Performance Analysis",
        "Add New Student"
    ]
)

# ==================================================
# 6. HOME DASHBOARD
# ==================================================

if page == "Home":

    st.header("📊 Overall Performance Overview")

    # Numerical calculations

    total_students = len(df)

    average_percentage = df["Percentage"].mean()

    highest_marks = df["Percentage"].max()

    passed_students = (df["Result"] == "Pass").sum()

    failed_students = (df["Result"] == "Fail").sum()

    pass_percentage = (
        passed_students / total_students
    ) * 100

    # Dashboard metrics

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Students",
        total_students
    )

    col2.metric(
        "Average Percentage",
        f"{average_percentage:.2f}%"
    )

    col3.metric(
        "Highest Percentage",
        f"{highest_marks:.2f}%"
    )

    col4.metric(
        "Pass Percentage",
        f"{pass_percentage:.2f}%"
    )

    st.divider()

    # Student result summary

    st.subheader("Student Result Summary")

    col1, col2 = st.columns(2)

    col1.metric(
        "Passed Students",
        passed_students
    )

    col2.metric(
        "Failed Students",
        failed_students
    )

    # Bar chart

    st.subheader("Student-wise Performance")

    fig1 = px.bar(
        df,
        x="Name",
        y="Percentage",
        color="Result",
        text="Percentage",
        title="Student Percentage Analysis"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    # Pie chart

    st.subheader("Pass and Fail Distribution")

    result_count = df["Result"].value_counts().reset_index()

    result_count.columns = ["Result", "Students"]

    fig2 = px.pie(
        result_count,
        names="Result",
        values="Students",
        title="Student Result Distribution",
        hole=0.4
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # Line chart

    st.subheader("Subject-wise Average Marks")

    subject_average = pd.DataFrame({
        "Subject": subjects,

        "Average Marks": [
            df["Python"].mean(),
            df["AI"].mean(),
            df["SQL"].mean()
        ]
    })

    fig3 = px.line(
        subject_average,
        x="Subject",
        y="Average Marks",
        markers=True,
        title="Average Marks by Subject"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

# ==================================================
# 7. STUDENT RECORDS PAGE
# ==================================================

elif page == "Student Records":

    st.header("📋 Student Records")

    # Search student

    search = st.text_input(
        "Search Student by Name"
    )

    filtered_df = df.copy()

    if search:

        filtered_df = filtered_df[
            filtered_df["Name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    # Course dropdown

    selected_course = st.selectbox(
        "Select Course",
        ["All", "BCA", "MCA", "BTech"]
    )

    if selected_course != "All":

        filtered_df = filtered_df[
            filtered_df["Course"] == selected_course
        ]

    # Display table

    st.subheader("Student Database")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    st.write(
        "Total Records:",
        len(filtered_df)
    )

    # Download records

    csv = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download Student Records",
        data=csv,
        file_name="student_records.csv",
        mime="text/csv"
    )

# ==================================================
# 8. PERFORMANCE ANALYSIS PAGE
# ==================================================

elif page == "Performance Analysis":

    st.header("📈 Student Performance Analysis")

    # Select student

    selected_student = st.selectbox(
        "Select Student",
        df["Name"].tolist()
    )

    student = df[
        df["Name"] == selected_student
    ].iloc[0]

    st.subheader("Student Information")

    st.write("Name:", student["Name"])

    st.write("Roll Number:", student["Roll_No"])

    st.write("Course:", student["Course"])

    st.write("Attendance:", str(student["Attendance"]) + "%")

    # Student numerical results

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Marks",
        str(student["Total"]) + "/300"
    )

    col2.metric(
        "Percentage",
        f"{student['Percentage']:.2f}%"
    )

    col3.metric(
        "Grade",
        student["Grade"]
    )

    # Individual student chart

    student_marks = pd.DataFrame({
        "Subject": subjects,

        "Marks": [
            student["Python"],
            student["AI"],
            student["SQL"]
        ]
    })

    st.subheader("Subject-wise Marks")

    fig = px.bar(
        student_marks,
        x="Subject",
        y="Marks",
        text="Marks",
        title=f"{selected_student} - Subject Performance"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Individual student pie chart

    fig = px.pie(
        student_marks,
        names="Subject",
        values="Marks",
        title="Marks Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Result

    if student["Result"] == "Pass":

        st.success("Student Passed!")

    else:

        st.error("Student Failed!")

# ==================================================
# 9. ADD NEW STUDENT PAGE
# ==================================================

elif page == "Add New Student":

    st.header("➕ Add New Student")

    st.write("Enter the details of a new student.")

    with st.form("student_form"):

        name = st.text_input("Student Name")

        roll_no = st.number_input(
            "Roll Number",
            min_value=1,
            step=1
        )

        course = st.selectbox(
            "Course",
            ["BCA", "MCA", "BTech"]
        )

        col1, col2, col3 = st.columns(3)

        python = col1.number_input(
            "Python Marks",
            0, 100, 0
        )

        ai = col2.number_input(
            "AI Marks",
            0, 100, 0
        )

        sql = col3.number_input(
            "SQL Marks",
            0, 100, 0
        )

        attendance = st.slider(
            "Attendance Percentage",
            0, 100, 75
        )

        submit = st.form_submit_button(
            "Add Student"
        )

        if submit:

            if not name.strip():

                st.error("Please enter student name.")

            elif roll_no in df["Roll_No"].values:

                st.error("Roll number already exists.")

            else:

                st.success(
                    f"Student {name} details submitted!"
                )

                st.info(
                    "This example displays the submitted "
                    "details only for this session's form. "
                    "Permanent database saving is not yet configured."
                )

                st.write({
                    "Name": name,
                    "Roll Number": roll_no,
                    "Course": course,
                    "Python": python,
                    "AI": ai,
                    "SQL": sql,
                    "Attendance": attendance
                })

# ==================================================
# 10. FOOTER
# ==================================================

st.divider()

st.caption(
    "Student Performance Dashboard | "
    "Developed using Python, Pandas, Plotly and Streamlit"
)

    
