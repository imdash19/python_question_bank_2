# Given a string, run a loop to calculate the sum and average of the digits that appear in the string. Ignore all other characters.

def calculate_sum_average(string):
    total = 0
    count = 0

    for char in string:
        if char.isdigit():
            total += int(char)
            count += 1

    if count > 0:
        average = total / count
    else:
        average = 0

    return total, average


if __name__ == "__main__":
    string = input("Enter a string: ")

    total, average = calculate_sum_average(string)

    print("Sum of digits:", total)
    print("Average of digits:", average)
