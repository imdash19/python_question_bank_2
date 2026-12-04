# Create a script that prints a solid diamond. The user provides the height of the top half, and the program must mirror it to create the bottom half.

def print_diamond(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))

    for i in range(n - 1, 0, -1):
        print(" " * (n - i) + "*" * (2 * i - 1))


height = int(input("Enter the height of the top half: "))

if height <= 0:
    print("Please enter a positive number.")
else:
    print_diamond(height)
