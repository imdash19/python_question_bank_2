# Write a program to find and print words from a string that contain both letters and numbers.

def find_alphanumeric_words(string):
    words = string.split()

    for word in words:
        has_letter = any(char.isalpha() for char in word)
        has_number = any(char.isdigit() for char in word)

        if has_letter and has_number:
            print(word)


if __name__ == "__main__":
    string = input("Enter a string: ")
    find_alphanumeric_words(string)
