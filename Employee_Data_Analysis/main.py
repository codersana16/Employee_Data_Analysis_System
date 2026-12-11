import pandas as pd
import os

# Load employee data from CSV file
def load_data():
    try:
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(BASE_DIR, "employees.csv")

        df = pd.read_csv(file_path)

        print("\nEmployee data loaded successfully!")
        return df

    except FileNotFoundError:
        print("\nError: employees.csv file not found!")
        return None

# Calculate average salary
def average_salary(df):
    avg = df["Salary"].mean()

    print("\nAverage Employee Salary: Rs.", round(avg, 2))

# Count employees department-wise
def department_count(df):
    count = df["Department"].value_counts()

    print("\nDepartment-wise Employee Count:")
    print(count)

    count.to_csv("department_report.csv", header=["Employee Count"])

    print("\nDepartment report exported successfully!")

# Filter employees above salary threshold
def filter_employees(df):
    try:
        threshold = float(input("\nEnter minimum salary: Rs. "))

        filtered = df[df["Salary"] > threshold]

        if filtered.empty:
            print("\nNo employees found above this salary.")
        else:
            print("\nEmployees earning above Rs.", threshold)
            print(filtered.to_string(index=False))

            filtered.to_csv(
                "filtered_employees.csv",
                index=False
            )

            print("\nFiltered employee data exported successfully!")

    except ValueError:
        print("\nPlease enter a valid salary!")

# Main program
def main():
    print("=" * 45)
    print("     EMPLOYEE DATA ANALYSIS SYSTEM")
    print("=" * 45)

    df = load_data()

    if df is None:
        return

    required_columns = ["Name", "Department", "Salary"]

    if not all(col in df.columns for col in required_columns):
        print("\nError: Required columns are missing!")
        print("Required columns:", required_columns)
        return

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Display Employee Data")
        print("2. Calculate Average Salary")
        print("3. Department-wise Employee Count")
        print("4. Filter Employees by Salary")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            print("\nEmployee Records:")
            print(df.to_string(index=False))

        elif choice == "2":
            average_salary(df)

        elif choice == "3":
            department_count(df)

        elif choice == "4":
            filter_employees(df)

        elif choice == "5":
            print("\nThank you for using Employee Data Analysis System!")
            break

        else:
            print("\nInvalid choice! Please try again.")

if __name__ == "__main__":
    main()