# Write a function that takes a list of strings and an integer k. The function should return a new list containing only the strings that have a length greater than or equal to k.

def filter_strings(strings, k):
    return [string for string in strings if len(string) >= k]


if __name__ == "__main__":
    strings = input("Enter strings separated by spaces: ").split()
    k = int(input("Enter minimum string length: "))

    result = filter_strings(strings, k)

    print("Filtered strings:", result)
