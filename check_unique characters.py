# Write a function to determine if a string has all unique characters. Return True if every character appears only once, otherwise return False.

def has_unique_characters(string):
    return len(string) == len(set(string))


if __name__ == "__main__":
    string = input("Enter a string: ")
    print(has_unique_characters(string))
