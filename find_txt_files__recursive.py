# Use the threading module to run two functions simultaneously. One function should “Download File A” and the other “Download File B” (using time.sleep to simulate the delay).

import os

def find_txt_files(directory):
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(".txt"):
                full_path = os.path.join(root, file)
                print(full_path)

directory = input("Enter directory path: ")
find_txt_files(directory)
