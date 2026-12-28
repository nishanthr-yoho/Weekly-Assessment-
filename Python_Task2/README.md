# Task 2 – Files, APIs and Environment

## Project Overview
This project demonstrates Python file handling, CSV and JSON processing, REST API integration, environment variables, and virtual environment management.

## Technologies Used
- Python
- Requests
- Python-dotenv
- Pandas
- Matplotlib
- NumPy
- JSONPlaceholder API

## Tasks Implemented

### 1. Environment Setup
- Created Python virtual environment.
- Installed required packages using requirements.txt.
- Stored API_KEY in `.env`.
- Added `.env` and virtual environment to `.gitignore`.

### 2. CSV and JSON File Handling
- Read employee records using `csv.DictReader`.
- Generated `employees.json`.
- Filtered employees earning above ₹50,000.
- Generated `high_earners.csv`.

### 3. API Integration
- Used GET request with a 5-second timeout.
- Retrieved user information from JSONPlaceholder.
- Displayed the first three users.
- Handled Timeout, ConnectionError and HTTP 404.

### 4. Nested JSON Processing
- Extracted nested address and geo information using `.get()`.
- Saved processed user information into `users.json`.

## Expected Output

```text
Rows read: 8
High earners: 5

1 - Leanne Graham - Sincere@april.biz
/users/9999 -> 404 Not found
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python task2.py
```

## Project Files

- `employees.csv` – Employee dataset.
- `employees.json` – Converted employee data.
- `high_earners.csv` – Employees earning above ₹50,000.
- `users.json` – Parsed API user information.
- `task2.py` – Main Python program.
- `requirements.txt` – Required Python packages.
- `.env` – Environment variables (not uploaded).
- `.gitignore` – Files excluded from Git.

## Status
Task 2 – Files, APIs and Environment: Completed.