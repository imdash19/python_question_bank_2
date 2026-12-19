# Write a program to count all letters, digits, and special symbols from a given string.

def count_characters(string):
    letters = 0
    digits = 0
    special_symbols = 0

    for char in string:
        if char.isalpha():
            letters += 1
        elif char.isdigit():
            digits += 1
        else:
            special_symbols += 1

    return letters, digits, special_symbols


if __name__ == "__main__":
    string = input("Enter a string: ")

    letters, digits, special_symbols = count_characters(string)

    print("Letters:", letters)
    print("Digits:", digits)
    print("Special Symbols:", special_symbols)
