# Given a list, extract a “slice” containing the middle three elements.

def middle_three(numbers):
    if len(numbers) < 3:
        return "List must contain at least 3 elements."

    middle = len(numbers) // 2
    return numbers[middle - 1:middle + 2]

if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    print("Middle three elements:", middle_three(numbers))
