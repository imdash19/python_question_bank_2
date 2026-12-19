# Write a program to arrange string characters such that all lowercase letters come first, followed by all uppercase letters.

def arrange_characters(string):
    lowercase = ""
    uppercase = ""

    for char in string:
        if char.islower():
            lowercase += char
        elif char.isupper():
            uppercase += char

    return lowercase + uppercase


if __name__ == "__main__":
    string = input("Enter a string: ")

    result = arrange_characters(string)

    print("Arranged String:", result)
