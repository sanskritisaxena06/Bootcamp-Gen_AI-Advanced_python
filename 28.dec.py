
# a = [10,20,30,40,50]
# for i in a:
#     print(i)

# a = [10,20,30,40,50]
# for i in a:
#     print(a)

# a = 10 
# while a>9:
#     print('python')
#     a = a-1
 

# print('Welcome to the Calculator Program')
# print("Choose any operation: ")
# print("Press 1 - Add")
# print("Press 2 - Subtract")
# print("Press 3 - Multiply")
# print("Press 4 - Divide")
# print("Press 5 - Floor Division")
# print("Press 6 - Modulus")
# option = int(input("Choose an operation : "))
# if(option in [1,2,3,4,5,6]):
#     num1 = int(input("Enter first number : "))
#     num2 = int(input("Enter second number : "))
#     if(option == 1):
#         result = num1 + num2
#         print(result)
#     elif(option == 2):
#         result = num1 - num2
#         print(result)
#     elif(option == 3):    
#         result = num1 * num2
#         print(result)
#     elif(option == 4):
#         result = num1 / num2  
#         print(result) 
#     elif(option == 5):    
#         result = num1 // num2
#         print(result)
#     elif(option ==6):    
#         result = num1 % num2
#         print(result)
# else:
#     print("Invalid operation entered")

# Expectional Handling

# it is amechanism in which python used to handle runtime errors so that a program 
# doesnot terminate unexpectedly






# try and except 

# try:
#     a = int(input('Enter the first number : '))
#     b = int(input('Enter the second  number : '))
#     c = a/b
#     print(c)
# except:
#     print('Please enter number only')


# Handling different exception 

# try:
#     a = int(input('Enter the first number : '))
#     b = int(input('Enter the second  number : '))
#     c = a/b
#     print(c)

# except ValueError:
#     print('Please enter valid number ')
# except ZeroDivisionError:
#     print('You cannot divide by zero')


# else

# try:
#     a = int(input('Enter the first number : '))
#     b = int(input('Enter the second  number : '))
#     c = a/b
# except ValueError:
#     print('Please enter valid number ')
# except ZeroDivisionError:
#     print('You cannot divide by zero')
# else:
#     print(c)
# finally:
#     print('Program completed')

# raise 

# age = int(input("enter your age : "))

# if age < 18:
#     raise ValueError('You are not eligible')
# else:
#     print('You can vote')

# Question 

# Bank Withdrawal system

    # # create a banking application 
    # # requirement 
    # # intital balance = 10000
    # # accept withdrwal amount
    # # Handle invalid input 
    # # Raise exception if the withdrawal amount exceeds the balance 
    # # Raise exception if the withdrawal amount is zero or negative 
    # # Display the remaning balance 

# balance = 10000
# print("Welcome to Bank")
# print("Your balance is:", balance)

# try:
#     amount = int(input("Enter withdrawal amount: "))

#     if amount <= 0:
#         raise ValueError("Amount should not be zero or negative")

#     if amount > balance:
#         raise ValueError("Do not have sufficient balance")

#     balance = balance - amount
#     print("Withdrawal successful")
#     print("Remaining balance:", balance)

# except ValueError as e:
#     print("Error:", e)

# # Numpy, Pandas, matplotlib, seaborn

# Numpy - Numerical Python 
    # It is an open source library 
    # It is also called as n dimensional array 
    # Array is rectangular matrix which consist of rows and column 
    # It consist of same data type 
    # It consist of various functions or inbuilt methods 
    # it is faster than list 

# for installtion 
# pip install numpy

import numpy as np 
# a = np.array([10,20,30,40,50])
# print(a)
# print(type(a))

# a = np.array([10,20.5,30,40,50])
# print(a)
# print(type(a))

# a = np.array([10,20.5,'30',40,50])
# print(a)
# print(type(a))

# Various ways to create a data 

# list
# a = np.array([10,20,30,40])
# print(a)

# zeros
# a = np.zeros((3,4)) # 3 - rows 5 - columns
# print(a)

# # ones
# a = np.ones((3,4)) # 3 - rows 5 - columns
# print(a)

# twos
# a = np.ones((3,4)) * 2  # 3 - rows 5 - columns
# print(a)

# # full
# a = np.full((3,4), 55)
# print(a)

# a = np.full((3,4), 5.9)
# print(a)

