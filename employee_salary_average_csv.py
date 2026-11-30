# Write a script that reads a CSV file containing employee names and salaries. Calculate the average salary and write the results (Original Data + Average) into a new CSV file.

import csv

input_file = input("Enter input CSV filename: ")
output_file = input("Enter output CSV filename: ")

with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)
    employees = list(reader)

if not employees:
    print("No employee records found.")
else:
    total_salary = sum(float(emp["Salary"]) for emp in employees)
    average_salary = total_salary / len(employees)

    with open(output_file, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Name", "Salary"])

        for emp in employees:
            writer.writerow([emp["Name"], emp["Salary"]])

        writer.writerow([])
        writer.writerow(["Average Salary", f"{average_salary:.2f}"])

    print("Results saved successfully to", output_file)
    print(f"Average Salary: {average_salary:.2f}")
