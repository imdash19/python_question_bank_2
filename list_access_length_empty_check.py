# # Write a script to perform the following three operations on given list

# Access the third element of a list
# List Length: Print the total number of items
# Check if the list is empty

def list_operations(items):
    if len(items) >= 3:
        print("Third element:", items[2])
    else:
        print("List does not have a third element.")

    print("Total number of items:", len(items))

    if len(items) == 0:
        print("The list is empty.")
    else:
        print("The list is not empty.")


if __name__ == "__main__":
    items = input("Enter list items separated by spaces: ").split()
    list_operations(items)
