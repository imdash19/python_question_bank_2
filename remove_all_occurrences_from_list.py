# Delete every instance of a specific value from a list.

def remove_value(numbers, value):
    return [num for num in numbers if num != value]


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
    value = int(input("Enter the value to remove: "))

    result = remove_value(numbers, value)

    print("Updated list:", result)
