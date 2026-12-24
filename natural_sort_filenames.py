# Sort a list of file names so that numbers inside the names are compared as numbers, so img2.png comes before img10.png. The sort should also ignore case.

import re

def natural_sort(files):
    def sort_key(filename):
        return [int(part) if part.isdigit() else part.lower()
                for part in re.split(r'(\d+)', filename)]

    return sorted(files, key=sort_key)


if __name__ == "__main__":
    files = input("Enter file names separated by spaces: ").split()

    result = natural_sort(files)
    print("Sorted file names:", result)
