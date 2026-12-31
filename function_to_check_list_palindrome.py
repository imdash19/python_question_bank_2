# Determine if a list reads the same forward and backward. The function should return True if it is a palindrome and False otherwise.

def is_palindrome(items):
    return items == items[::-1]


if __name__ == "__main__":
    items = input("Enter list elements separated by spaces: ").split()

    result = is_palindrome(items)

    print("Is palindrome:", result)
