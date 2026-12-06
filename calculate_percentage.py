# Ask the user for a numerator and a denominator. Calculate the percentage (numerator/denominator * 100) and display it with exactly two decimal places followed by a percent sign.

numerator = float(input("Enter the numerator: "))
denominator = float(input("Enter the denominator: "))

if denominator == 0:
    print("Denominator cannot be zero.")
else:
    percentage = (numerator / denominator) * 100
    print("Percentage: {:.2f}%".format(percentage))
