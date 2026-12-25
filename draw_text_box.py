# Write a function boxed(text, width) that wraps a paragraph to the given width and draws a border of +, -, and | around it, with one space of padding on each side.

import textwrap

def boxed(text, width):
    lines = textwrap.wrap(text, width)

    border = "+" + "-" * (width + 2) + "+"

    print(border)

    for line in lines:
        print("| " + line.ljust(width) + " |")

    print(border)


if __name__ == "__main__":
    text = input("Enter a paragraph: ")
    width = int(input("Enter the width: "))

    boxed(text, width)
