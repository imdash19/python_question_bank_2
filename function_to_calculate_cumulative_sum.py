# Create a function that transforms a list of numbers into their cumulative sum. Each element at index i in the new list should be the sum of all elements from index 0 to i in the original list.

def cumulative_sum(numbers):
    result = []
    total = 0

    for num in numbers:
        total += num
        result.append(total)

    return result


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    result = cumulative_sum(numbers)

    print("Cumulative sum:", result)
