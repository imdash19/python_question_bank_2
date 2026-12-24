# Find the first character in a string that does not repeat anywhere else.

def find_first_non_repeating(string):
    for char in string:
        if string.count(char) == 1:
            return char

    return None


if __name__ == "__main__":
    string = input("Enter a string: ")
    result = find_first_non_repeating(string)

    if result:
        print("First non-repeating character:", result)
    else:
        print("No non-repeating character found.")
