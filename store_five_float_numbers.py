# Write a program that accepts 5 float numbers as input from the user and stores them in a list.

def get_float_numbers():
    numbers = []

    for i in range(5):
        num = float(input(f"Enter float number {i + 1}: "))
        numbers.append(num)

    return numbers


if __name__ == "__main__":
    result = get_float_numbers()
    print("List of float numbers:", result)
