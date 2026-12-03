# Write a script that reads a text file and prints the total number of lines, words, and characters (including spaces).

filename = input("Enter file name: ")

try:
    with open(filename, "r") as file:
        content = file.read()

    lines = content.splitlines()
    words = content.split()
    characters = len(content)

    print("Total Lines:", len(lines))
    print("Total Words:", len(words))
    print("Total Characters:", characters)

except FileNotFoundError:
    print("Error: File not found.")
