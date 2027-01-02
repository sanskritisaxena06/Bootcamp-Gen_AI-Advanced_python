import streamlit as st

st.set_page_config(page_title="College FAQ Chatbot", page_icon="🤖")
st.title("Project 5: College FAQ Chatbot")
st.write("A simple rule-based chatbot with sample college information.")

faq = {
    "hello": "Hello! How can I assist you with college or study-related questions?",
    "what is python": "Python is a high-level, interpreted programming language known for its readable syntax.",
    "what is ai": "Artificial Intelligence (AI) is the ability of computer systems to perform tasks that usually require human intelligence.",
    "what is machine learning": "Machine Learning is a branch of AI in which systems learn patterns from data to make predictions or decisions.",
    "what courses are available": "Sample courses: B.Tech, BCA, BBA, B.Com, MBA and MCA. Replace this list with your college's actual courses.",
    "what are college timings": "Sample timings: Monday to Saturday, 9:00 AM to 4:00 PM. Confirm the official timetable with your college.",
    "where is the library": "The library is generally located in the academic block. Please check your campus map for the exact location.",
    "how can i get my id card": "Contact the college administration office and carry your admission details.",
    "how do i pay fees": "Use the official college fee portal or contact the accounts department.",
    "who do i contact for admission": "Please contact the admissions office for application and eligibility details.",
    "is attendance compulsory": "Attendance rules vary by institution. Check your college handbook or ask the academic office.",
    "how can i get a bonafide certificate": "Submit a request to the administration office or student section.",
    "when are exams conducted": "Exam dates are announced in the official academic calendar and by the examination department.",
    "is there a placement cell": "Many colleges have a placement cell. Contact your training and placement office for details.",
    "how do i reset my student portal password": "Use the portal's Forgot Password option or contact the IT/helpdesk team.",
    "where can i find the timetable": "Check the student portal, department notice board, or official college website.",
}
with st.expander("View available questions"):
    for question in faq:
        st.write("• " + question.capitalize() + "?")

if "chat" not in st.session_state:
    st.session_state.chat = [{"role": "assistant", "content": "Hello! Ask me a college or study-related question."}]
for message in st.session_state.chat:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Type your question...")
if prompt:
    st.session_state.chat.append({"role": "user", "content": prompt})
    normalized = prompt.lower().strip().rstrip(" ?.!").replace("’", "'")
    answer = next((v for k, v in faq.items() if k in normalized or normalized in k), None)
    if answer is None:
        answer = "Sorry, I don't have that information. Try asking one of the questions listed above."
    st.session_state.chat.append({"role": "assistant", "content": answer})
    st.rerun()

if st.button("Clear conversation"):
    st.session_state.chat = [{"role": "assistant", "content": "Hello! Ask me a college or study-related question."}]
    st.rerun()
