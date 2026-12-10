# Create a function show_employee() that accepts an employee’s name and salary. If the salary is not provided in the function call, the function should automatically assign a default value of 9000.

def show_employee(name, salary=9000):
    print("Employee Name:", name)
    print("Employee Salary:", salary)


if __name__ == "__main__":
    name = input("Enter employee name: ")
    salary = input("Enter employee salary (press Enter for default): ")

    if salary:
        show_employee(name, float(salary))
    else:
        show_employee(name)
