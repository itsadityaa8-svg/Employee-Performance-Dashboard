"""
Employee Performance Dashboard
PS No.: 65
Project: Employee Performance Dashboard

Requirements:
    pip install pandas matplotlib

Run:
    python employee_dashboard.py
"""

import csv
import os
import sys
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "employees.csv"
VALID_CATEGORIES = [
    (4.5, 5.0, "Outstanding"),
    (3.5, 4.5, "Good"),
    (2.5, 3.5, "Average"),
    (0.0, 2.5, "Needs Improvement"),
]


def get_category(rating):
    """Return the performance category for a valid rating."""
    if rating >= 4.5:
        return "Outstanding"
    if rating >= 3.5:
        return "Good"
    if rating >= 2.5:
        return "Average"
    return "Needs Improvement"


def create_sample_csv():
    """Create a sample CSV when no employee file is found."""
    sample_rows = [
        ["Name", "Department", "Rating", "Projects"],
        ["Amit", "IT", "4.5", "8"],
        ["Riya", "IT", "3.5", "6"],
        ["Neha", "HR", "4.0", "5"],
        ["Karan", "HR", "2.0", "3"],
        ["Sita", "Sales", "3.0", "4"],
    ]
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(sample_rows)
    print(f"\nSample file '{CSV_FILE}' created.")


def load_employee_data():
    """Load and validate CSV records; invalid records are skipped."""
    if not os.path.exists(CSV_FILE):
        create_sample_csv()

    try:
        data = pd.read_csv(CSV_FILE)
    except Exception as error:
        print(f"Could not read CSV file: {error}")
        return pd.DataFrame(columns=["Name", "Department", "Rating", "Projects"])

    required = {"Name", "Department", "Rating", "Projects"}
    if not required.issubset(set(data.columns)):
        missing = required - set(data.columns)
        print("CSV is missing required column(s): " + ", ".join(sorted(missing)))
        print("Required columns: Name, Department, Rating, Projects")
        return pd.DataFrame(columns=["Name", "Department", "Rating", "Projects"])

    data = data[["Name", "Department", "Rating", "Projects"]].copy()
    data["Rating"] = pd.to_numeric(data["Rating"], errors="coerce")
    data["Projects"] = pd.to_numeric(data["Projects"], errors="coerce")

    valid = (
        data["Name"].notna()
        & data["Department"].notna()
        & data["Rating"].between(1, 5, inclusive="both")
        & data["Projects"].notna()
        & (data["Projects"] >= 0)
    )
    invalid_count = int((~valid).sum())
    if invalid_count:
        print(f"\nValidation: {invalid_count} invalid row(s) skipped.")

    data = data.loc[valid].copy()
    data["Name"] = data["Name"].astype(str).str.strip()
    data["Department"] = data["Department"].astype(str).str.strip()
    data = data[(data["Name"] != "") & (data["Department"] != "")]
    data["Rating"] = data["Rating"].astype(float)
    data["Projects"] = data["Projects"].astype(int)
    data["Category"] = data["Rating"].apply(get_category)
    return data


def show_department_averages(data):
    """Show department averages and display a bar chart."""
    if data.empty:
        print("No valid employee records to display.")
        return

    summary = data.groupby("Department")["Rating"].mean().sort_index()
    print("\nDEPARTMENT-WISE AVERAGE RATING")
    for department, average in summary.items():
        print(f"{department}: {average:.2f}")

    summary.plot(kind="bar", color="steelblue", edgecolor="black")
    plt.title("Average Rating by Department")
    plt.xlabel("Department")
    plt.ylabel("Average Rating (1 to 5)")
    plt.ylim(0, 5)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()


def show_top_performer(data):
    """Show employee(s) with the highest rating."""
    if data.empty:
        print("No valid employee records to display.")
        return

    highest = data["Rating"].max()
    top = data[data["Rating"] == highest]
    print("\nTOP PERFORMER(S)")
    for _, employee in top.iterrows():
        print(
            f"{employee['Name']} ({employee['Department']}) | "
            f"Rating: {employee['Rating']:.1f} | "
            f"Category: {employee['Category']}"
        )


def show_categories(data):
    """Show employee counts in each performance category and pie chart."""
    if data.empty:
        print("No valid employee records to display.")
        return

    order = ["Outstanding", "Good", "Average", "Needs Improvement"]
    counts = data["Category"].value_counts().reindex(order, fill_value=0)
    print("\nEMPLOYEE PERFORMANCE CATEGORIES")
    for category, count in counts.items():
        names = data.loc[data["Category"] == category, "Name"].tolist()
        names_text = ", ".join(names) if names else "None"
        print(f"{category}: {count} ({names_text})")

    nonzero = counts[counts > 0]
    if not nonzero.empty:
        nonzero.plot(kind="pie", autopct="%1.1f%%", startangle=90)
        plt.title("Employee Performance Categories")
        plt.ylabel("")
        plt.tight_layout()
        plt.show()


def show_projects_by_department(data):
    """Show total projects by department and display a bar chart."""
    if data.empty:
        print("No valid employee records to display.")
        return

    totals = data.groupby("Department")["Projects"].sum().sort_index()
    print("\nTOTAL PROJECTS PER DEPARTMENT")
    for department, total in totals.items():
        print(f"{department}: {total}")

    totals.plot(kind="bar", color="darkorange", edgecolor="black")
    plt.title("Projects per Department")
    plt.xlabel("Department")
    plt.ylabel("Total Projects")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()


def show_menu():
    print("\n" + "=" * 48)
    print("       EMPLOYEE PERFORMANCE DASHBOARD")
    print("=" * 48)
    print("1. Department-wise average rating")
    print("2. Top performer")
    print("3. Performance categories")
    print("4. Projects per department")
    print("5. Exit")


def main():
    print("Employee Performance Dashboard | PS No. 65")
    data = load_employee_data()
    if data.empty:
        print("No valid data available. Check employees.csv and try again.")
    else:
        print(f"Loaded {len(data)} valid employee record(s).")

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            show_department_averages(data)
        elif choice == "2":
            show_top_performer(data)
        elif choice == "3":
            show_categories(data)
        elif choice == "4":
            show_projects_by_department(data)
        elif choice == "5":
            print("Thank you for using the dashboard. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
