# Given two lists of strings, create a new list that contains every possible combination of elements from the first and second list, concatenated together.

def generate_combinations(list1, list2):
    return [a + b for a in list1 for b in list2]

if __name__ == "__main__":
    list1 = input("Enter first list of strings: ").split()
    list2 = input("Enter second list of strings: ").split()

    result = generate_combinations(list1, list2)

    print("All combinations:", result)
