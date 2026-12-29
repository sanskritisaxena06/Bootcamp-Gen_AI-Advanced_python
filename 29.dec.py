# Step 1 Data Loading 
import pandas as pd 
df = pd.read_csv('/Users/shwetaprateek/Desktop/Invertis/Batch2/mtcars2.csv')
# print(df)

# Step 2 : Gathering the information from the data 
# print('=========== SHAPE=============')
# print(df.shape)
# print('=========== INFO==============')
# print(df.info())
# print('=========== HEAD=============')
# print(df.head())
# print('=========== TAIL==============')
# print(df.tail())
# print('=========== COUNT=============')
# print(df.count())
# print('=========== MIN==============')
# print(df.min())
# print('=========== MAX=============')
# print(df.max())
# print('=========== Mean=============')
# print(df.mean(numeric_only= True))
# print('=========== Median=============')
# print(df.median(numeric_only= True))
# print('=========== Std=============')
# print(df.std(numeric_only= True))
# print('=========== describe=============')
# print(df.describe())

# Data cleaning

    # Duplicate Values 
    # print(df.duplicated().sum())
    # # Null Values
    # print(df.isnull().sum())
    # print(df.fillna(x, inplace = True))
    # Outliers
    # Incorrect format - dd//mm//yy --- yy/mm/dd
    # Different units - Km --- m , F --- C
    # Unwanted columns - S.No


# Generative AI
    # Branch of AI that focuses on creating new content using patterns 
    # learned from existing data

# The conent generated can include :
    # Text
    # Images
    # Audio
    # Videos 
    # Coumpter code 
    # Music 
    # 3D models

# Traditional AI                     Vs.              Generative AI
# Predict data and classifies                       Generate new content 
# Identify the spam email                           Generate new email


# Generative ai work flow 

# Data Collection 
# Data Preprocessing 
# Model Training 
# Model Learning 
# Prompt Input 
# Inference 
# Content Generation

# Machine Learning 

# Loading the dataset 
# Data cleaning 
# Train test split 80 - train and 20 - test
# 100 questions

# run1 - training top 80 - prediction - NA
# run2 - training - bottom 80 - prediction - little better


# Model Training 80 - top 80 (assuming)
# Model Testing 20 

# Prediction- not accurate
# Deployment


# API # AI MODEL
# # Chatbot

 