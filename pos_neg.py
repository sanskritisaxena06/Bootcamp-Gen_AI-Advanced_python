#postitive number checker

import streamlit as st

st.title('Positive or Negative Number Checker')

st.write('Enter a number to check whether it is positive or negative.')

num = st.number_input('Enter a number:')

if st.button('Check Number'):
    if num > 0:
        st.success('The number is Positive')
    elif num < 0:
        st.error('The number is Negative')
    else:
        st.info('The number is Zero')
        
        
