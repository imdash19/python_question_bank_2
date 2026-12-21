# Write a program to replace every special symbol (punctuation) in a string with a specific character, like #.

import string


def replace_special_symbols(text):
    result = ""

    for char in text:
        if char in string.punctuation:
            result += "#"
        else:
            result += char

    return result


if __name__ == "__main__":
    text = input("Enter a string: ")

    result = replace_special_symbols(text)

    print("Updated String:", result)
