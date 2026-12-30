# Given two lists of strings, combine them index-by-index to form a single list of concatenated strings.

def combine_strings(list1, list2):
    return [a + b for a, b in zip(list1, list2)]


if __name__ == "__main__":
    list1 = input("Enter first list of strings separated by spaces: ").split()
    list2 = input("Enter second list of strings separated by spaces: ").split()

    result = combine_strings(list1, list2)

    print("Combined list:", result)
