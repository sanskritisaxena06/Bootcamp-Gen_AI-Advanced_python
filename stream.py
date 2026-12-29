import streamlit as st
st.title('Number Comparison App')

st.write('Enter two numbers to compare')

a = st.number_input('Enter the first number : ')
b = st.number_input('Enter the second number :')

if st.button('Compare Nmbers'):
    if a> b:
        st.success('A is greater')
    elif a == b :
        st.info('Both are equal')
    else:
        st.success('B is greater')