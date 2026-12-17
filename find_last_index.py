# Write a program to find the last index of the substring “Emma” in a given string.

def find_last_index(string):
    return string.rfind("Emma")


if __name__ == "__main__":
    string = input("Enter a string: ")

    index = find_last_index(string)

    if index != -1:
        print("Last index of Emma:", index)
    else:
        print("Emma not found in the string.")
