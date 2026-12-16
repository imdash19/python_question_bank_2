# Write a program to create a new string made of an input string’s first, middle, and last characters.

def create_string(string):
    first = string[0]
    middle = string[len(string) // 2]
    last = string[-1]

    return first + middle + last


if __name__ == "__main__":
    string = input("Enter a string: ")

    if string:
        result = create_string(string)
        print("New String:", result)
    else:
        print("Please enter a non-empty string.")
