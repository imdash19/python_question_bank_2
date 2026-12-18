# Remove every single space from a given string, including spaces between words.

def remove_spaces(string):
    return string.replace(" ", "")


if __name__ == "__main__":
    string = input("Enter a string: ")

    result = remove_spaces(string)

    print("String without spaces:", result)
