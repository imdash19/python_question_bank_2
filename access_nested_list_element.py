# Given a “list of lists,” access a specific item hidden inside the inner list.

def access_nested_element(nested_list, row, column):
    if 0 <= row < len(nested_list) and 0 <= column < len(nested_list[row]):
        return nested_list[row][column]
    else:
        return "Invalid index."

if __name__ == "__main__":
    nested_list = [
        [10, 20, 30],
        [40, 50, 60],
        [70, 80, 90]
    ]

    row = int(input("Enter row index: "))
    column = int(input("Enter column index: "))

    print("Element:", access_nested_element(nested_list, row, column))
