# Write a program to remove all special symbols and punctuation from a given string.

def remove_special_symbols(string):
    result = ""

    for char in string:
        if char.isalnum() or char.isspace():
            result += char

    return result


if __name__ == "__main__":
    string = input("Enter a string: ")

    result = remove_special_symbols(string)

    print("String without special symbols:", result)
