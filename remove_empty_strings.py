# Take a list of strings that contains empty entries ("") and remove them to keep only the valid text.

def remove_empty_strings(strings):
    return [string for string in strings if string != ""]


if __name__ == "__main__":
    strings = input("Enter strings separated by spaces: ").split()

    result = remove_empty_strings(strings)

    print("Updated list:", result)
