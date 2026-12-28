
import csv
import json

# Read employees.csv
employees = []

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

print("Rows read:", len(employees))

# Write employees.json
with open("employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)

# Filter high earners
high_earners = [
    emp for emp in employees
    if emp["salary"] > 50000
]

# Write high_earners.csv
with open("high_earners.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["id", "name", "department", "salary", "city"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))




# ==========================================
# TASK 2: API REQUESTS AND ENVIRONMENT
# ==========================================

import os
import requests
from dotenv import load_dotenv

# 1. Load API_KEY from .env

load_dotenv()

API_KEY = os.getenv("API_KEY")

print("\nAPI Key loaded:", API_KEY is not None)


# 2. GET API request

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    print("\nFirst 3 API Users:")

    for user in users[:3]:
        print(
            f'{user.get("id")} - '
            f'{user.get("name")} - '
            f'{user.get("email")}'
        )

except requests.exceptions.Timeout:
    print("Error: API request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)


# 3. Handle 404 Not Found

try:
    error_response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if error_response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        error_response.raise_for_status()

except requests.exceptions.Timeout:
    print("404 request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error during 404 request")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)


# 4. Parse nested JSON using .get()

parsed_users = []

for user in users:

    address = user.get("address", {})
    geo = address.get("geo", {})
    company = user.get("company", {})

    user_data = {
        "id": user.get("id"),
        "name": user.get("name"),
        "email": user.get("email"),
        "city": address.get("city"),
        "latitude": geo.get("lat"),
        "longitude": geo.get("lng"),
        "company": company.get("name")
    }

    parsed_users.append(user_data)


# 5. Save parsed data to users.json

with open("users.json", "w", encoding="utf-8") as file:
    json.dump(parsed_users, file, indent=4)

print("\nNested user data saved to users.json")



# Test API error handling

print("\n--- API Error Handling ---")

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

    response.raise_for_status()

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.HTTPError:
    print("Error: HTTP request failed")
