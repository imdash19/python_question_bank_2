# Write a program to remove the character at index i from a string.

def remove_character(string, i):
    return string[:i] + string[i + 1:]


if __name__ == "__main__":
    string = input("Enter a string: ")
    i = int(input("Enter the index to remove: "))

    if 0 <= i < len(string):
        result = remove_character(string, i)
        print("New String:", result)
    else:
        print("Invalid index.")
