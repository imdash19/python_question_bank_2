# Write a program to toggle the case of all characters in a string (uppercase becomes lowercase and vice versa).

def toggle_case(string):
    return string.swapcase()


if __name__ == "__main__":
    string = input("Enter a string: ")

    result = toggle_case(string)

    print("Toggled String:", result)
