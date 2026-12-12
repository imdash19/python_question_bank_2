# Use the filter() function combined with a lambda to extract all even numbers from the list [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].

def main():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    even_numbers = list(filter(lambda num: num % 2 == 0, numbers))

    print("Even Numbers:", even_numbers)


if __name__ == "__main__":
    main()
