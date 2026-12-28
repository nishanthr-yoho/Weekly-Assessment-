# Week 1 Assessment – Git, Terminal and Notebook

## Project Overview
This project demonstrates Git version control, terminal operations, Jupyter Notebook analysis and Python scripting.

## Folder Structure
- `data/` – Employee CSV dataset and backup.
- `notebooks/` – Jupyter Notebook analysis.
- `reports/` – Backup dataset and reports.
- `src/` – Exported Python script.

## Setup Instructions

Install required packages:

```bash
python -m pip install pandas numpy matplotlib notebook nbconvert ipykernel
```

Open the notebook:

```bash
jupyter notebook notebooks/employee_analysis.ipynb
```

Export notebook to Python:

```bash
python -m jupyter nbconvert --to script notebooks/employee_analysis.ipynb --output employee_analysis --output-dir src
```

## Five-Line Summary of Findings

1. The dataset contains 8 employees.
2. IT has the highest employee count with 3 employees.
3. Finance has the highest average salary.
4. Four employees are from Chennai.
5. The overall average salary is ₹58,500.

## Git Workflow
- Main branch: `main`
- Feature branch: `feature/analysis`
- Changes are committed in small steps and submitted through a Pull Request.
