# Write a program to create a new string made of the middle three characters of an input string of odd length.

def middle_three(string):
    middle = len(string) // 2
    return string[middle - 1:middle + 2]


if __name__ == "__main__":
    string = input("Enter an odd-length string: ")

    if len(string) >= 3 and len(string) % 2 != 0:
        print("Middle three characters:", middle_three(string))
    else:
        print("Please enter a string of odd length (at least 3 characters).")
