# Use the .partition() method to split a string into three parts: the part before a separator, the separator itself, and the part after it.

def partition_string(string, separator):
    return string.partition(separator)


if __name__ == "__main__":
    string = input("Enter a string: ")
    separator = input("Enter the separator: ")

    result = partition_string(string, separator)

    print("Part before separator:", result[0])
    print("Separator:", result[1])
    print("Part after separator:", result[2])
