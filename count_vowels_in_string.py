# Write a program to count the total number of vowels (a, e, i, o, u) in a given string.

def count_vowels(string):
    count = 0

    for char in string.lower():
        if char in "aeiou":
            count += 1

    return count


if __name__ == "__main__":
    string = input("Enter a string: ")

    result = count_vowels(string)

    print("Total number of vowels:", result)
