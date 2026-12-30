# Find the first occurrence of a specific value in a list and replace it with a new value.

def replace_first_occurrence(items, old_value, new_value):
    if old_value in items:
        index = items.index(old_value)
        items[index] = new_value
    else:
        print("Value not found.")

    return items


if __name__ == "__main__":
    items = input("Enter list items separated by spaces: ").split()
    old_value = input("Enter the value to replace: ")
    new_value = input("Enter the new value: ")

    result = replace_first_occurrence(items, old_value, new_value)

    print("Updated list:", result)
