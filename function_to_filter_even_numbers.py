# Given a list of integers, use list comprehension to create a new list that contains only the even numbers from the original list.

def get_even_numbers(numbers):
    return [num for num in numbers if num % 2 == 0]


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    result = get_even_numbers(numbers)

    print("Even numbers:", result)
