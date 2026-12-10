# Create an outer function that accepts two parameters, a and b. Inside, create an inner function that calculates the addition of a and b. The outer function should then add 5 to that sum and return the final result.

def outer_function(a, b):
    def inner_function():
        return a + b

    result = inner_function()
    return result + 5


if __name__ == "__main__":
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    result = outer_function(num1, num2)

    print("Final Result:", result)
