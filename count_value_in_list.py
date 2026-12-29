# Find out how many times a specific value appears in a list.

def count_value(numbers, value):
    return numbers.count(value)


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
    value = int(input("Enter the value to count: "))

    result = count_value(numbers, value)

    print("Number of occurrences:", result)
