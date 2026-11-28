# PROJECT REPORT
## Employee Performance Dashboard
**PS No.:** 65  
**Language:** Python 3  
**Libraries:** Pandas, Matplotlib  

### 1. Introduction
Employee performance data is useful for understanding how employees and departments are performing. This project provides a simple console dashboard that reads employee records from a CSV file and presents useful summaries and charts.

### 2. Problem Statement
Build a console dashboard that analyses employee performance data. It should display department-wise average ratings, identify the top performer, assign performance categories, and show total projects by department.

### 3. Objectives
- Read employee information from a CSV file using Pandas.
- Validate ratings and skip invalid rows with a message.
- Calculate department-wise average ratings and project totals.
- Find the employee or employees with the highest rating.
- Categorize employees based on their rating.
- Display charts using Matplotlib.

### 4. Tools and Technologies
- Python 3: programming language.
- Pandas: CSV reading, validation, grouping, and calculations.
- Matplotlib: bar and pie charts.

### 5. Input Data
The CSV file contains four columns: Name, Department, Rating, Projects. Ratings must be from 1 to 5, and project counts must be non-negative.

### 6. Performance Categories
| Rating | Category |
|---|---|
| 4.5–5.0 | Outstanding |
| 3.5–below 4.5 | Good |
| 2.5–below 3.5 | Average |
| Below 2.5 | Needs Improvement |

### 7. Modules / Menu Options
1. Department-wise average rating with a bar chart.
2. Top performer(s), including rating and category.
3. Employee count by performance category with a pie chart.
4. Total projects per department with a bar chart.
5. Exit the program.

### 8. Validation and Error Handling
The program checks that all required columns exist. Rating and project values are converted to numeric values. Missing names/departments, ratings outside 1–5, and invalid or negative project counts are skipped. The user is informed about skipped rows. Invalid menu choices are also handled.

### 9. Expected Results for Sample Data
- Department averages: HR = 3.00, IT = 4.00, Sales = 3.00.
- Top performer: Amit (IT), rating 4.5, category Outstanding.
- Categories: Outstanding = 1, Good = 2, Average = 1, Needs Improvement = 1.
- Project totals: HR = 8, IT = 14, Sales = 4.
- Charts: Average Rating by Department, Employee Performance Categories, and Projects per Department.

### 10. Conclusion
The Employee Performance Dashboard converts raw CSV data into readable summaries and visual charts. It demonstrates file handling, data validation, grouping, conditional logic, functions, loops, and data visualization in Python.
