# Write a program to check if a string is a palindrome (reads the same forward and backward).

def is_palindrome(string):
    return string == string[::-1]


if __name__ == "__main__":
    string = input("Enter a string: ")

    if is_palindrome(string):
        print("The string is a palindrome.")
    else:
        print("The string is not a palindrome.")
