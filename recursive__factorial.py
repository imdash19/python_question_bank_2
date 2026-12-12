# Write a recursive function to calculate the factorial of a non-negative integer.

def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


if __name__ == "__main__":
    num = int(input("Enter a non-negative integer: "))

    if num < 0:
        print("Please enter a non-negative integer.")
    else:
        result = factorial(num)
        print("Factorial:", result)
