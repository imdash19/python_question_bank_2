# Remove all duplicate values from a list while keeping only one instance of each element.

def remove_duplicates(numbers):
    return list(dict.fromkeys(numbers))


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    result = remove_duplicates(numbers)

    print("List after removing duplicates:", result)
