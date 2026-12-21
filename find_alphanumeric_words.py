# Write a program to find and print words from a string that contain both letters and numbers.

def find_alphanumeric_words(string):
    words = string.split()

    for word in words:
        if any(char.isalpha() for char in word) and any(char.isdigit() for char in word):
            print(word)


if __name__ == "__main__":
    string = input("Enter a string: ")

    print("Words containing both letters and numbers:")

    find_alphanumeric_words(string)
