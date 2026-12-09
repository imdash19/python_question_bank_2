# Write a program that opens an existing text file and calculates exactly how many lines of text it contains.

def count_lines():
    try:
        with open("test.txt", "r") as file:
            lines = file.readlines()

        print("Total number of lines:", len(lines))

    except FileNotFoundError:
        print("File not found.")


if __name__ == "__main__":
    count_lines()
