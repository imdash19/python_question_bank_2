# Write a program to capitalize the first letter of every word in a sentence without using the built-in .title() method.

def capitalize_words(sentence):
    words = sentence.split()
    result = []

    for word in words:
        result.append(word[0].upper() + word[1:])

    return " ".join(result)


if __name__ == "__main__":
    sentence = input("Enter a sentence: ")
    print(capitalize_words(sentence))
