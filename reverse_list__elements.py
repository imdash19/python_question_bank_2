# Take a list and reverse the order of its elements.

def reverse_list(numbers):
    numbers.reverse()
    return numbers


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    print("Reversed list:", reverse_list(numbers))
