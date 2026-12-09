# Write a program that asks the user for a filename and deletes it from the folder. Caution: This operation is permanent.

import os

def delete_file():
    filename = input("Enter the filename to delete: ")

    if os.path.isfile(filename):
        confirm = input("Are you sure you want to delete this file? (yes/no): ")

        if confirm.lower() == "yes":
            os.remove(filename)
            print("File deleted successfully.")
        else:
            print("File deletion cancelled.")
    else:
        print("File not found.")


if __name__ == "__main__":
    delete_file()
