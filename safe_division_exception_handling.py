# Write a function divide_numbers(a, b) that handles ZeroDivisionError and TypeError (if the user passes a string). Use a finally block to print “Operation complete” regardless of the outcome.

def divide_numbers(a, b):
    try:
        result = a / b
        print("Result:", result)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except TypeError:
        print("Error: Please enter numeric values.")

    finally:
        print("Operation complete")


a = input("Enter first number: ")
b = input("Enter second number: ")

try:
    a = float(a)
    b = float(b)
    divide_numbers(a, b)
except ValueError:
    print("Error: Invalid input. Please enter numbers.")
    print("Operation complete")
