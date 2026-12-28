
# TASK 1: Python Core, OOP and Errors

# 1. Functions, *args and **kwargs

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result


print("Bonus:", bonus(50000, 0.1, 1000, 2000, cap=7000))


# 2. OOP - Employee Class

class InvalidSalaryError(Exception):
    pass


class Employee:

    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


# 3. Inheritance - Manager Class

class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Name: {self.name}, Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


# Employee object
emp = Employee("Arun", 30000)

print("\nEmployee Details:")
print(emp.get_details())
print("Annual Salary:", emp.annual_salary())


# Manager object
manager = Manager("Priya", 60000, 5)

print("\nManager Details:")
print(manager.get_details())


# 4. Custom Exception - try, except and finally

try:
    emp2 = Employee("Test", -500)

except InvalidSalaryError as e:
    print("\nError:", e)

finally:
    print("Transaction finished")


# 5. Employee Data

employees = [
    {"id": 1, "name": "Arun", "department": "Sales",
     "salary": 30000, "city": "Chennai"},

    {"id": 2, "name": "Priya", "department": "HR",
     "salary": 45000, "city": "Chennai"},

    {"id": 3, "name": "Rahul", "department": "IT",
     "salary": 60000, "city": "Bangalore"},

    {"id": 4, "name": "Divya", "department": "IT",
     "salary": 75000, "city": "Chennai"},

    {"id": 5, "name": "Karthik", "department": "Finance",
     "salary": 90000, "city": "Mumbai"},

    {"id": 6, "name": "Meena", "department": "Sales",
     "salary": 52000, "city": "Bangalore"},

    {"id": 7, "name": "Suresh", "department": "IT",
     "salary": 68000, "city": "Chennai"},

    {"id": 8, "name": "Anitha", "department": "HR",
     "salary": 48000, "city": "Mumbai"}
]


# 6. List Comprehension - Salary above 50000

above_50000 = [
    emp["name"] for emp in employees
    if emp["salary"] > 50000
]

print("\nAbove 50000:", above_50000)


# 7. Map and Lambda - Add 10% Raise

raised_salaries = list(
    map(lambda emp: emp["salary"] * 1.10, employees)
)

print("\nSalaries after 10% raise:", raised_salaries)


# 8. Filter - Chennai Employees

chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)

chennai_names = [emp["name"] for emp in chennai_employees]

print("\nChennai:", chennai_names)


# 9. For Loop - Continue and Break

print("\nFor Loop Output:")

salaries = [30000, 0, 45000, 90000, 60000]

for salary in salaries:

    if salary == 0:
        continue

    print("Salary:", salary)

    if salary > 85000:
        print("Stopping after salary above 85000")
        break
