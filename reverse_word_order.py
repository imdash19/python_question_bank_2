# Reverse the order of words in a given sentence, but keep the characters within the words in their original order.

def reverse_words(sentence):
    words = sentence.split()
    words.reverse()
    return " ".join(words)


if __name__ == "__main__":
    sentence = input("Enter a sentence: ")
    print("Reversed sentence:", reverse_words(sentence))
