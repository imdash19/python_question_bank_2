# Given two strings of equal length, merge them by alternating characters.

def reverse_words(sentence):
    words = sentence.split()
    words.reverse()
    return " ".join(words)


if __name__ == "__main__":
    sentence = input("Enter a sentence: ")
    print("Reversed sentence:", reverse_words(sentence))
