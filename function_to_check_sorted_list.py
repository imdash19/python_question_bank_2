# Create a function that determines if a list of numbers is sorted in non-decreasing (ascending) order. Return True if it is, and False otherwise.

def is_sorted(numbers):
    return numbers == sorted(numbers)


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    result = is_sorted(numbers)

    print("Is the list sorted:", result)
