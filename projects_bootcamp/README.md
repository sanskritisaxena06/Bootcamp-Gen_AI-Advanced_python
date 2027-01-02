# Student Python Projects — Streamlit

This ZIP contains seven separate Streamlit projects. Each project is in its own Python file:

- `project1.py` — Student Marks Analyzer (NumPy)
- `project2.py` — Sales Calculator (NumPy)
- `project3.py` — Student Performance Dashboard (Pandas)
- `project4.py` — Retail Sales Analysis (Pandas)
- `project5.py` — College FAQ Chatbot (rule-based)
- `project6.py` — AI Study Assistant (Groq API)
- `project7.py` — Customer Support Chatbot (sample data)

## Setup

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. (Optional but recommended) Create and activate a virtual environment.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run a project

Run one project at a time:

```bash
streamlit run project1.py
```

Replace `project1.py` with `project2.py`, ..., `project7.py` to run another project.

You can also run the project list page:

```bash
streamlit run app.py
```

## Groq API setup for Project 6

Project 6 needs a Groq API key. Get a key from https://console.groq.com/ and enter it in the app's sidebar when prompted. The key is not stored in the source code. Do not upload or share your API key.

## Notes

- Projects 1–4 use editable sample data so you can test different inputs.
- Project 5 contains sample college FAQ answers; replace them with your institution's official information.
- Project 7 uses fictional sample products and order IDs. It is a learning demo, not connected to a real store.
