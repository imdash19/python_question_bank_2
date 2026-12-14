# Write a function apply_operation(func, x, y) that takes another function (func) and two numbers (x, y) as arguments. It should return the result of calling func(x, y). Show how this works by passing in different operations like addition and multiplication.

def apply_operation(func, x, y):
    return func(x, y)


def addition(a, b):
    return a + b


def multiplication(a, b):
    return a * b


if __name__ == "__main__":
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    add_result = apply_operation(addition, num1, num2)
    multiply_result = apply_operation(multiplication, num1, num2)

    print("Addition:", add_result)
    print("Multiplication:", multiply_result)
