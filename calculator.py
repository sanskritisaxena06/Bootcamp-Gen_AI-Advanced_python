import streamlit as st

st.title("Simple Calculator")

st.write("Enter two numbers and select an operation.")
st.write("""
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Floor Division (//)
6. Modulus (%)
""")
a = st.number_input("Enter the first number:")
b = st.number_input("Enter the second number:")

choice = st.number_input("Enter your choice (1-6):", min_value=1, max_value=6, step=1)



if st.button("Calculate"):

    if choice == 1:
        st.success(f"Result = {a + b}")

    elif choice == 2:
        st.success(f"Result = {a - b}")

    elif choice == 3:
        st.success(f"Result = {a * b}")

    elif choice == 4:
        if b != 0:
            st.success(f"Result = {a / b}")
        else:
            st.error("Cannot divide by zero!")

    elif choice == 5:
        if b != 0:
            st.success(f"Result = {a // b}")
        else:
            st.error("Cannot divide by zero!")

    elif choice == 6:
        if b != 0:
            st.success(f"Result = {a % b}")
        else:
            st.error("Cannot divide by zero!")

    else:
        st.error("Enter the correct input!")