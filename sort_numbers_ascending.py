# Sort a list of numbers in ascending order (lowest to highest).

def sort_ascending(numbers):
    return sorted(numbers)


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    print("Sorted list:", sort_ascending(numbers))
