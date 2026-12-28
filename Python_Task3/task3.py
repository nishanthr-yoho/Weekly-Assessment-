import numpy as np

# Marks of 4 students in 3 subjects
marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [90, 88, 92],
    [72, 78, 80]
])

print("Marks Array:")
print(marks)

print("\nArray Shape:")
print(marks.shape)

# Average marks of each student
student_avg = np.mean(marks, axis=1)
print("\nStudent Averages:")
print(student_avg)

# Average marks of each subject
subject_avg = np.mean(marks, axis=0)
print("\nSubject Averages:")
print(subject_avg)

# Add 5 grace marks to every subject
grace_marks = marks + 5
print("\nMarks After Grace Marks:")
print(grace_marks)

# Weighted scores: 40%, 30%, 30%
weights = np.array([0.4, 0.3, 0.3])
weighted_scores = np.dot(marks, weights)

print("\nWeighted Scores:")
print(weighted_scores)


import pandas as pd

# Load employee data
df = pd.read_csv("employees.csv")

# Display first 5 records
print("\nFirst 5 Employees:")
print(df.head())

# Dataset information
print("\nDataset Information:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Using loc
print("\nEmployee using loc:")
print(df.loc[0:2, ["name", "department", "salary"]])

# Using iloc
print("\nEmployee using iloc:")
print(df.iloc[0:3, 0:3])

# Filtering employees with salary above 60000
print("\nEmployees with salary above 60000:")
print(df[df["salary"] > 60000])



# Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicates Before Cleaning:")
print(df.duplicated().sum())

# Fill missing salaries using median
median_salary = df["salary"].median()
df["salary"] = df["salary"].fillna(median_salary)

# Remove duplicate rows
df = df.drop_duplicates()

# Correct data types
df["id"] = df["id"].astype(int)
df["salary"] = df["salary"].astype(float)

# Check after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicates After Cleaning:")
print(df.duplicated().sum())

print("\nCleaned Employee Data:")
print(df)

# Save cleaned dataset
df.to_csv("cleaned_employees.csv", index=False)

print("\nCleaned data saved successfully!")




# Department-wise analysis
department_summary = df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print("\nDepartment-wise Summary:")
print(department_summary)

# Save department summary
department_summary.to_csv("department_summary.csv")

# Check expected headcount
print("\nDepartment Headcount:")
print(department_summary["headcount"])



# Load department details
departments = pd.read_csv("departments.csv")

# INNER JOIN
inner_merge = pd.merge(df, departments, on="department", how="inner")

print("\nINNER JOIN:")
print(inner_merge)

# LEFT JOIN
left_merge = pd.merge(df, departments, on="department", how="left")

print("\nLEFT JOIN:")
print(left_merge)

# OUTER JOIN
outer_merge = pd.merge(df, departments, on="department", how="outer")

print("\nOUTER JOIN:")
print(outer_merge)

# Find departments without employees
departments_without_employees = outer_merge[
    outer_merge["name"].isna()
]

print("\nDepartments Without Employees:")
print(departments_without_employees[["department", "head", "budget"]])

# Save merged results
inner_merge.to_csv("inner_merge.csv", index=False)
left_merge.to_csv("left_merge.csv", index=False)
outer_merge.to_csv("outer_merge.csv", index=False)



import matplotlib.pyplot as plt

# Create charts folder output

# 1. BAR CHART - Employee count by department
plt.figure(figsize=(8, 5))
department_summary["headcount"].plot(
    kind="bar",
    label="Employees"
)
plt.title("Employee Count by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("charts/bar_chart.png")
plt.close()


# 2. HISTOGRAM - Salary distribution
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, label="Salary")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig("charts/histogram.png")
plt.close()


# 3. SCATTER PLOT - Employee ID vs Salary
plt.figure(figsize=(8, 5))
plt.scatter(df["id"], df["salary"], label="Employees")
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("charts/scatter_plot.png")
plt.close()


# 4. LINE CHART - Salary by employee name
plt.figure(figsize=(9, 5))
plt.plot(
    df["name"],
    df["salary"],
    marker="o",
    label="Salary"
)
plt.title("Salary by Employee")
plt.xlabel("Employee Name")
plt.ylabel("Salary")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("charts/line_chart.png")
plt.close()

print("\nAll four charts saved successfully!")