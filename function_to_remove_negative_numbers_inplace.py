# Write a function that removes all negative numbers from a list without creating a new list. You must modify the original list object directly.

def remove_negative_numbers(numbers):
    numbers[:] = [num for num in numbers if num >= 0]
    return numbers


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    remove_negative_numbers(numbers)

    print("Updated list:", numbers)
