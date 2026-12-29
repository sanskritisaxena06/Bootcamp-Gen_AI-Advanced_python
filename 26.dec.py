# Module: 1 and 2  
            # What is python? , Data Types - List, Str, tuple, dict, 
            # statement - if else elif 
            # Loops for loop and while loop 
            # Programs  related to calculator 
            # Functions
            # OOPS
            # Exception Handling 
# Module 3:     
#           # Numpy
#           # Pandas
#           # Matplotlib
#           # Seaborn 
#           # SciPy
# Module 4 : Streamlit 
# Module 5 : GenAI , Difference between AI ML GENAI , LLM , Halluncinations and Realiabilty
# Module 6 :  Prompt Engineering , CRAFT good and bad prompt, Why prompt matters
# MOdule 7 : CLaude , ChatGPT, AI tools
# Module 8 : API's
# Module 9 : Chatbot 
# Module 10 : AI text application 

# Python

# Python is high level language programming 
# It is case sensitive 
# It Is interpreted language 
# It follows OOP's concept 
# It is an open source 
# Platform independent
# Portable 
# Easy to learn 
# Large Community support 
# It is widely used in AI , ML and DL 

# a = 10 
# print(a)

# Data Types and Operator 

# Arethematic Operator 
# +,-,*,/, // , %

# // - floor division - quotient 
# a = 10 
# b = 3 
# print(a//b)


# # % - modulus - remainder
# a = 10 
# b = 3 
# print(a%b)


# Comparision 

# a = 10 
# b = 20 
# # print(a == b )
# # print(a > b )
# # print(a < b )
# # print(a >= b )
# # print(a <= b )
# # print(a != b )

# # Logical operator 
# # not and or 

# # # not 
# # # print(not(True))
# # # print(not(False))
# # # print(not(1))
# # # print(not(0))
# # # print(not(100))
# # # print(not(-600))


# # # AND 

# # print(True and True)
# # print(True and False)
# # print(False and True)
# # print(False and False)
# # print(1  and 1)
# # print(1  and 0)
# # print(0  and 1)
# # print(0  and 0)

# # print(10  and 20)
# # print(40  and 30)


# # OR 

# print(True or True)
# print(True or False)
# print(False or True)
# print(False or False)
# print(1  or 1)
# print(1  or 0)
# print(0  or 1)
# print(0  or 0)

# print(10  or 20)
# print(40  or 30)

# Membership Operator 
# in and not in 

a = 'this is my Python class'
# print('This' in a )
# print('Pyt' in a )
# print(' ' in a )
# print('s is' in a)
# print('this' not in a)


# Identity operator 
# is an is not 

x = 10 
y = 20 
# print(x is y)
# print(x is not y)


# Data Types in Python 

# Numeric Data Type
    # - Integer
    # - Float
    # - Complex
# Sequence Data Type 
    # - List
    # - Tuple 
    # - String 
    # - Dict 
    # - Set 
# Boolen Data Type 
    # - True 
    # - False

# a = 10.5 
# print(a)
# print(type(a))


# # a = 4+5j 
# # print(a)
# # print(type(a))

# # WAP to add two numbers
# # a = int(input('Enter the first number : '))
# # b = int(input('Enter the second number : '))
# # c = a+b
# # print(c)


# # a = 4+5j   4 +5i

# # a = complex(input('Enter the first number : '))
# # b = complex(input('Enter the second number : '))
# # c = a+b
# # print(c)


# # Sequence Data Type 
# # List 
#     # It is a colletion of different data types 
#     # It is mutable
#     # It is enclosed in big brackets
#     # Each element is seperated by comma's

# a = [10,20.4,"python",None,True, 4+5j]
# print(a)
# print(type(a))

# print(dir(list))

# 'append'
# a = [10,20,30,40,50]
# a.append(10)
# print(a)

# 'clear', 
# a = [10,20,30,40,50]
# a.clear()
# print(a)

# 'copy', 
# a = [10,20,30,40,50]
# b = a.copy()
# print(b)

# 'count', 
# a = [10,20,30,40,50,20,10,10,10,10,10]
# print(a.count(10))

# 'extend',
# a = [10,20,30,40,50]
# b = [80,90]
# a.extend(b)
# print(a)

# 'index',
# a = [10,20,30,40,50,10]
# print(a.index(10))

# 'insert'
# a = [10,20,30,40,50]
# a.insert(4,10)
# print(a)

# 'pop', 
# a = [10,20,30,40,50]
# a.pop()
# print(a)

# a.pop(0)
# print(a)

# 'remove',
# a = [10,20,30,40,50,10,20,10,20,10]
# a.remove(10)
# print(a)

# 'reverse', 
# a = [10,20,30,40,50]
# a.reverse()
# print(a)

# 'sort'
# a = [10,20,30,1,2,3,2,4,2,5,6,87,9,5,6,7,8,9,3,40,50]
# a.sort()
# print(a)

# a = [10,20,30,1,2,3,2,4,2,5,6,87,9,5,6,7,8,9,3,40,50]
# a.sort(reverse = True)
# print(a)

# tuple
#     # It is a colletion of different data types 
#     # It is immutable
#     # It is enclosed in paranthesis
#     # Each element is seperated by comma's

# a = (10,20.3, 4+5j, 'python')
# print(a)
# print(tuple(a))
# print(dir(tuple()))


# String 

# a = 'this is my python class'
# print(a)
# print(type(a))

# a = 'this is my python class'
# print(a)

# a = "this is my python class"
# print(a)

# a = '''this is my python class'''
# print(a)

# a = "this is my python's class"
# print(a)
# print(dir(str))

# Set  - it is  unordered  collection of data 

# a = {10,20,303,1,40}
# print(a)
# print(type(a))

# Dictionary  - It is a collection of key and value pair 

# a = {1:'hemant', 2:'Shiva'}
# print(a)
# print(type(a))



# statement - if else elif

# WAP to find the greatest number out of two numbers

# a = int(input('Enter the first number :  '))
# b = int(input('Enter the second number :  '))
# if a>b:
#     print('A is greater')
# elif a == b:
#     print('Both are equal')
# else:
#     print('B is greater')

# WAP to find whether the given number is positive negative or zero (take input from
# user)

# a = int(input("Enter a number: "))
# if a> 0:
#     print("Positive number")
# elif  a < 0:
#     print("Negative number")
# else:
#     print(" number is Zero")


# streamlit 
# It is just a python library used to create interative web applications, dashboard, 
# AI applications whithout requiring HTML, CSS or Javascript 

# Installation 

# pip install streamlit 
# python3 -m pip install streamlit

# stream


import streamlit as st 
st.title('Number Comparision App')

st.write('Enter two numbers to compare')

a = st.number_input('Enter the first number : ')
b = st.number_input('Enter the second number : ')

if st.button('Compare Numbers'):
    if a> b:
        st.success('A is greater')
    elif a == b :
        st.info('Both as equal')
    else:
        st.success('B is greater')


# WAP to create a calculator which can do 
    # if press 1 ---- >. +,
    # if press 2 ---- >  -, 
    # if press 3---- > *,
    # if press 4 ---- > /
    # #if press 5 ---- >  // 
    # if press 6 ---- >  % 
# any other input it should given that enter the correct input

# !pip install streamlit 
# python -m pip install streamlit