# Multiply every number in a list together to find the total product.

def calculate_product(numbers):
    product = 1

    for num in numbers:
        product *= num

    return product


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    print("Total product:", calculate_product(numbers))
