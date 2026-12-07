# Ask the user for a number. Print this number padded with leading zeros so the total width is exactly 5 digits.

num = int(input("Enter a number: "))

print("{:05d}".format(num))
