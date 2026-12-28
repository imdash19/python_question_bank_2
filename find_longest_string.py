# In a list of strings, identify which string has the most characters.

def find_longest_string(strings):
    if not strings:
        return None

    longest = strings[0]

    for string in strings:
        if len(string) > len(longest):
            longest = string

    return longest


if __name__ == "__main__":
    strings = input("Enter strings separated by spaces: ").split()

    result = find_longest_string(strings)

    if result:
        print("String with the most characters:", result)
    else:
        print("The list is empty.")
