# Write a function that walks through a directory and all of its subdirectories, printing the full path of every .txt file it finds.

import os

def find_txt_files(directory):
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(".txt"):
                full_path = os.path.join(root, file)
                print(full_path)

directory = input("Enter directory path: ")
find_txt_files(directory)
