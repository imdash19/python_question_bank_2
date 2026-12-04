# Write a script that prints a hollow triangle of height N. The edges should consist of stars (*), but the interior should be empty space.

def print_hollow_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, 2 * n):
            if j == n - i + 1 or j == n + i - 1 or i == n:
                print("*", end="")
            else:
                print(" ", end="")
        print()


n = int(input("Enter the height of the triangle: "))

if n <= 0:
    print("Please enter a positive number.")
else:
    print_hollow_triangle(n)
