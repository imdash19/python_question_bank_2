# Use the map() function and a lambda to double every element in the list [1, 2, 3, 4, 5].

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]

    doubled_numbers = list(map(lambda x: x * 2, numbers))

    print(doubled_numbers)
