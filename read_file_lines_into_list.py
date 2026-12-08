# Read an existing file test.txt and store every line as an individual element in a Python list.

def read_file():
    with open("test.txt", "r") as file:
        lines = file.readlines()

    lines = [line.strip() for line in lines]

    return lines


if __name__ == "__main__":
    result = read_file()
    print("List of lines:", result)
