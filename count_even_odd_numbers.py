# Given a list of integers, iterate through the items and count how many are even and how many are odd.

def count_even_odd(numbers):
    even_count = 0
    odd_count = 0

    for num in numbers:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    print("Even numbers count:", even_count)
    print("Odd numbers count:", odd_count)


if __name__ == "__main__":
    numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
    count_even_odd(numbers)
