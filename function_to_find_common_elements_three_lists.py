# Given three separate lists, write a function that returns a list containing only the elements that appear in all three.

def find_common_elements(list1, list2, list3):
    return [item for item in list1 if item in list2 and item in list3]


if __name__ == "__main__":
    list1 = input("Enter first list elements: ").split()
    list2 = input("Enter second list elements: ").split()
    list3 = input("Enter third list elements: ").split()

    result = find_common_elements(list1, list2, list3)

    print("Common elements:", result)
