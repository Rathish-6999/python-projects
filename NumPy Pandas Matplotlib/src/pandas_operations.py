import pandas as pd
# Create employee data
data = {
    "Name": ["Arun", "Priya", "Rahul", "Divya", "Karthik"],
    "Department": ["Sales", "HR", "IT", "IT", "Finance"],
    "Salary": [30000, 45000, 60000, 75000, 90000]
}
# Create DataFrame
df = pd.DataFrame(data)
# Display employee data
print("Employee Data:")
print(df)
# Display first 3 rows
print("\nFirst 3 Employees:")
print(df.head(3))
# Calculate average salary
print("\nAverage Salary:", df["Salary"].mean())
# Filter employees with salary above 50000
high_salary = df[df["Salary"] > 50000]
print("\nEmployees with Salary Above 50000:")
print(high_salary)