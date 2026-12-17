# Write a program to split a given string on hyphens and display each substring.

def split_string(string):
    substrings = string.split("-")

    for substring in substrings:
        print(substring)


if __name__ == "__main__":
    string = input("Enter a hyphen-separated string: ")

    split_string(string)
