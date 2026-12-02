import matplotlib.pyplot as plt
# Employee data
departments = ["Sales", "HR", "IT", "Finance"]
salaries = [30000, 45000, 67500, 90000]
# Create bar chart
plt.figure(figsize=(8, 5))
plt.bar(departments, salaries, label="Average Salary")
# Add title and labels
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary (INR)")
plt.legend()
# Save chart
plt.savefig("reports/average_salary.png")
# Display chart
plt.show()