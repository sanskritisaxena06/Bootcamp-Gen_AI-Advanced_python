import streamlit as st
from groq import Groq

# Page Configuration
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🧠",
    layout="centered"
)

# Heading
st.title("Project 6: AI Study Assistant")

st.write(
    "Ask programming questions, request summaries, "
    "create MCQs, or explain code errors."
)

# Load API Key
try:
    api_key = st.secrets.get("GROQ_API_KEY")
except (AttributeError, KeyError):
    api_key = None


model = "openai/gpt-oss-20b"

mode = st.selectbox(
    "Choose a task",
    [
        "Explain a Python question",
        "Summarize a topic",
        "Generate five MCQs",
        "Explain an error in my code"
    ]
)

# Input Section
if mode == "Explain a Python question":

    user_input = st.text_area(
        "Enter your Python question",
        "What is a Python list and how is it used?"
    )

elif mode == "Summarize a topic":

    user_input = st.text_area(
        "Enter topic to summarize",
        "Object-oriented programming in Python"
    )

elif mode == "Generate five MCQs":

    user_input = st.text_area(
        "Enter topic for MCQs",
        "Python loops"
    )

else:

    user_input = st.text_area(
        "Paste your code and error message",
        "print(10 / 0)\n\nZeroDivisionError: division by zero"
    )


# Generate Response
if st.button("Generate Response", type="primary"):

    if not api_key:

        st.error("Groq API key not found in secrets.toml.")

    elif not user_input.strip():

        st.warning("Please enter some input.")

    else:

        prompts = {

            "Explain a Python question":
            "Explain this Python question simply with an example:",

            "Summarize a topic":
            "Summarize this topic using clear bullet points:",

            "Generate five MCQs":
            "Generate exactly five MCQs with four options each. "
            "Also provide correct answers and explanations:",

            "Explain an error in my code":
            "Identify the error, explain its cause, and provide corrected code:"

        }

        try:

            client = Groq(api_key=api_key)

            with st.spinner("Generating response..."):

                response = client.chat.completions.create(
                    model=model,
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful programming study assistant.",
                        },
                        {
                            "role": "user",
                            "content": prompts[mode] + "\n\n" + user_input,
                        },
                    ],
                )

            st.success("Response generated successfully!")

            st.markdown("### AI Response")

            st.markdown(response.choices[0].message.content)

        except Exception as exc:

            st.error(f"API request failed: {exc}")


# Footer
st.divider()

st.caption(
    "Developed using Python, Streamlit, OpenAI SDK and Groq AI."
)