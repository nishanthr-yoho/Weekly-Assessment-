# Task 3 – NumPy, Pandas and Matplotlib

## Project Overview
This project demonstrates Python data analysis using NumPy, Pandas and Matplotlib.

## Concepts Covered
- NumPy arrays, shape, axis operations and broadcasting.
- Weighted scores using `np.dot()`.
- Pandas DataFrame loading and exploration.
- Data cleaning: median imputation, duplicate removal and data types.
- Department analysis using `groupby()` and `agg()`.
- Inner, left and outer joins using `merge()`.
- Data visualization using Matplotlib.

## Dataset
- `employees.csv` – employee information with missing salaries and a duplicate row.
- `departments.csv` – department heads and budgets, including a department without employees.

## Visualizations
1. Bar chart – Employee count by department.
2. Histogram – Salary distribution.
3. Scatter plot – Employee ID vs salary.
4. Line chart – Salary by employee.

All charts are saved in the `charts/` folder.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python task3.py
```

## Expected Results
- 8 unique employee records after cleaning.
- 2 missing salaries filled using the median.
- 1 duplicate row removed.
- Department headcount: Sales 2, HR 2, IT 3, Finance 1.
- Marketing identified as a department without employees.

## Tools Used
Python, NumPy, Pandas, Matplotlib and VS Code.
