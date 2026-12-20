# Count the frequency of every character in a string and store the results in a dictionary.

def count_characters(string):
    frequency = {}

    for char in string:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1

    return frequency


if __name__ == "__main__":
    string = input("Enter a string: ")

    result = count_characters(string)

    print("Character Frequency:", result)
