# Create a copy of an existing list so that modifying the copy does not change the original.

def copy_list(numbers):
    copied_list = numbers.copy()

    copied_list.append(100)

    print("Original list:", numbers)
    print("Copied list:", copied_list)


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
    copy_list(numbers)
