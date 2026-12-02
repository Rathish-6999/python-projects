# Task 1: Python Core, OOP and Errors
# 1. Function with *args and **kwargs
def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)
    if "cap" in options:
        result = min(result, options["cap"])
    return result
print("Bonus:", bonus(50000, 0.1, 500, 1000, cap=6000))

# Custom exception
class InvalidSalaryError(Exception):
    pass

# 2. Employee class
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary
    def annual_salary(self):
        return self.salary * 12
    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"

# Create an Employee object
employee = Employee("Arun", 30000)
print(employee.get_details())
print("Annual Salary:", employee.annual_salary())


# 3. Manager class with inheritance
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size
    def get_details(self):
        return f"Manager: {self.name}, Salary: {self.salary}, Team Size: {self.team_size}"
# Create a Manager object
manager = Manager("Priya", 60000, 5)
print(manager.get_details())


# 4. Exception handling
try:
    invalid_employee = Employee("Test", -500)
except InvalidSalaryError as e:
    print("Error:", e)
finally:
    print("Transaction finished")


# 5. Read employee data from CSV
import csv
with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)
    employees = list(reader)
print("Employee Data:")
for emp in employees:
    print(emp)

# Convert salary into integer
for emp in employees:
    emp["salary"] = int(emp["salary"])

# 6. List comprehension - salary above 50000
above_50000 = [
    emp["name"] for emp in employees
    if emp["salary"] > 50000
]
print("Above 50000:", above_50000)

# 7. Map and lambda - add 10% raise
raised_salaries = list(
    map(lambda emp: emp["salary"] * 1.10, employees)
)
print("10% Raised Salaries:", raised_salaries)

# 8. Filter - Chennai employees
chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)
chennai_names = [emp["name"] for emp in chennai_employees]
print("Chennai:", chennai_names)


# 9. For loop with continue and break
print("Loop demonstration:")
for emp in employees:
    salary = emp["salary"]
    if salary == 0:
        continue
    if salary > 85000:
        print("Stopping at:", emp["name"])
        break
    print(emp["name"], salary)
