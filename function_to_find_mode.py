# Create a script that identifies the “Mode” of a list—the element that appears most frequently. If there is a tie, returning one of the top elements is sufficient for this exercise.

def find_mode(numbers):
    if not numbers:
        return None

    mode = max(numbers, key=numbers.count)

    return mode


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    result = find_mode(numbers)

    if result is not None:
        print("Mode:", result)
    else:
        print("The list is empty.")
