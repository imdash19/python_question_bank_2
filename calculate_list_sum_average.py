# Calculate the total sum of all integers in a list and find the arithmetic mean (average).

def calculate_sum_average(numbers):
    total = sum(numbers)

    if len(numbers) > 0:
        average = total / len(numbers)
    else:
        average = 0

    print("Sum:", total)
    print("Average:", average)


if __name__ == "__main__":
    numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
    calculate_sum_average(numbers)
