# Write a script to swap the positions of two elements in a list based on their indices.

def swap_elements(numbers, index1, index2):
    if 0 <= index1 < len(numbers) and 0 <= index2 < len(numbers):
        numbers[index1], numbers[index2] = numbers[index2], numbers[index1]
        return numbers
    else:
        return "Invalid index."

if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    index1 = int(input("Enter first index: "))
    index2 = int(input("Enter second index: "))

    print("Updated list:", swap_elements(numbers, index1, index2))
