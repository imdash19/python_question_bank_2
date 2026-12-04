# Write a function to generate the first N rows of Pascal’s Triangle. Each number is the sum of the two numbers directly above it. See print patterns in Python.

def generate_pascals_triangle(n):
    triangle = []

    for i in range(n):
        row = [1] * (i + 1)

        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]

        triangle.append(row)

    return triangle


n = int(input("Enter the number of rows: "))

if n <= 0:
    print("Please enter a positive number.")
else:
    triangle = generate_pascals_triangle(n)

    print("Pascal's Triangle:")
    for row in triangle:
        print(" ".join(map(str, row)).center(n * 4))