# # linspace 
# a = np.linspace(0,10,20) # 0 - start, 10 - end , 20 - no of points
# # print(a)

# a = np.linspace(0,10,6) # 0 - start, 10 - end , 6 - no of points
# print(a)

# # # arange 
# # a = np.arange(0,10,2) # 0 - start, 10 - end, 2 - step 
# # print(a)

# # random 
# a = np.random.random(50) * 100
# print(a)

# # randint
# a = np.random.randint(0,40,10) # 0- start, 40 - end , 10 no of points 
# print(a)

# inspection of array 

# a = np.array([10,20,30,40,50])
# print(a)
# print(type(a))
# print(np.size(a))
# print(np.ndim(a))
# print(np.shape(a))

# a = np.array(20)
# print(a)
# print(type(a))
# print(np.size(a))
# print(np.ndim(a))
# print(np.shape(a))

# a = np.array([[10,50,80,90]])
# print(a)
# print(type(a))
# print(np.size(a))
# print(np.ndim(a))
# print(np.shape(a))

# a = np.array([[10,50,80],
#               [80,90,90],
#               [80,90,50]])
# print(a)
# print(type(a))
# print(np.size(a))
# print(np.ndim(a))
# print(np.shape(a))

# a = np.array([[[10,50,80],
#               [80,90,90],
#               [80,90,50],
#               [90,80,50]]])
# print(a)
# print(type(a))
# print(np.size(a))
# print(np.ndim(a))
# print(np.shape(a))


# a = np.array([[[10,50,80],
#               [80,90,90],
#               [80,90,50]],

#               [[80,90,90],
#               [80,90,50],
#               [90,80,50]]])
# print(a)
# print(type(a))
# print(np.size(a))
# print(np.ndim(a))
# print(np.shape(a))

# mathematical operations on array

# a = [10,20,30,40,50]
# print(np.min(a))
# print(np.max(a))
# # print(np.median(a))
# # print(np.std(a))
# # print(np.mean(a))

# # a = 10 
# # b = 20 
# # print(np.sum([a,b]))
# # print(np.subtract(a,b))
# # print(np.multiply(a,b))
# # print(np.divide(a,b))

# # comparision of array
# a = [10,20,30]
# b = [10,40,50]

# print(np.equal(a,b))

# # a = [10,20,30]
# # b = [10,20,30]

# # print(np.equal(a,b))

# # array wise comparision 
# a = [10,20,30]
# b = [10,40,50]

# print(np.array_equal(a,b))

# a = [10,20,30]
# b = [10,20,30]

# print(np.array_equal(a,b))

# Pandas

# panel + data + dataset

# pan+da+s 
# it is open source library 
# developed in 2015 by wes mckiney 
# series and dataframe 
# indexing can be changed in pandas

# installation 
# pip install pandas


# Series 

import pandas as pd

# a = pd.Series([10,20,30,40], index = ['a','b','c','d'], dtype = float )
# # print(a)


# a = pd.Series([[101,'Hemant', 'DS', 'TCS', 3000000],
#                [102,'Hemant', 'DS', 'TCS', 3000000], 
#                [103,'Hemant', 'DS', 'TCS', 3000000],
#                [104,'Hemant', 'DS', 'TCS', 3000000],
#                [105,'Hemant', 'DS', 'TCS', 3000000]])
# print(a)

# DataFrame

# a = pd.DataFrame([[101,'Hemant', 'DS', 'TCS', 3000000],
#                [102,'Hemant', 'DS', 'TCS', 3000000], 
#                [103,'Hemant', 'DS', 'TCS', 3000000],
#                [104,'Hemant', 'DS', 'TCS', 3000000],
#                [105,'Hemant', 'DS', 'TCS', 3000000]],
#                index = range(101,106),
#                columns = ['EMPID', 'NAME','DESIGNATION','COMPANY NAME', 'SALARY'])
# print(a)

#  LOAD THE DATASET
df = pd.read_csv('/Users/shwetaprateek/Desktop/Invertis/Batch2/mtcars2.csv')
print(df)


# Question

# Create a dataframe with 10 company names and their location, employees count, 
# country and  Sales 

# Create a series with 10 fruit names and their prices as index

# Load the mtcars2.csv dataset and share the screen shot of all the three questions 

# Calculator
 
# Withdrawal Banking system