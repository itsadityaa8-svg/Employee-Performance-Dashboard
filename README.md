# Employee Performance Dashboard (PS No. 65)

## Overview
A Python console dashboard that reads employee performance data from a CSV file, validates ratings, calculates department summaries, identifies top performers, categorizes employees, and plots charts.

## Requirements
- Python 3.9 or newer
- pandas
- matplotlib

Install the libraries:
```bash
python -m pip install pandas matplotlib
```

## Run
Keep `employee_dashboard.py` and `employees.csv` in the same folder. Open a terminal in that folder and run:
```bash
python employee_dashboard.py
```

If `employees.csv` is missing, the program creates a sample file automatically.

## CSV format
The first row must contain exactly these required column names:
`Name,Department,Rating,Projects`

- Rating must be a number from 1 to 5.
- Projects must be a non-negative number.
- Invalid rows are skipped and the program reports how many were skipped.

## Menu
1. Department-wise average rating (bar chart)
2. Top performer(s)
3. Performance category count (pie chart)
4. Total projects by department (bar chart)
5. Exit

## Performance categories
- 4.5 to 5.0: Outstanding
- 3.5 to below 4.5: Good
- 2.5 to below 3.5: Average
- Below 2.5: Needs Improvement

## Test the invalid-input case
Add a row such as `Rohit,IT,7,5` to the CSV. On the next run, the program will report the invalid row and skip it.
