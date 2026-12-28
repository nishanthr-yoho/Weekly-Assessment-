#!/usr/bin/env python
# coding: utf-8

# In[2]:


import os

print("Current directory:", os.getcwd())
print("Files:", os.listdir())


# # Employee Data Analysis
# 
# ## 1. Project Overview
# This project analyzes employee information using Python, Pandas and NumPy.
# 
# ## 2. Objectives
# - Understand employee department distribution.
# - Calculate average salaries.
# - Identify employees from Chennai.
# - Visualize salary patterns.

# In[3]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load employee dataset
df = pd.read_csv("employees.csv")

print("Dataset Shape:", df.shape)

df.head()


# ## 3. Data Exploration
# Explore employee records, columns, missing values and salary statistics.

# In[4]:


print("Dataset Information:")
df.info()

print("\nStatistical Summary:")
display(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())


# 

# In[5]:


department_summary = df.groupby("department").agg(
    employee_count=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

display(department_summary)


# In[6]:


chennai_employees = df[df["city"] == "Chennai"]

print("Employees from Chennai:")
display(chennai_employees)


# In[7]:


get_ipython().run_line_magic('timeit', 'df["salary"].mean()')


# In[ ]:


## 4. Findings

- IT has the highest employee count with 3 employees.
- Finance has the highest average salary.
- Four employees are from Chennai.
- The overall average salary is 58,500.
- The highest individual salary is 90,000.


# 
