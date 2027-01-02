# Write a function that iterates through a list of nested lists and appends a specific sublist (or value) to each inner list.

def append_to_nested_lists(nested_list, value):
    for sublist in nested_list:
        sublist.append(value)

    return nested_list


if __name__ == "__main__":
    nested_list = [[1, 2], [3, 4], [5, 6]]
    value = input("Enter the value to append: ")

    result = append_to_nested_lists(nested_list, value)

    print("Updated nested list:", result)
