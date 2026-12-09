# Write a script that checks a file’s metadata. If the file size is 0 bytes, print “File is empty”; otherwise, print the size in bytes.

import os

def check_file_size():
    filename = input("Enter the file name: ")

    try:
        size = os.path.getsize(filename)

        if size == 0:
            print("File is empty")
        else:
            print("File size:", size, "bytes")

    except FileNotFoundError:
        print("File not found.")


if __name__ == "__main__":
    check_file_size()
