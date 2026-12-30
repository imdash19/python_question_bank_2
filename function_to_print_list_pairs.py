# Use the zip() function to loop through two lists at once and print their values as pairs.

def print_pairs(list1, list2):
    for a, b in zip(list1, list2):
        print(a, b)


if __name__ == "__main__":
    list1 = input("Enter first list elements separated by spaces: ").split()
    list2 = input("Enter second list elements separated by spaces: ").split()

    print("Pairs:")
    print_pairs(list1, list2)
