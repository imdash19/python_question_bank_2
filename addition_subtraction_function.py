# Write a function calculation() that accepts two variables and calculates both addition and subtraction. The function must return both results in a single return statement.

def calculation(a, b):
    addition = a + b
    subtraction = a - b

    return addition, subtraction


if __name__ == "__main__":
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    add, sub = calculation(num1, num2)

    print("Addition:", add)
    print("Subtraction:", sub)
