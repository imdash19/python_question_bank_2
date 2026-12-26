# Identify the largest and smallest numerical values within a provided list.

def find_largest_smallest(numbers):
    largest = max(numbers)
    smallest = min(numbers)

    print("Largest number:", largest)
    print("Smallest number:", smallest)


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    if numbers:
        find_largest_smallest(numbers)
    else:
        print("The list is empty.")
