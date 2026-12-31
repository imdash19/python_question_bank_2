# Write a function that accepts a list and an integer n, returning a new list containing every nth element from the original, starting from the first element (index 0).

def get_nth_elements(items, n):
    if n <= 0:
        return []

    return items[::n]


if __name__ == "__main__":
    items = input("Enter list elements separated by spaces: ").split()
    n = int(input("Enter the value of n: "))

    result = get_nth_elements(items, n)

    print("Every nth element:", result)
