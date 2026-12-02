import os
import csv
import json
import requests
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("API_KEY")
print("API key loaded:", API_KEY is not None)

import csv
import json
# Read employee data
employees = []
with open("data/employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["salary"] = int(row["salary"])
        employees.append(row)
print("Rows read:", len(employees))

# Write employees.json
with open("output/employees.json", "w") as file:
    json.dump(employees, file, indent=4)
print("employees.json created successfully")

# Filter employees earning above 50000
high_earners = []
for employee in employees:
    if employee["salary"] > 50000:
        high_earners.append(employee)

# Write high_earners.csv
with open("output/high_earners.csv", "w", newline="") as file:
    fieldnames = ["id", "name", "department", "salary", "city"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(high_earners)
print("High earners:", len(high_earners))
print("high_earners.csv created successfully")


# Connect to JSONPlaceholder API
url = "https://jsonplaceholder.typicode.com/users"
try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    users = response.json()
    print("\nFirst 3 API Users:")
    for user in users[:3]:
        print(
            user.get("id"),
            "-",
            user.get("name"),
            "-",
            user.get("email")
        )
except requests.exceptions.Timeout:
    print("Error: API request timed out")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed")
except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)


# Test 404 Not Found error
url = "https://jsonplaceholder.typicode.com/users/9999"
try:
    response = requests.get(url, timeout=5)
    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()
except requests.exceptions.Timeout:
    print("Error: Request timed out")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed")
except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)


# Fetch users and extract nested JSON data
url = "https://jsonplaceholder.typicode.com/users"
try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    users = response.json()
    user_details = []
    for user in users:
        details = {
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        }
        user_details.append(details)
    # Save extracted data into users.json
    with open("output/users.json", "w") as file:
        json.dump(user_details, file, indent=4)
    print("users.json created successfully")
except requests.exceptions.Timeout:
    print("Error: Request timed out")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed")
except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)
    