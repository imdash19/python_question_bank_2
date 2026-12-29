# Given a list of numbers, create a new list where each number is replaced by its square (n2) using a single line of code (a list comprehension).

def square_numbers(numbers):
    return [num ** 2 for num in numbers]


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    result = square_numbers(numbers)

    print("Squared numbers:", result)
