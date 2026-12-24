# Count the occurrences of each word in a string and store the result in a dictionary.

def count_words(string):
    words = string.split()
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    return word_count


if __name__ == "__main__":
    string = input("Enter a string: ")
    result = count_words(string)
    print("Word occurrences:", result)
