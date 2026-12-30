# Find a specific item in a list and insert a new item immediately after it.

def insert_after_item(items, target, new_item):
    if target in items:
        index = items.index(target)
        items.insert(index + 1, new_item)
        return items
    else:
        print("Item not found.")
        return items


if __name__ == "__main__":
    items = input("Enter list items separated by spaces: ").split()
    target = input("Enter the item to find: ")
    new_item = input("Enter the new item: ")

    result = insert_after_item(items, target, new_item)

    print("Updated list:", result)
