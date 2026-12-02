#!/usr/bin/env python
# coding: utf-8

# # Employee Data Analysis
# 
# ## 1. Introduction
# 
# This project analyzes employee information using Python and Pandas.
# 
# ## 2. Objectives
# 
# - Understand employee data.
# - Calculate average salary.
# - Analyze department-wise salary.
# - Identify employees from Chennai.
# - Find employees earning above 50000.

# In[1]:


import pandas as pd
import numpy as np

# Load employee dataset
df = pd.read_csv("../data/employees.csv")

# Display first five rows
df.head()


# ## 3. Dataset Information
# 
# This section displays the structure and statistical information of the employee dataset.

# In[2]:


# Display dataset shape
print("Dataset Shape:", df.shape)

# Display dataset information
df.info()

# Display statistical summary
df.describe()


# ## 4. Salary Analysis
# 
# This section calculates the overall average salary and department-wise average salary.

# In[3]:


# Overall average salary
print("Average Salary:", df["salary"].mean())

# Department-wise average salary
print("\nDepartment-wise Average Salary:")
print(df.groupby("department")["salary"].mean())


# ## 5. City-wise Employee Analysis
# 
# This section identifies employees working in Chennai.

# In[4]:


chennai_employees = df[df["city"] == "Chennai"]

print("Employees from Chennai:")
print(chennai_employees[["name", "department"]])


# ## 6. Salary Filtering
# 
# This section identifies employees earning more than 50000.

# In[5]:


high_salary = df[df["salary"] > 50000]

print("Employees earning above 50000:")
print(high_salary)

print("\nTotal Employees:", len(high_salary))


# ## 7. Performance Measurement
# 
# The %timeit magic command measures the execution time of a Python statement.

# In[6]:


get_ipython().run_line_magic('timeit', 'df["salary"].mean()')


# ## 8. Conclusion
# 
# 1. The dataset contains 8 employees and 5 columns.
# 2. The overall average salary is 58500.
# 3. The IT department has the highest average salary.
# 4. Four employees are from Chennai.
# 5. Five employees earn more than 50000.

# 
