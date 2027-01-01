# Write a function that finds the “difference” between two lists—specifically, all elements that are present in the first list but not in the second list.

def find_difference(list1, list2):
    return [item for item in list1 if item not in list2]


if __name__ == "__main__":
    list1 = input("Enter first list elements separated by spaces: ").split()
    list2 = input("Enter second list elements separated by spaces: ").split()

    result = find_difference(list1, list2)

    print("Difference between lists:", result)
