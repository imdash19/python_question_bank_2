# Write a check to see if a certain value exists within a list and print a message based on the result.

def check_element(numbers, value):
    if value in numbers:
        print("Element exists in the list.")
    else:
        print("Element does not exist in the list.")


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
    value = int(input("Enter the value to search: "))

    check_element(numbers, value)
