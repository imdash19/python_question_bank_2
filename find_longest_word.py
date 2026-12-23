# Write a program to find the longest word in a given sentence. If there is a tie, return the first one found.

def find_longest_word(sentence):
    words = sentence.split()
    longest = words[0]

    for word in words:
        if len(word) > len(longest):
            longest = word

    return longest


if __name__ == "__main__":
    sentence = input("Enter a sentence: ")
    print("Longest word:", find_longest_word(sentence))
