# Open a file and display only the fourth line of the content.

def display_fourth_line():
    try:
        with open("test.txt", "r") as file:
            lines = file.readlines()

        if len(lines) >= 4:
            print("Fourth line:", lines[3].strip())
        else:
            print("File contains fewer than four lines.")

    except FileNotFoundError:
        print("File not found.")


if __name__ == "__main__":
    display_fourth_line()
