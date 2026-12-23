# Write a program to remove all duplicate characters from a string while keeping the remaining characters in their original order.

def remove_duplicates(string):
    result = ""

    for char in string:
        if char not in result:
            result += char

    return result


if __name__ == "__main__":
    string = input("Enter a string: ")
    print("String after removing duplicates:", remove_duplicates(string))
